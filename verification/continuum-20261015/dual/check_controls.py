"""Acceptance and rejection controls for the continuous-kernel research replay."""
from copy import deepcopy
from fractions import Fraction as Q
import json
from pathlib import Path
from replay_mass_dual import convert, verify


def run():
    good = {
        'schema': 'continuous-entropy-mass-dual-v1',
        'alpha': '9/10', 'a': '1/2', 'V': '11/10', 'M': '6',
        'states': [{'s': '1', 'r': '1/2', 'D_weight': '1'}],
        'delta_upper': '2',
    }
    report, maximum = verify(good)
    assert maximum == 2
    rejected = []

    def reject(label, mutate):
        data = deepcopy(good)
        mutate(data)
        try:
            verify(data)
        except (ValueError, KeyError, ZeroDivisionError):
            rejected.append(label)
        else:
            raise AssertionError(label)

    reject('zero equilibrium denominator', lambda d: d['states'][0].update(r='1'))
    reject('incorrect total mass', lambda d: d['states'][0].update(D_weight='2'))
    reject('negative weight', lambda d: d['states'][0].update(D_weight='-1'))
    reject('state outside rectangle', lambda d: d['states'][0].update(r='1/4'))
    reject('insufficient continuous upper', lambda d: d.update(delta_upper='1999/1000'))
    reject('invalid parameter box', lambda d: d.update(alpha='1'))
    reject('empty support', lambda d: d.update(states=[]))
    proposal = {'box': {k: good[k] for k in ('alpha', 'a', 'V', 'M')},
                'points': [['1', '1/2']], 'weights_D_float': []}
    try:
        convert(proposal)
    except ValueError:
        rejected.append('proposal length mismatch')
    else:
        raise AssertionError('proposal length mismatch')
    return {'status': 'passed', 'valid_exact_fixture': str(maximum),
            'rejected_controls': rejected, 'count': len(rejected)}


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--output')
    args = parser.parse_args()
    result = run()
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
