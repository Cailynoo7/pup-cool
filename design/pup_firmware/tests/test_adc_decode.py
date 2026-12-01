import importlib.util,struct,unittest
from pathlib import Path
s=importlib.util.spec_from_file_location('decode',Path(__file__).parents[1]/'adc-diagnostic/decode.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def frame(**changes):
 d=dict(zip(m.FIELDS,[0x50414443,1,2,1,100000,0,2706,1607,1500,2800,3700,0,70,0,0,2]));d.update(changes);return struct.pack('<16I',*(d[k] for k in m.FIELDS))
class DecodeTests(unittest.TestCase):
 def test_valid(self):self.assertEqual(m.decode(frame())['battery_mv'],3700)
 def test_invalid(self):
  for d in [b'',frame(magic=0),frame(version=2),frame(seq_begin=0),frame(seq_begin=3),frame(seq_end=4),frame(flags=1),frame(raw_ref=0),frame(cal=4096),frame(raw_bat=4095),frame(vdda_mv=2801),frame(battery_mv=3699)]:
   with self.subTest(d=d):
    with self.assertRaises(ValueError):m.decode(d)
 def test_pair_progress(self):self.assertTrue(m.compare(frame(),frame(sample_id=2,time_lo=200000),3700,1)['point_within_budget'])
 def test_stale_reset(self):
  for d in [frame(),frame(sample_id=2,time_lo=99999)]:
   with self.assertRaises(ValueError):m.compare(frame(),d,3700,1)
 def test_budget_and_inputs(self):
  self.assertFalse(m.compare(frame(),frame(sample_id=2,time_lo=200000),3750,1)['point_within_budget'])
  for v,u in [(float('nan'),1),(3700,-1),(3700,float('inf'))]:
   with self.assertRaises(ValueError):m.compare(frame(),frame(sample_id=2,time_lo=200000),v,u)
if __name__=='__main__':unittest.main()
