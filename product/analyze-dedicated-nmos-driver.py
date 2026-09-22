#!/usr/bin/env python3
"""Conditional arithmetic and immutable evidence checks; not circuit proof."""
import json,hashlib,math
from pathlib import Path
r=Path(__file__).resolve().parent.parent;p=r/'product';d=json.loads((p/'dedicated-nmos-driver-research.json').read_text());checks=[]
def ck(n,v):checks.append({'name':n,'passed':bool(v)})
ck('not_installed',not d['installed']);ck('not_ready',not d['bom_ready'] and not d['item1_closed'])
ck('no_part_selected',all(x['quantity_selected']==0 for x in d['items']))
ck('unknown_system_bounds',all(x is None for x in d['maximums'].values()))
c=d['conditional_calculations']
ck('bootstrap_droop_conditional',math.isclose(c['Qg_at10V_test_c']/c['bootstrap_C_f'],c['gate_charge_droop_v']))
ck('pump_40ms_typical_not_max',math.isclose(c['bootstrap_C_f']*12/c['typical_pump_a'],c['pump_charge_to12V_s']))
for R,I in zip(c['Rgs_ohm'],c['Rgs_current_at12V_a']):ck('gate_bleed_'+str(R),math.isclose(12/R,I))
e=c['precharge_example'];ck('precharge_differential',math.isclose(e['VCC_min_v']-e['diode_drop_assumed_v']-e['TS_v'],e['BST_minus_TS_v']))
ck('ninety_percent_endpoint_not_off',math.isclose(.9*10,c['propagation_endpoint_at10V_v']))
ck('gate_static_headroom_only',math.isclose(c['MOS_gate_abs_limit_v']-c['driver_dc_swing_example_v'],c['static_gate_margin_v']))
for e in d['evidence']:ck('pdf:'+e['path'],hashlib.sha256((r/e['path']).read_bytes()).hexdigest()==e['sha256'])
f=json.loads((p/'ts-digital-clear-validation.json').read_text())['frozen_sha256']
for path,sha in f.items():ck('frozen:'+path,hashlib.sha256((r/path).read_bytes()).hexdigest()==sha)
out={'scope':'Arithmetic, research status and evidence hashes only; no current-off, powerdown, gate/recovery or system qualification.','passed':sum(x['passed'] for x in checks),'total':len(checks),'checks':checks,'frozen_sha256':f,'evidence':d['evidence'],'full_current_off_max_s':None,'item1_closed':False}
(p/'dedicated-nmos-driver-validation.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(out,ensure_ascii=False,indent=2));raise SystemExit(0 if all(x['passed'] for x in checks) else 1)
