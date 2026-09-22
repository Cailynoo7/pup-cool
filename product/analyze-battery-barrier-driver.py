#!/usr/bin/env python3
"""Conditional arithmetic and provenance only, never an electrical qualification."""
import json,hashlib,math
from pathlib import Path
r=Path(__file__).resolve().parent.parent;p=r/'product'
d=json.loads((p/'battery-barrier-driver-research.json').read_text()); checks=[]
def ck(n,b): checks.append({'name':n,'passed':bool(b)})
ck('research_not_installed',d['installed'] is False)
ck('readiness_not_promoted',not d['bom_ready'] and not d['item1_closed'])
ck('no_part_selected',all(x['quantity_selected']==0 for x in d['items']))
ck('system_limits_remain_unknown',all(x is None for x in d['maximums'].values()))
e=d['conditional_examples'];g=e['gate_pullup'];s=e['static_pullup_on'];q=e['gate_charge'];b=e['diode_discharge']
ck('conditional_gate_offset',math.isclose(g['R_nom_ohm']*(1+g['R_tolerance'])*g['assumed_sink_a'],g['steady_abs_vgs_v']))
ck('conditional_gate_sink_current',math.isclose((s['source_v']-s['ideal_sink_v'])/s['R_min_ohm'],s['current_a']))
ck('Q_over_I_is_only_conditional',math.isclose(q['datasheet_test_Qg_c']/q['example_min_net_restore_current_a'],q['quotient_s']))
ck('diode_voltage_sensitivity',math.isclose(b['pack_v']-b['assumed_drop_v'],b['BQ_BAT_v']))
ck('diode_heat_sensitivity',math.isclose(b['assumed_drop_v']*b['load_a'],b['diode_power_w']))
ck('examples_not_selected',e['not_selected'])
for x in d['evidence']: ck('pdf:'+x['path'],hashlib.sha256((r/x['path']).read_bytes()).hexdigest()==x['sha256'])
f=json.loads((p/'ts-digital-clear-validation.json').read_text())['frozen_sha256']
for path,sha in f.items(): ck('frozen:'+path,hashlib.sha256((r/path).read_bytes()).hexdigest()==sha)
out={'passed':sum(x['passed'] for x in checks),'total':len(checks),'scope':'Conditional arithmetic and PDF/frozen-file provenance only. No gate/diode transient, cutoff, discharge or timer proof.','checks':checks,'frozen_sha256':f,'evidence':d['evidence'],'full_fault_to_inhibit_max_s':None,'item1_closed':False}
(p/'battery-barrier-driver-validation.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False,indent=2))
raise SystemExit(0 if all(x['passed'] for x in checks) else 1)
