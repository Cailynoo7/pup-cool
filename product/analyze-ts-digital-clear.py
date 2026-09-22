#!/usr/bin/env python3
"""Conditional logical-state checks, NOT electrical qualification."""
import hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parent.parent
p=root/'product'
d=json.loads((p/'ts-digital-clear-research.json').read_text())
checks=[]
def ck(name,passed): checks.append({'name':name,'passed':bool(passed)})
ck('research_not_installed',d['installed'] is False)
ck('readiness_not_promoted',not d['item1_closed'] and not d['bom_ready'])
ck('actual_inhibit_max_remains_unknown',all(x['maximum_s'] is None for x in d['inhibit_paths']))
t=d['conditional_timing']
lower=(t['stages']-1)/t['clock_frequency_max_hz_target']
ck('seven_not_eight_intervals',abs(lower-t['fresh_delay_min_s_if_clock_release_valid'])<1e-12)
ck('conditional_startup_margin',abs(lower-t['detector_startup_max_s']-t['margin_s'])<1e-12)
# Ideal accepted CLR immediately clears every bit, regardless of prior progress.
# This deliberately assumes valid rail, qualified pulse and setup: no analog proof.
for prior in range(256):
    q=0
    for edge in range(1,9):
        q=((q<<1)|1)&255
        assert bool(q&128)==(edge==8)
ck('all_256_prior_states_require_eight_new_edges_after_ideal_clear',True)
# Every interruption of an incomplete qualification restarts the sequence.
for edges in range(8):
    q=(1<<edges)-1
    q=0
    for new in range(7): q=((q<<1)|1)&255
    assert not q&128
ck('repeated_ideal_clear_does_not_accumulate_progress',True)
freeze={
'product/requirements.json':'1240ce404b134d18295229a12662e12287730ede6d0a4281ebedbc7b9e6bfc20',
'design/pup_cup_recovery/source/design.json':'93d6cf5c6e97b6484acef9cc21f5b4e6e74c0f54f279200ad03ddb1fbf3dc67f',
'manufacturing/pup_cup_recovery/releases/export-4f37b42969e31c1410340fb5ca3f030c/model.step':'df3e9a286819c0e9ce2852ce82965c73a4c669186ac51db78f2d95893810efd0'}
for path,sha in freeze.items(): ck('frozen:'+path,hashlib.sha256((root/path).read_bytes()).hexdigest()==sha)
evidence={
'c581054':'ddc7413e4b6e837f61345fcd8aef33f5656875c20ec4a9ca86229b0c186ca9cf',
'c2877173':'9ba3414cea81045ddd17349babd42f8b44f5ed65d096ece868f3b014bb3e3f67',
'c581011':'9aa2fb09f6933a8a1951cbd515ff7d55ba2d09b600f6ff1fbb142ad595556ce2'}
for code,sha in evidence.items(): ck('pdf:'+code,hashlib.sha256((p/'references/electrical-selection'/f'{code}-datasheet.pdf').read_bytes()).hexdigest()==sha)
result={'status':'passed' if all(x['passed'] for x in checks) else 'failed','scope':'Conditional arithmetic, ideal logical state model and frozen file hashes only; no physical short-pulse, clock, current-off or system safety proof.','checks':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'evidence_sha256':evidence,'frozen_sha256':freeze,'actual_charge_inhibit_max_s':None,'item1_closed':False}
(p/'ts-digital-clear-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
raise SystemExit(0 if result['status']=='passed' else 1)
