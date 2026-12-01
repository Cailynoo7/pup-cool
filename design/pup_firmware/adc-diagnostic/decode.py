"""Offline decoder of two read-only SWD 64-byte uploads; never accesses hardware."""
import argparse,struct,json,math
from pathlib import Path
FIELDS='magic version seq_begin sample_id time_lo time_hi raw_bat raw_ref cal vdda_mv battery_mv flags duration_us adc_cr adc_isr seq_end'.split()
def decode(data):
 if len(data)!=64:raise ValueError('Expected exactly 64 bytes')
 f=dict(zip(FIELDS,struct.unpack('<16I',data)))
 if f['magic']!=0x50414443 or f['version']!=1:raise ValueError('Wrong image/schema or not yet initialized')
 if not f['seq_begin'] or f['seq_begin']&1 or f['seq_begin']!=f['seq_end']:raise ValueError('Torn snapshot: repeat read')
 if f['flags']:raise ValueError('ADC invalid/error flags: '+hex(f['flags']))
 if not (0<f['cal']<4096 and 0<f['raw_ref']<4096 and f['raw_bat']<4095):raise ValueError('Invalid ADC codes')
 v=3000*f['cal']//f['raw_ref'];mv=2*f['raw_bat']*v//4095
 if not (2200<=v<=3600) or v!=f['vdda_mv'] or mv!=f['battery_mv']:raise ValueError('Conversion mismatch')
 f['sampled_us']=(f['time_hi']<<32)|f['time_lo'];return f
def compare(first,second,dmm,uncertainty):
 a,b=decode(first),decode(second)
 if a['sample_id']==b['sample_id'] or b['sampled_us']<=a['sampled_us']:raise ValueError('Stale/reset/reversed snapshots: repeat capture')
 if not math.isfinite(dmm) or not math.isfinite(uncertainty) or uncertainty<0 or not 0<dmm<5000:raise ValueError('Invalid DMM input')
 error=b['battery_mv']-dmm
 return {'frame':b,'dmm_mv':dmm,'uncertainty_mv':uncertainty,'error_mv':error,'budget_mv':50,'point_within_budget':abs(error)+uncertainty<=50,'scope':'single static diagnostic point; no formal timing/current acceptance'}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('first',type=Path);p.add_argument('second',type=Path);p.add_argument('--dmm-mv',required=True,type=float);p.add_argument('--uncertainty-mv',required=True,type=float);args=p.parse_args()
 try:r=compare(args.first.read_bytes(),args.second.read_bytes(),args.dmm_mv,args.uncertainty_mv)
 except (OSError,ValueError) as e:p.exit(2,str(e)+'\n')
 print(json.dumps(r,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
