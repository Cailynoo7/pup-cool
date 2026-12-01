"""Offline CSV summary; verifies session receipts, retains failed/incomplete points."""
import argparse,csv,json,statistics,hashlib
from pathlib import Path
from collections import defaultdict
import decode
EXPECTED={3200,3300,3500,3700,4200}
def summarize(dirs):
 points=[];seen=set()
 for folder in dirs:
  s=json.loads((folder/'session.json').read_text());key=(s['board_id'],s['nominal_mv'])
  if key in seen:raise ValueError('Duplicate board/point; choose one explicit session, do not cherry-pick rows')
  seen.add(key)
  for name,digest in s['files_sha256'].items():
   if Path(name).name!=name or hashlib.sha256((folder/name).read_bytes()).hexdigest()!=digest:raise ValueError('Receipt hash mismatch: '+name)
  file=folder/'samples.csv';rows=[]
  if file.exists():
   with file.open(newline='') as f:rows=list(csv.DictReader(f))
  if len(rows)!=s['rows']:raise ValueError('CSV row count mismatch')
  errors=[]
  for row in rows:
   if row['board_id']!=s['board_id'] or int(row['nominal_mv'])!=s['nominal_mv'] or row['hex_sha256']!=s['hex_sha256']:raise ValueError('CSV/session binding mismatch')
   if row['status'] in ['WITHIN_BUDGET','OUT_OF_BUDGET']:
    result=decode.compare((folder/row['first_dump']).read_bytes(),(folder/row['second_dump']).read_bytes(),float(row['dmm_bat_mv']),float(row['uncertainty_mv']))
    expected='WITHIN_BUDGET' if result['point_within_budget'] else 'OUT_OF_BUDGET'
    if row['status']!=expected or float(row['error_mv'])!=result['error_mv'] or abs(float(row['dmm_bat_mv'])-s['nominal_mv'])>50:raise ValueError('CSV calculation/point mismatch')
    errors.append(result['error_mv'])
  if s['status']!='COLLECTED' or not s['hardware_image_readback_match'] or len(rows)<10 or len(errors)!=len(rows):status='INCOMPLETE_OR_ERROR'
  elif any(r['status']=='OUT_OF_BUDGET' for r in rows):status='OUT_OF_BUDGET'
  else:status='WITHIN_BUDGET'
  points.append({'board_id':s['board_id'],'nominal_mv':s['nominal_mv'],'hex_sha256':s['hex_sha256'],'rows':len(rows),'valid_rows':len(errors),'min_error_mv':min(errors) if errors else '', 'max_error_mv':max(errors) if errors else '', 'mean_error_mv':statistics.mean(errors) if errors else '', 'worst_abs_error_mv':max(map(abs,errors)) if errors else '', 'worst_error_plus_uncertainty_mv':max(abs(float(r['error_mv']))+float(r['uncertainty_mv']) for r in rows if r['status'] in ['WITHIN_BUDGET','OUT_OF_BUDGET']) if errors else '', 'status':status})
 groups=defaultdict(list)
 for p in points:groups[(p['board_id'],p['hex_sha256'])].append(p)
 boards=[]
 for (board,image),ps in groups.items():
  full={p['nominal_mv'] for p in ps}==EXPECTED
  state='INCOMPLETE' if not full or any(p['status']=='INCOMPLETE_OR_ERROR' for p in ps) else 'OUT_OF_BUDGET' if any(p['status']=='OUT_OF_BUDGET' for p in ps) else 'FIVE_STATIC_POINTS_WITHIN_BUDGET'
  boards.append({'board_id':board,'hex_sha256':image,'point_count':len(ps),'status':state})
 return points,boards

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('sessions',nargs='+',type=Path);p.add_argument('--out',required=True,type=Path);a=p.parse_args()
 try:
  rows,boards=summarize(a.sessions)
  with a.out.open('x',newline='') as f:
   w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 except (ValueError,OSError,KeyError) as e:p.exit(2,str(e)+'\n')
 print(json.dumps({'boards':boards,'scope':'static ADC screening only, not product acceptance'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
