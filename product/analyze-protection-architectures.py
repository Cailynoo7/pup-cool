"""Conditional architecture calculations, not a schematic or hardware safety verification.
Run from repository root. No CAD/PCB writes. All numeric assumptions are explicit.
"""
from pathlib import Path
import itertools,json,hashlib,math
P=Path('product')
checks=[]
def check(name,value):checks.append({'name':name,'passed':bool(value)})
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
# TPS3700 p6: rising396..404mV, falling387..400mV; input A +/-25nA, B +/-15nA.
# One NTC to GND,10k source resistor; A=182k/100k and B=294k/100k loaded taps.
# Resistor +/-2% is a required total allowance, not an exact purchased component.
# Excitation2.7..2.9V is a prerequisite. Startup, ramps, PCB leakage and thermal lag excluded.
cases={'cold10C':19872*.95*(1-.0053),'hot40C':5330*1.05*(1+.0048),'open':math.inf,'short':0,'nominal25C':10000}
results={}
for name,r in cases.items():
 values=[]
 for v,rt,ua,la,ub,lb,ia,ib in itertools.product([2.7,2.9],*[[x*.98,x*1.02] for x in [10000,182000,100000,294000,100000]],[-25e-9,25e-9],[-15e-9,15e-9]):
  vs=0 if r==0 else (v/rt-ia*la/(ua+la)-ib*lb/(ub+lb))/(1/rt+1/r+1/(ua+la)+1/(ub+lb))
  va=(vs-ia*ua)*la/(ua+la)
  vb=(vs-ib*ub)*lb/(ub+lb)
  values.append((va,vb))
 results[name]={'corners':len(values),'A_v':[min(x[0] for x in values),max(x[0] for x in values)],'B_v':[min(x[1] for x in values),max(x[1] for x in values)]}
# Thresholds selected to force inhibit regardless of previous hysteresis state.
margins={'cold10C':results['cold10C']['B_v'][0]-.404,'hot40C':.387-results['hot40C']['A_v'][1],'open':results['open']['B_v'][0]-.404,'short':.387-results['short']['A_v'][1]}
for name,margin in margins.items():check('conditional window '+name,margin>0)
check('25C valid after settling',results['nominal25C']['A_v'][0]>.404 and results['nominal25C']['B_v'][1]<.387)
# Time comparison only: supervisor threshold crossed AFTER detector rail has exceeded1.8V.
check('minimum release delay exceeds detector maximum startup',120>.450)
passive=[]
for vmax,r in [(5.5,62),(20,220)]:
 rmin=r*.98;passive.append({'scenario_vmax':vmax,'resistor_ohm':r,'rmin_ohm':rmin,'short_current_ma':vmax/rmin*1000,'short_power_w':vmax*vmax/rmin,'ideal_max_current_at5v_into4v2_ma':(5-4.2)/r*1000,'full_capacity_at_fixed_4v2_current_hours_not_charge_time_bound':.4/((5-4.2)/r)})
 check('ideal resistor total-current envelope '+str(vmax),vmax/rmin<=.100)
# TPS61040 DCM, worst rated Ipk350mA, Vin3V, ideal Vout5V, lossless upper ceiling.
boost_ceiling=.350/2*3/5
check('TPS61040 reject150mA at3V in stated DCM model',boost_ceiling<.150)
check('frozen Build72 source',sha('design/pup_cup_recovery/source/design.json')=='93d6cf5c6e97b6484acef9cc21f5b4e6e74c0f54f279200ad03ddb1fbf3dc67f')
check('frozen Build72 STEP',sha('manufacturing/pup_cup_recovery/releases/export-4f37b42969e31c1410340fb5ca3f030c/model.step')=='df3e9a286819c0e9ce2852ce82965c73a4c669186ac51db78f2d95893810efd0')
for f in ['bom.json','component-selection.json']:
 d=json.loads((P/f).read_text());check(f+' not ready',d['bom_ready'] is False)
a=json.loads((P/'electrical-architecture-research.json').read_text())
for ev in a['evidence']:check('PDF '+ev['code'],sha(ev['path'])==ev['sha256'])
result={'date':'2026-09-22','status':'conditional_research_checks_passed' if all(x['passed'] for x in checks) else 'failed','electrical_safety_verified':False,'installed_in_baseline':False,'checks':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'temperature':{'rail_v':[2.7,2.9],'resistor_total_tolerance':.02,'cases':results,'margins_mv':{k:v*1000 for k,v in margins.items()},'startup_comparison':{'detector_max_ms':.450,'supervisor_min_ms':120,'ratio':120/.450},'exclusions':['temperature rail outside range','startup and brownout trajectory','external PCB leakage and noise','probe thermal coupling and self-heating','output driver and CE thresholds','negative input corner model below GND requires protection review']},'input_passive_scenarios':passive,'input_scenario_exclusions':['not a selected input fault specification','all VBUS loads and intentional capacitors must follow resistor','parasitic feedthrough and ESD bypass not bounded','not a voltage clamp','resistor rating,temperature and failure modes unqualified'],'TPS61040_ideal_DCM_ceiling_ma':boost_ceiling*1000,'system_off_current_upper_ua':None,'not_performed':['schematic ERC','SPICE','PCB','CAD change','physical tests']}
(P/'electrical-architecture-research-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['status','passed','total','temperature','TPS61040_ideal_DCM_ceiling_ma']},ensure_ascii=False,indent=2))
raise SystemExit(0 if all(x['passed'] for x in checks) else 1)
