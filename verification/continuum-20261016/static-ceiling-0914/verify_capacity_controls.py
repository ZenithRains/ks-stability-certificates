#!/usr/bin/env python3
"""Rejection checks for the exact static-capacity descriptor."""
from copy import deepcopy
from pathlib import Path
import hashlib
import json
import replay_capacity as replay


def main():
    root = Path(__file__).resolve().parent
    source = root / 'capacity-trial.json'
    original = json.loads(source.read_text())
    assert replay.verify(original)['status'] == 'PASS'
    changes = {
        'wrong characteristic floor': {'a': '1/2'},
        'increasing density shape': {'shape_values': ['1', '2', '0']},
        'nonzero outer shape': {'shape_values': ['1', '1/2', '1/4']},
        'zero claimed gap': {'gap_floor': '0'},
        'nonnegative claimed slope': {'slope_ceiling': '0'},
        'inflated capacity gap': {'gap_floor': '1/10000000'},
        'inflated negative slope': {'slope_ceiling': '-1/10'},
        'false density upper bound': {'density_upper': '6/5'},
    }
    results = {}
    for name, patch in changes.items():
        trial = deepcopy(original)
        trial.update(patch)
        try:
            replay.verify(trial)
        except (AssertionError, ValueError):
            results[name] = 'REJECT'
        else:
            raise AssertionError('invalid descriptor accepted: ' + name)
    receipt = {
        'status': 'PASS', 'rejected': len(results), 'controls': results,
        'source_sha256': {
            p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in (source, root / 'replay_capacity.py', Path(__file__))
        },
    }
    (root / 'capacity-controls.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps({'status': 'PASS', 'rejected': len(results)}))


if __name__ == '__main__':
    main()
