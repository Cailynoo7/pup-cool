"""Document consistency and conditional static calculations only; NOT circuit verification.
Run from repository root: python3 product/validate-electrical-peripherals.py
"""
import json, hashlib, itertools, math
from pathlib import Path
P=Path('product')
def load(name):return json.loads((P/name).read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def norm(v):
 if isinstance(v,dict):return {k:norm(x) for k,x in v.items()}
 if isinstance(v,list):return [norm(x) for x in v]
 if isinstance(v,float) and v.is_integer():return int(v)
 return v
checks=[]
def check(name,condition):checks.append({'name':name,'passed':bool(condition)})
b=load('bom.json');s=load('component-selection.json');n=load('electrical-peripheral-networks.json')
r=load('requirements.json')['requirements'];digest=hashlib.sha256(json.dumps(norm({k:v['value'] for k,v in r.items()}),sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
check('requirements unchanged',digest=='a901a252a2635aea3c060d3ae5c0d9ab492bf86d66cb563d8efceb9932aa89a4')
for name,d in [('bom',b),('selection',s)]:
 check(name+' draft gate',d['bom_ready'] is False)
 check(name+' digest',d['requirements_digest']==digest)
 check(name+' unique ids',len({r['id'] for r in d['items']})==len(d['items']))
 refs=[]
 for row in d['items']:
  refs+=row.get('designators',[])
  if row.get('designators'):check(name+' qty '+row['id'],row['quantity']==len(row['designators']))
  if row in s['items']:
   identity=hashlib.sha256('\0'.join(str(row.get(k,'')).strip().lower() for k in ['mpn','part_number','manufacturer','lcsc_code']).encode()).hexdigest()[:16]
   check(name+' identity '+row['id'],identity==row.get('part_identity'))
  ev=row.get('evidence',{})
  if 'datasheet_path' in ev:check(name+' PDF '+row['id'],sha(ev['datasheet_path'])==ev['sha256'])
 check(name+' unique designators',len(set(refs))==len(refs))
byid={x['id']:x for x in b['items']}
for row in s['items']:check('selection sync '+row['id'],row==byid[row['id']])
for section in ['resistors','capacitors']:
 for x in n[section]:check('network binding '+x['ref'],x['ref'] in byid[x['bom_id']]['designators'])
check('32 resistors',len(n['resistors'])==32)
check('24 capacitors',len(n['capacitors'])==24)
check('no rejected inductor',all(x.get('lcsc_code')!='C161082' for x in b['items']))
check('frozen Build72 source',sha('design/pup_cup_recovery/source/design.json')=='93d6cf5c6e97b6484acef9cc21f5b4e6e74c0f54f279200ad03ddb1fbf3dc67f')
check('frozen Build72 STEP',sha('manufacturing/pup_cup_recovery/releases/export-4f37b42969e31c1410340fb5ca3f030c/model.step')=='df3e9a286819c0e9ce2852ce82965c73a4c669186ac51db78f2d95893810efd0')
# Vishay p10; +/-5% R25 and multiplicative B tolerance, resistor total allocation +/-2%.
def divider(bottom,top):return bottom/(bottom+top)
rlo,rhi=.98,1.02;unc=(.008+.025+.005)/2.7
cold_ref_max=divider(15000*rhi,10000*rlo)
hot_ref_min=divider(10000*rlo,15000*rhi)
cold_rmin=19872*.95*(1-.0053);hot_rmax=5330*1.05*(1+.0048)
cold_margin=divider(cold_rmin,10000*rhi)-cold_ref_max-unc
hot_margin=hot_ref_min-unc-divider(hot_rmax,10000*rlo)
check('conditional 10C charge inhibit',cold_margin>0)
check('conditional 40C charge inhibit',hot_margin>0)
check('conditional open probe charge inhibit',1>cold_ref_max+unc)
check('conditional short probe charge inhibit',0<hot_ref_min-unc)
curve=[(10,19872),(15,15698),(20,12488),(25,10000),(30,8059),(35,6535),(40,5330)]
def temp(res):
 for (ta,ra),(tb,rb) in zip(curve,curve[1:]):
  if rb<=res<=ra:return ta+(tb-ta)*math.log(ra/res)/math.log(ra/rb)
limits={'nominal_window_c':[temp(15000),temp(10000*.4/.6)],'cold_margin_at_2v7_mv':cold_margin*2700,'hot_margin_at_2v7_mv':hot_margin*2700,'assumed_unbounded_leakage_equivalent_mv':5,'guaranteed':False,'reason':'power-up CE gate, comparator leakage maximum and thermal coupling unresolved'}
# TPS2553-1 manufacturer p15 equations, R in kohm, output mA.
lims={str(t):{'min_ma':25230/(56*(1+t))**1.016,'max_ma':22980/(56*(1-t))**.94} for t in [.01,.02]}
result={'status':'document_checks_passed' if all(x['passed'] for x in checks) else 'document_checks_failed','electrical_validation_status':'incomplete_not_safety_verified','checks':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'temperature':limits,'boost_current_formula_limits':lims,'standby_ua':{'known_max_terms':11,'engineering_allocations_not_proven':6,'budget':17,'target':20,'guaranteed':False},'explicit_gaps':n['missing_roles'],'not_performed':['ERC','SPICE','PCB','CAD changes','physical tests','independent review']}
(P/'electrical-peripheral-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='checks'},ensure_ascii=False,indent=2))
raise SystemExit(0 if all(x['passed'] for x in checks) else 1)
