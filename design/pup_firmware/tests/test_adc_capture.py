import sys,unittest,tempfile,struct,json,csv,subprocess
from pathlib import Path
from types import SimpleNamespace
D=Path(__file__).parents[1]/'adc-diagnostic';sys.path.insert(0,str(D))
import capture,summarize
class Fake:
 def __init__(self,mode='ok',voltage=3700):self.calls=[];self.n=0;self.mode=mode;self.voltage=voltage
 def __call__(self,cmd,**kw):
  self.calls.append(cmd);assert cmd[1:5]==['-c','port=SWD','mode=HOTPLUG','freq=50'];assert cmd[-4]=='--upload';assert kw['timeout']==20
  address,size=int(cmd[-3],16),int(cmd[-2]);path=Path(cmd[-1])
  if self.mode=='timeout':raise subprocess.TimeoutExpired(cmd,20)
  if self.mode=='cli_error':return SimpleNamespace(returncode=1,stdout='',stderr='probe missing')
  if address==0x08000000:
   data=(D/'artifacts/pup-adc-static.bin').read_bytes()
   if self.mode=='wrong_image':data=bytes(len(data))
  else:
   assert address==0x20000000 and size==64;self.n+=1
   seq=2*self.n;sample=self.n;at=100000*self.n
   if self.mode=='torn_once' and self.n==1:seq=3
   if self.mode=='stale':sample=1;at=100000
   flags=1 if self.mode=='flags' else 0
   raw=round(self.voltage*4095/5600);mv=2*raw*2800//4095
   data=struct.pack('<16I',0x50414443,1,seq,sample,at,0,raw,1607,1500,2800,mv,flags,70,0,0,seq)
   if self.mode=='short':data=data[:-4]
  path.write_bytes(data);return SimpleNamespace(returncode=0,stdout='fake read',stderr='')
def args(out,*extra):
 return capture.parser().parse_args(['--out',str(out),'--board-id','board-01','--nominal-mv','3700','--dmm-mv','3700','--uncertainty-mv','4',*extra])
class CaptureTests(unittest.TestCase):
 def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
 def collect(self,name='run',fake=None,extra=()):
  out=self.root/name;fake=fake or Fake();r=capture.collect(args(out,*extra),runner=fake,sleeper=lambda _:None);return out,r,fake
 def test_read_only_and_hash_binding(self):
  out,s,f=self.collect();self.assertEqual(len(f.calls),21);self.assertEqual(s['rows'],10);self.assertEqual(s['status'],'COLLECTED')
  self.assertTrue(s['hardware_image_readback_match']);self.assertTrue(all(not set(c)&{'-w','-v','-rst','-halt','-ob','-w32'} for c in f.calls))
  rows,boards=summarize.summarize([out]);self.assertEqual(rows[0]['status'],'WITHIN_BUDGET');self.assertEqual(boards[0]['status'],'INCOMPLETE')
 def test_wrong_image_stops_before_RAM(self):
  f=Fake('wrong_image')
  with self.assertRaises(ValueError):self.collect(fake=f)
  self.assertEqual(len(f.calls),1);self.assertEqual(json.loads((self.root/'run/session.json').read_text())['status'],'ERROR')
 def test_transport_and_invalid_frames(self):
  for mode in ['timeout','cli_error','short','stale','flags']:
   with self.subTest(mode=mode):
    with self.assertRaises(ValueError):self.collect(mode,Fake(mode))
    self.assertEqual(json.loads((self.root/mode/'session.json').read_text())['status'],'ERROR')
 def test_torn_retries_keep_files(self):
  out,s,f=self.collect(fake=Fake('torn_once'));self.assertEqual(s['rows'],10);self.assertTrue((out/'01-1-first.bin').exists());self.assertTrue((out/'01-2-first.bin').exists())
 def test_budget_failure_preserved(self):
  out,s,f=self.collect(fake=Fake(voltage=3500));rows,boards=summarize.summarize([out]);self.assertEqual(rows[0]['status'],'OUT_OF_BUDGET')
 def test_incomplete_and_duplicate(self):
  out,_,_=self.collect(extra=['--samples','2']);rows,boards=summarize.summarize([out]);self.assertEqual(rows[0]['status'],'INCOMPLETE_OR_ERROR')
  with self.assertRaises(ValueError):summarize.summarize([out,out])
 def test_modified_dump_rejected(self):
  out,_,_=self.collect();(out/'01-1-first.bin').write_bytes(b'bad')
  with self.assertRaises(ValueError):summarize.summarize([out])
 def test_existing_folder_and_bad_args(self):
  out=self.root/'existing';out.mkdir()
  with self.assertRaises(FileExistsError):capture.collect(args(out),runner=Fake(),sleeper=lambda _:None)
  for options in [['--uncertainty-mv','-1'],['--samples','0'],['--interval','.1'],['--settle','1'],['--dmm-mv','3200']]:
   with self.assertRaises(ValueError):self.collect('bad',extra=options)
 def test_five_points_grouped(self):
  dirs=[]
  for v in [3200,3300,3500,3700,4200]:
   a=args(self.root/str(v),'--nominal-mv',str(v),'--dmm-mv',str(v));capture.collect(a,runner=Fake(voltage=v),sleeper=lambda _:None);dirs.append(a.out)
  rows,boards=summarize.summarize(dirs);self.assertEqual(boards[0]['status'],'FIVE_STATIC_POINTS_WITHIN_BUDGET')
if __name__=='__main__':unittest.main()
