#!/usr/bin/env python3
"""Offline integrity and retained-evidence checks; never alters the project."""
import collections
import hashlib
import json
from pathlib import Path
import sys
sys.dont_write_bytecode = True
from compare_pads import compare

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text())


def verify():
    manifest = read('SHA256SUMS.json')
    expected = set(manifest['files'])
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
              if p.is_file() and '__pycache__' not in p.parts
              and p.name != 'SHA256SUMS.json'}
    assert expected == actual, 'Missing or unexpected package files'
    for name, info in manifest['files'].items():
        data = (ROOT / name).read_bytes()
        assert len(data) == info['size_bytes'], 'Size mismatch: ' + name
        assert hashlib.sha256(data).hexdigest() == info['sha256'], 'Hash mismatch: ' + name
    context = read('context.json')
    state = read('baseline/reports/state.json')
    assert state['runId'] == context['baseline_run_id']
    board_hash = hashlib.sha256((ROOT / 'baseline/native/pup_control.kicad_pcb').read_bytes()).hexdigest()
    assert board_hash == context['original_check_summary']['board_sha256']
    drc = read('baseline/reports/kicad-drc.json')
    assert not drc['unconnected_items'], 'Baseline has opens'
    assert not [v for v in drc['violations'] if v['severity'] == 'error']
    counts = collections.Counter(v['type'] for v in drc['violations'])
    assert counts == {'lib_footprint_mismatch': 13, 'silk_edge_clearance': 7, 'silk_overlap': 2}
    independent = read('verification/native-drc.json')
    assert not independent['unconnected_items']
    assert not [v for v in independent['violations'] if v['severity'] == 'error']
    assert collections.Counter(v['type'] for v in independent['violations']) == counts
    assert compare() == read('case-C-pad-mismatch.json'), 'Pad comparison differs'
    assert all(not case['raw_pad_definitions_identical'] for case in compare()['cases'].values())
    graphics = read('case-A-outline/baseline-SW1-graphics.json')
    assert len(graphics) == 6 and all(x['type'] == 'pcb_silkscreen_path' for x in graphics)
    preservation = read('verification/preservation.json')
    assert preservation['changed_existing_files'] == []
    assert preservation['missing_existing_files'] == []
    return {'integrity': 'PASS', 'files_verified': len(expected),
            'baseline_run_id': state['runId'],
            'independent_DRC': {'opens': 0, 'geometry_errors': 0, 'warnings': 22},
            'silk_findings': 9, 'two_standard_substitutions_rejected': True,
            'limits': 'Does not repeat the historical style experiment or supplier HTTP requests; not manufacturing approval.'}


if __name__ == '__main__':
    try:
        print(json.dumps(verify(), ensure_ascii=False, indent=2))
    except (AssertionError, OSError, ValueError, KeyError) as error:
        print('FAIL: ' + str(error), file=sys.stderr)
        sys.exit(1)
