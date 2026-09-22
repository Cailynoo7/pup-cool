"""Conditional hold-up arithmetic and abstract policy tests; not hardware proof."""
from pathlib import Path
import json,hashlib
P=Path('product');d=json.loads((P/'ts-rearm-research.json').read_text());a=d['conditional_example'];checks=[]
def ck(n,b):checks.append({'name':n,'passed':bool(b)})
head=a['VH_at_guaranteed_detect_endpoint_v']-a['VH_min_for_valid_detector_v']-a['instantaneous_drop_budget_v']
tclear=a['fault_detect_max_s']+a['clear_to_effective_output_budget_s']
hold=a['effective_C_min_f']*head/a['total_discharge_max_a']
cneed=a['total_discharge_max_a']*tclear/head
ck('conditional reserve exceeds detect plus effective-clear budget',hold>tclear)
ck('conditional C exceeds minimum',a['effective_C_min_f']>cneed)
ck('qualification target exceeds detector startup',a['qualification_target_s']>a['detector_startup_max_s'])
ck('reject10percent-overdrive reuse near prior2.538V trip',2.538158*.9<2.5)
ck('reject openCTR max80us as450us minimum',80e-6<450e-6)
# Reconstruct old unsafe state. No hardware waveform is implied.
old={'permission':True,'supervisor_retained':True,'detector_valid':False}
ck('old retained-permission counterexample detected',old['permission'] and not old['detector_valid'])
# Desired state-machine contract, with ideal observable validity and instantaneous clear.
# This intentionally does not assert that TPS3899 implements it.
qual=1000 # ticks,1us each
traces={
 'cold_start':[(False,10),(True,1600)],
 'short_loss':[(True,1200),(False,1),(True,1600)],
 'repeat_loss':[(True,1200)]+[(False,1),(True,700)]*5+[(True,1200)],
 'long_loss':[(True,1200),(False,2000),(True,1600)]}
for name,segments in traces.items():
 elapsed=0;ok=True;releases=0;prev=False
 for valid,count in segments:
  for _ in range(count):
   elapsed=elapsed+1 if valid else 0
   permit=valid and elapsed>=qual
   ok &= not permit or (valid and elapsed>=qual)
   releases+=int(permit and not prev);prev=permit
 ck('abstract fresh qualification '+name,ok and releases>0)
# Sensitivity explicitly shows that the sizing is not universal.
sensitivity=[]
for current in [.001,.003,.005]:
 available=a['effective_C_min_f']*head/current
 sensitivity.append({'discharge_a':current,'hold_us':available*1e6,'strict_margin':available>tclear})
ck('5mA invalidates selected conditional sizing',not sensitivity[-1]['strict_margin'])
for e in d['evidence']:ck('PDF SHA '+e['code'],hashlib.sha256(Path(e['path']).read_bytes()).hexdigest()==e['sha256'])
for p,h in json.loads((P/'charge-temperature-research.json').read_text())['frozen'].items():ck('frozen '+p,hashlib.sha256(Path(p).read_bytes()).hexdigest()==h)
ck('no closure or installation claimed',not d['installed'] and not d['item1_closed'] and not d['bom_ready'])
r={'status':'conditional_arithmetic_and_abstract_policy_only','passed':sum(c['passed'] for c in checks),'total':len(checks),'checks':checks,'results':{'voltage_headroom_v':head,'required_clear_budget_us':tclear*1e6,'conditional_hold_us':hold*1e6,'required_effective_C_uf':cneed*1e6,'reserve_margin_us':(hold-tclear)*1e6,'qualification_target_margin_us':(a['qualification_target_s']-a['detector_startup_max_s'])*1e6,'sensitivity':sensitivity},'hardware_invariant_proven':False,'item1_closed':False,'off_current_upper_ua':None,'actual_clear_max_us':None,'limitations':['Validity observation and clear ideal in abstract policy; no device timing simulated','Repeated-dip energy/recharge not validated','50us applies only to datasheet conditions;10us effective-clear target unverified','No arbitrary shorts or rail collapse guarantee']}
(P/'ts-rearm-validation.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n');print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if all(c['passed'] for c in checks) else 1)
