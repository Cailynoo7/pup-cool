"""Conditional temperature/TS study, not hardware validation. Run from project root."""
from pathlib import Path
import json,itertools,math,hashlib
P=Path('product'); checks=[]
def check(name,value): checks.append({'name':name,'passed':bool(value)})
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
# Engineering candidate: total resistor error 0.5%, NOT existing 2% resistors.
# Input-current endpoints reused as a CONDITIONAL envelope, not new range guarantees.
tol=.005
cases={'cold10':19872*.95*(1-.0053),'hot40':5330*1.05*(1+.0048),'open':math.inf,'probe_short':0,'25C_low':9500,'25C_high':10500}
results={}
for name,r in cases.items():
 vals=[]
 for v,rt,ua,la,ub,lb,foot,ia,ib in itertools.product([2.5,2.9],*[[x*(1-tol),x*(1+tol)] for x in [10000,182000,100000,280000,100000,100]],[-25e-9,25e-9],[-15e-9,15e-9]):
  # 100ohm in probe return at PCB: preserves positive common-mode on probe short.
  vs=(v/rt-ia*la/(ua+la)-ib*lb/(ub+lb))/(1/rt+1/(r+foot)+1/(ua+la)+1/(ub+lb))
  vals.append(((vs-ia*ua)*la/(ua+la),(vs-ib*ub)*lb/(ub+lb)))
 results[name]={'corners':len(vals),'A_min':min(a for a,b in vals),'A_max':max(a for a,b in vals),'B_min':min(b for a,b in vals),'B_max':max(b for a,b in vals)}
margins={'cold':results['cold10']['B_min']-.404,'hot':.387-results['hot40']['A_max'],'open':results['open']['B_min']-.404,'probe_short':.387-results['probe_short']['A_max'],'25C_hot_release':results['25C_low']['A_min']-.404,'25C_cold_release':.387-results['25C_high']['B_max']}
for k,v in margins.items():check('conditional '+k,v>0)
check('probe short positive common mode',min(results['probe_short']['A_min'],results['probe_short']['B_min'])>0)
# TPS3808G01 static divider candidate: 54.2k/10k, +/-0.2% TOTAL, input +/-25nA at trip.
trips=[];release=[]
for t,ru,rl,i in itertools.product([.405*.98,.405*1.02],[54200*.998,54200*1.002],[10000*.998,10000*1.002],[-25e-9,25e-9]):
 trips.append(t*(1+ru/rl)+i*ru)
 # Conservatively add 3% of actual threshold; hysteresis range still table-qualified.
 release.append(t*1.03*(1+ru/rl)+i*ru)
check('static monitor trips above modeled lower rail',min(trips)>2.5)
check('static monitor can release below nominal2.8',max(release)<2.8)
# TS resistor network only. Switch on resistance and all parasitics excluded until chosen.
# 33k always to GND; 10k branch switch closes ONLY on qualified permit.
rmin=33000*.98;rmax=33000*1.02
v_off=[72e-6*rmin,78e-6*rmax]
r_on_min=1/(1/rmin+1/(10000*.98));r_on_max=1/(1/rmax+1/(10000*1.02))
v_on=[72e-6*r_on_min,78e-6*r_on_max]
check('ideal TS default above max cold trip',v_off[0]>2.2)
check('ideal TS normal between trip thresholds',v_on[0]>.330 and v_on[1]<2.0)
# This is an available parasitic sink budget, NOT claimed actual switch leakage.
ts_sink_budget=72e-6-2.2/rmin
check('default TS sink budget positive',ts_sink_budget>0)
# Timer pause/resume is established by datasheet29, not proved by a self-authored model.
# No synthetic timer assertions are included in the verification count.
frozen=json.loads((P/'raw-button-isolation-research.json').read_text())['frozen']
for p,h in frozen.items():check('frozen '+p,sha(p)==h)
check('BOM remains not ready',json.loads((P/'bom.json').read_text())['bom_ready'] is False)
evidence=json.loads((P/'charge-temperature-research.json').read_text())['evidence']
for e in evidence:check('PDF '+e['code'],sha(e['path'])==e['sha256'])
out={'status':'conditional_calculations_only','safety_verified':False,'item1_closed':False,'installed':False,'checks':checks,'passed':sum(c['passed'] for c in checks),'total':len(checks),'window':{'rail_v':[2.5,2.9],'total_resistor_tolerance':tol,'results':results,'margins_mv':{k:v*1000 for k,v in margins.items()}},'monitor':{'falling_trip_v':[min(trips),max(trips)],'maximum_release_v':max(release),'headroom_to_invalid_v':min(trips)-2.5,'falling_delay_max_s':None,'slew_limit_guaranteed_v_per_s':None},'TS_ideal':{'default_v':v_off,'permitted_v':v_on,'max_other_sink_before_cold_trip_ua':ts_sink_budget*1e6,'fault_response_max_s':None},'exclusions':['switch/driver not qualified','TPS3700 endpoint bias specs not confirmed as interval envelope','fast rail collapse, ramps, output undefined region','short to ground bypassing100ohm return resistor','board leakage, noise, probe thermal coupling','real timer and current measurements','0..125C charger table not extended to-40C','no validated full LDO supply/load/overshoot envelope']}
(P/'charge-temperature-validation.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['status','passed','total','monitor','TS_ideal']},indent=2));print('window margins mV',out['window']['margins_mv'])
raise SystemExit(0 if all(c['passed'] for c in checks) else 1)