"""Read-only STM32CubeProgrammer HOTPLUG uploads; one manually set voltage point."""
import argparse,csv,hashlib,json,math,subprocess,time
from datetime import datetime,timezone
from pathlib import Path
import decode
D=Path(__file__).resolve().parent
FIELDS=['board_id','utc','nominal_mv','repeat','hex_sha256','dmm_bat_mv','uncertainty_mv','dmm_batmon_mv','dmm_adc_mv','dmm_aon_mv','temperature_C','first_dump','second_dump','sample_id','sampled_us','raw_bat','raw_ref','cal','vdda_mv','battery_mv','flags','duration_us','error_mv','status','message']
def sha(data):return hashlib.sha256(data).hexdigest()
def now():return datetime.now(timezone.utc).isoformat()
def save(path,value):path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
def finite(v):
 v=float(v)
 if not math.isfinite(v):raise argparse.ArgumentTypeError('must be finite')
 return v
def parser():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--cli',default='STM32_Programmer_CLI');p.add_argument('--probe-serial')
 p.add_argument('--board-id',required=True);p.add_argument('--nominal-mv',required=True,type=int,choices=[3200,3300,3500,3700,4200])
 p.add_argument('--dmm-mv',required=True,type=finite);p.add_argument('--uncertainty-mv',required=True,type=finite)
 for n in ['batmon','adc','aon']:p.add_argument('--dmm-'+n+'-mv',type=finite)
 p.add_argument('--temperature-C',dest='temperature_C',type=finite)
 p.add_argument('--out',required=True,type=Path);p.add_argument('--samples',type=int,default=10)
 p.add_argument('--interval',type=finite,default=.2);p.add_argument('--settle',type=finite,default=2)
 p.add_argument('--timeout',type=finite,default=20)
 return p
def collect(a,runner=subprocess.run,sleeper=time.sleep):
 if not (0<a.dmm_mv<5000 and a.uncertainty_mv>=0 and 1<=a.samples<=100 and a.interval>=.2 and a.settle>=2 and a.timeout>0):raise ValueError('Invalid DMM/count/timing arguments')
 if not a.board_id.strip():raise ValueError('Empty board ID')
 if abs(a.dmm_mv-a.nominal_mv)>50:raise ValueError('DMM differs from nominal point by more than 50mV; set/measure the intended point first')
 build=json.loads((D/'artifacts/build-report.json').read_text());tele=build['telemetry']
 if build['image_role']!='ADC_STATIC_BENCH_MOTOR_INHIBITED' or tele!={'symbol':'pup_adc_diagnostic','address':'0x20000000','size_bytes':64,'schema_version':1}:raise ValueError('Unexpected image role/telemetry layout')
 image=(D/'artifacts/pup-adc-static.bin').read_bytes();hex_data=(D/'artifacts/pup-adc-static.hex').read_bytes()
 if not 0<len(image)<=16384 or sha(image)!=build['outputs']['pup-adc-static.bin'] or sha(hex_data)!=build['outputs']['pup-adc-static.hex']:raise ValueError('Local diagnostic image hash mismatch')
 a.out.mkdir(parents=True,exist_ok=False)
 session={'schema':1,'board_id':a.board_id,'nominal_mv':a.nominal_mv,'started_utc':now(),'status':'RUNNING','hardware_image_readback_match':False,'hex_sha256':sha(hex_data),'operator_inputs':{k:v for k,v in vars(a).items() if k not in ['out','cli']},'scope':'single static point screening; DMM readings manually supplied; no formal timing/current acceptance','commands':[]}
 rows=[];last=None
 def upload(address,size,name):
  path=a.out/name
  cmd=[a.cli,'-c','port=SWD','mode=HOTPLUG','freq=50']
  if a.probe_serial:cmd+=['sn='+a.probe_serial]
  cmd+=['--upload',hex(address),str(size),str(path.resolve())]
  receipt={'argv':cmd,'started_utc':now()};session['commands'].append(receipt)
  try:
   r=runner(cmd,capture_output=True,text=True,timeout=a.timeout,check=False)
   receipt.update(returncode=r.returncode,stdout=r.stdout,stderr=r.stderr,finished_utc=now())
   if r.returncode:raise ValueError('CubeProgrammer upload failed; see session log')
   data=path.read_bytes();receipt['sha256']=sha(data)
   if len(data)!=size:raise ValueError('Truncated/oversized upload: '+name)
   return data
  except subprocess.TimeoutExpired as e:
   receipt.update(error='timeout',stdout=str(e.stdout or ''),stderr=str(e.stderr or ''));raise ValueError('CubeProgrammer timed out') from e
  finally:save(a.out/'session.json',session)
 try:
  if upload(0x08000000,len(image),'target-image.bin')!=image:raise ValueError('Target image mismatch: stop, do not flash automatically')
  session['hardware_image_readback_match']=True;sleeper(a.settle)
  with (a.out/'samples.csv').open('w',newline='') as f:
   writer=csv.DictWriter(f,fieldnames=FIELDS);writer.writeheader();f.flush()
   for n in range(1,a.samples+1):
    row={'board_id':a.board_id,'utc':now(),'nominal_mv':a.nominal_mv,'repeat':n,'hex_sha256':sha(hex_data),'dmm_bat_mv':a.dmm_mv,'uncertainty_mv':a.uncertainty_mv,'dmm_batmon_mv':a.dmm_batmon_mv,'dmm_adc_mv':a.dmm_adc_mv,'dmm_aon_mv':a.dmm_aon_mv,'temperature_C':a.temperature_C,'status':'ERROR'}
    try:
     for attempt in range(1,4):
      first=f'{n:02d}-{attempt}-first.bin';second=f'{n:02d}-{attempt}-second.bin'
      row.update(first_dump=first,second_dump=second)
      b1=upload(0x20000000,64,first);sleeper(a.interval);b2=upload(0x20000000,64,second)
      try:r=decode.compare(b1,b2,a.dmm_mv,a.uncertainty_mv);break
      except ValueError as e:
       if 'Torn snapshot' not in str(e) or attempt==3:raise
     first_frame=decode.decode(b1)
     if last is not None and first_frame['sampled_us']<=last:raise ValueError('Clock reset or reused data across pairs')
     last=r['frame']['sampled_us'];row.update({k:r['frame'][k] for k in ['sample_id','sampled_us','raw_bat','raw_ref','cal','vdda_mv','battery_mv','flags','duration_us']})
     row.update(error_mv=r['error_mv'],status='WITHIN_BUDGET' if r['point_within_budget'] else 'OUT_OF_BUDGET')
    except Exception as e:
     row['message']=str(e);raise
    finally:rows.append(row);writer.writerow(row);f.flush()
    sleeper(a.interval)
  session['status']='COLLECTED'
 except KeyboardInterrupt:
  session['status']='INTERRUPTED';raise
 except Exception as e:
  session.update(status='ERROR',error=str(e));raise
 finally:
  session['finished_utc']=now();session['rows']=len(rows);session['files_sha256']={p.name:sha(p.read_bytes()) for p in a.out.iterdir() if p.is_file() and p.name!='session.json'};save(a.out/'session.json',session)
 return session

def main():
 p=parser();a=p.parse_args()
 try:s=collect(a)
 except (ValueError,OSError,KeyError) as e:p.exit(2,str(e)+'\n')
 print(json.dumps({'status':s['status'],'rows':s['rows'],'scope':s['scope']},ensure_ascii=False))
if __name__=='__main__':main()
