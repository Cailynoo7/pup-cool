"""Read-only offline validation of this evidence package; no CAD/PCB tool invocation."""
import json,hashlib,collections
from pathlib import Path
B=Path(__file__).resolve().parent
def read(p):return json.loads((B/p).read_text())
def check():
 manifest=read('manifest.json')
 for name,info in manifest['files'].items():
  p=B/name
  if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=info['sha256']:raise ValueError('Hash mismatch/missing: '+name)
 state=read('evidence/pipeline-state.json');pins=read('minimal-pin-cases.json');stage=read('routing-stage-comparison.json')
 if not state['runId']==pins['source_run_id']==stage['source_run_id']==manifest['run_id']:raise ValueError('Run binding mismatch')
 assert len(pins['cases'])==8
 for c in pins['cases']:
  p,q=c['compiled_pin'],c['compiled_peer']
  assert p['is_bidirectional'] and p['can_use_push_pull'] is False and p['is_using_push_pull'] is False
  assert q['is_passive'] and (q.get('provides_power') or q.get('provides_ground'))
  assert p['subcircuit_connectivity_map_key']==q['subcircuit_connectivity_map_key']
  assert c['native_warning']['severity']=='warning' and 'Bidirectional and Power output' in c['native_warning']['description']
  assert c['app_error']['severity']=='error'
 drc=read('evidence/independent-native-drc.json');erc=read('evidence/independent-native-erc.json');v=[v for s in erc['sheets'] for v in s.get('violations',[])]
 assert not drc['unconnected_items'] and not any(x['severity']=='error' for x in drc['violations'])
 assert sum(x['type']=='pin_to_pin' for x in v)==8
 assert sum(x['code']=='kicad_erc_pin_to_pin' for x in state['diagnostics'])==8
 assert not any(x['code'] in ['pcb_sharp_trace_angles','declared_trace_sharp_angle'] for x in state['diagnostics'])
 route=next(x for x in stage['intermediate'] if x['code']=='freerouting_unrouted_items');assert route['details']['finalUnroutedCount']==61
 bat=next(x for x in stage['intermediate'] if x['code']=='freerouting_unrouted_nets')['details']['unroutedNets'];assert len(bat)==1 and bat[0]['net']=='BAT' and bat[0]['endpoints'][0]['ref']=='J2'
 return {'evidence_hashes':'matched','pin_pairs':8,'intermediate_unrouted':61,'intermediate_partial_net':'BAT/J2-1','final_unconnected':0,'geometry_DRC_errors':0,'angle_gate_findings':0,'overall_pipeline':state['status'],'scope':'Evidence assertions only; not a new Makit check or manufacturing approval'}
if __name__=='__main__':print(json.dumps(check(),ensure_ascii=False,indent=2))
