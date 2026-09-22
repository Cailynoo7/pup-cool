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
check('33 resistors',len(n['resistors'])==33)
check('25 capacitors',len(n['capacitors'])==25)
check('no rejected inductor',all(x.get('lcsc_code')!='C161082' for x in b['items']))
check('frozen Build72 source',sha('design/pup_cup_recovery/source/design.json')=='93d6cf5c6e97b6484acef9cc21f5b4e6e74c0f54f279200ad03ddb1fbf3dc67f')
check('frozen Build72 STEP',sha('manufacturing/pup_cup_recovery/releases/export-4f37b42969e31c1410340fb5ca3f030c/model.step')=='df3e9a286819c0e9ce2852ce82965c73a4c669186ac51db78f2d95893810efd0')
f=load('electrical-protection-followup.json')
c=load('constraints.json')
for ev in f['evidence']:check('followup evidence '+ev['code'],sha(ev['path'])==ev['sha256'])
net={x['ref']:x for x in n['resistors']}
check('CE no external SYS bias',net['R26']['connection']=='PROTECTED_USB-CE' and net['R26']['bom_id']=='r_10k')
check('CE unpowered bias defined',net['R33']['connection']=='CE-GND')
check('temperature bias from supervisor',net['R27']['connection']=='TEMP_RESET_N-TEMP_OK')
check('supervisor pinmap',byid['temperature_supervisor']['pinmap']=={'1':'GND','2':'TEMP_RESET_N','3':'TEMP_2V8'})
check('withdrawn standby budget synchronized',c['electrical']['standby']['budget_ua'] is None and f['standby']['guaranteed_upper_bound_ua'] is None)
check('no speculative boost replacement',byid['fan_boost']['mpn']=='TPS61023DRLR')
ov=[v*(1+34600*a/(10000*b))+i*34600*a for v,a,b,i in itertools.product([1.183,1.223],[.998,1.002],[.998,1.002],[-1e-7,1e-7])]
ce=[(v/rt-i)/(1/rt+1/rb) for v,rt,rb,i in itertools.product([2.7,5.5],[9800,10200],[98000,102000],[-1e-5,1e-5])]
ov_record=next(x for x in f['candidate_decisions'] if x['mpn']=='TPS259470LRPWR')['resistor_calculation_only']
check('reproduce conditional OV threshold',all(abs(a-b)<1e-10 for a,b in zip([min(ov),max(ov)],ov_record['trip_range_v'])))
check('reproduce conditional CE bias',all(abs(a-b)<1e-10 for a,b in zip([min(ce),max(ce)],f['adopted_changes'][0]['conditional_CE_high_range_v'])))
check('CE high with stated assumptions',min(ce)>1.4)
check('OV dynamic not claimed',ov_record['dynamic_compliance'] is False)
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
result={'status':'document_checks_passed' if all(x['passed'] for x in checks) else 'document_checks_failed','electrical_validation_status':'incomplete_not_safety_verified','checks':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'temperature':limits,'boost_current_formula_limits':lims,'standby_ua':{'budget':None,'target':20,'guaranteed_upper_bound':None,'previous17ua_budget_withdrawn':True,'guaranteed':False},'explicit_gaps':n['missing_roles'],'not_performed':['ERC','SPICE','PCB','CAD changes','physical tests','independent review']}
(P/'electrical-peripheral-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='checks'},ensure_ascii=False,indent=2))
raise SystemExit(0 if all(x['passed'] for x in checks) else 1)
