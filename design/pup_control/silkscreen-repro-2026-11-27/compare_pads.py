#!/usr/bin/env python3
"""Read-only comparison of unplaced native footprint pad definitions."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def parse_sexpr(text):
    tokens = re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^\s()]+', text)
    stack, roots = [], []
    for token in tokens:
        if token == '(':
            node = []
            (stack[-1] if stack else roots).append(node)
            stack.append(node)
        elif token == ')':
            if not stack:
                raise ValueError('Unbalanced parentheses')
            stack.pop()
        else:
            value = json.loads(token) if token.startswith('"') else token
            stack[-1].append(value)
    if stack or len(roots) != 1:
        raise ValueError('Incomplete footprint')
    return roots[0]


def pads(path):
    tree = parse_sexpr(path.read_text())
    out = []
    for node in tree:
        if not isinstance(node, list) or not node or node[0] != 'pad':
            continue
        attrs = {p[0]: p[1:] for p in node[4:] if isinstance(p, list) and p}
        out.append({
            'number': node[1], 'type': node[2], 'shape': node[3],
            'at_mm_deg': [float(x) for x in attrs.get('at', [])],
            'size_mm': [float(x) for x in attrs.get('size', [])],
            'layers': attrs.get('layers', []),
            'drill': attrs.get('drill', []),
            'roundrect_rratio': attrs.get('roundrect_rratio', []),
        })
    if not out:
        raise ValueError(f'No pads: {path}')
    return out


def compare():
    names = {'SW1': 'EVQP7A01P', 'J2': 'S2B-PH-SM4-TB_LF_SN'}
    result = {
        'scope': 'Local unplaced footprint pad data; no board/source writes.',
        'limits': 'Direct comparison, no rigid alignment or electrical-equivalence inference. Small rounding differences alone do not establish a functional defect.',
        'cases': {},
    }
    for ref, name in names.items():
        standard = pads(ROOT / 'standard-library' / (ref + '.kicad_mod'))
        current = pads(ROOT / 'baseline/native/tscircuit.pretty' / (name + '.kicad_mod'))
        result['cases'][ref] = {
            'standard_pads': standard, 'current_generated_pads': current,
            'raw_pad_definitions_identical': standard == current,
            'decision': 'Do not install as a silk-only substitution; pad numbering/shape/size requires independent verification.',
        }
    return result


if __name__ == '__main__':
    print(json.dumps(compare(), ensure_ascii=False, indent=2))
