"""Research arithmetic/evidence checks; not electrical safety verification. Run at repo root."""
from pathlib import Path
import json,hashlib,math
P=Path('product');d=json.loads((P/'logic-domain-off-research.json').read_text());checks=[]
def ck(n,b):checks.append({'name':n,'passed':bool(b)})
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
for p,h in d['frozen'].items():ck('unchanged '+p,sha(p)==h)
for i in d['items']:ck('datasheet '+i['lcsc_code'],sha(i['evidence_path'])==i['sha256'])
ck('research not installed',d['status']=='research_draft_not_installed')
ck('unknown whole system bound',d['system_off_upper_ua'] is None)
ck('target unchanged',d['target_off_ua']==20)
ck('BOM remains not ready',json.loads((P/'bom.json').read_text())['bom_ready'] is False)
ck('no selected new quantities',all(i['quantity_selected']==0 for i in d['items']))
ck('14 distinct crossing groups',len(d['crossings'])==len(set(x['id'] for x in d['crossings']))==14)
ck('unresolved paths not assigned zero',all(x['upper_ua'] is None for x in d['crossings'] if x['status']=='unresolved'))
subtotal=2*d['gate']['ISD_max_ua'];ck('two gates conditional input sum',abs(subtotal-.2)<1e-12)
mux=4*d['signal_isolator']['facts']['Ipoff_abs_max_ua'];ck('mux not nA across full temperature',mux==8)
ck('raw BAT not compatible with off mux',4.2>d['signal_isolator']['facts']['off_signal_max_v'])
ck('hold must precede user long press',d['controller']['exact_variant']['blanking_min_s']<1.5)
# Default sensitivity example only: none of these are selected parts or measured injection.
I=8e-6;R=10000*1.02;C=10e-6;v0=2.9;vt=.2
vf=I*R; t=R*C*math.log((v0-vf)/(vt-vf))
ck('example discharge finite',0<vf<vt<v0 and t>0)
results={'status':'research_checks_passed' if all(x['passed'] for x in checks) else 'failed','electrical_safety_verified':False,'checks':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'conditional_gate_VIN_subtotal_ua':subtotal,'conditional_four_channel_mux_Ipoff_sum_ua':mux,'old_pullup_example_ua':4.2/(1e6*.98)*1e6,'discharge_example_not_implemented':{'assumed_injection_ua':8,'assumed_Rmax_ohm':R,'assumed_Cmax_uf':10,'V_initial':v0,'V_target':vt,'V_final':vf,'time_after_supply_disconnection_s':t,'includes_switch_turnoff_delay':False,'bound_for_actual_design':False},'system_off_upper_ua':None,'unresolved_crossings':[x['id'] for x in d['crossings'] if x['status']=='unresolved']}
(P/'logic-domain-off-validation.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in results.items() if k!='checks'},ensure_ascii=False,indent=2))
raise SystemExit(0 if all(x['passed'] for x in checks) else 1)
