#!/usr/bin/env python3
"""Arithmetic/provenance checks only; no hardware safety certification."""
import json,hashlib,math
from pathlib import Path
r=Path(__file__).resolve().parent.parent
p=r/'product'
d=json.loads((p/'independent-charge-cutoff-research.json').read_text())
c=[]
def check(n,v): c.append({'name':n,'passed':bool(v)})
check('research_uninstalled',not d['installed'])
check('readiness_false',not d['bom_ready'] and not d['item1_closed'])
check('full_path_max_unknown',d['timing_contract']['full_path_max_s'] is None)
check('no_architecture_falsely_bounded',all(a['maximum_current_inhibit_s'] is None for a in d['architectures']))
check('no_component_selected',all(i['quantity_selected']==0 for i in d['items']))
e=d['energy_examples']['input_reservoir']
check('input_cap_energy',math.isclose(.5*e['C_f']*e['V_v']**2,e['E_j']))
x=d['energy_examples']['reconnect']; dv=x['charger_v']-x['battery_v']
check('reconnect_charge',math.isclose(x['charger_C_f']*dv,x['Q_c']))
check('reconnect_cap_energy_change',math.isclose(.5*x['charger_C_f']*(x['charger_v']**2-x['battery_v']**2),x['capacitor_energy_change_j']))
check('illustrative_initial_current',math.isclose(dv/x['assumed_loop_r_ohm'],x['ideal_initial_current_a']))
check('examples_not_selected_values',d['energy_examples']['not_selected_values'])
for e in d['evidence']:
 check('pdf_sha:'+e['path'],hashlib.sha256((r/e['path']).read_bytes()).hexdigest()==e['sha256'])
f=json.loads((p/'ts-digital-clear-validation.json').read_text())['frozen_sha256']
for path,sha in f.items(): check('frozen:'+path,hashlib.sha256((r/path).read_bytes()).hexdigest()==sha)
result={'scope':'Conditional arithmetic and file provenance only. No physical interruption/reconnect/timer validation.','passed':sum(v['passed'] for v in c),'total':len(c),'checks':c,'full_path_max_s':None,'item1_closed':False,'evidence':d['evidence'],'frozen_sha256':f}
(p/'independent-charge-cutoff-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
raise SystemExit(0 if all(v['passed'] for v in c) else 1)
