#!/usr/bin/env python3
"""Exact parameter-stability example using the frozen alpha=.913 witness.

This generates a deterministic research example. The comparison descriptor
and generated entropy can additionally be passed to the unchanged archived
replay programs. All arithmetic below is Fraction arithmetic.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import copy
import hashlib
import json


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def find_repository():
    marker = Path('verification/continuum-20261016/shifted-positive-0913/entropy.json')
    for parent in Path(__file__).resolve().parents:
        if (parent / marker).is_file():
            return parent
    raise RuntimeError('repository root not found; pass --repository')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repository', type=Path,
                        default=None)
    parser.add_argument('--output-directory', type=Path,
                        default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    repo = args.repository.resolve() if args.repository else find_repository()
    out = args.output_directory.resolve()
    witness_path = repo / 'verification/continuum-20261016/shifted-positive-0913/entropy.json'
    descriptor_path = repo / 'verification/continuum-20261016/shifted-floor/shifted-0913-descriptor.json'
    floor_receipt_path = repo / 'verification/continuum-20261016/shifted-floor/shifted-0913-receipt.json'
    assert digest(witness_path) == 'fcd3186616915541205be51cc3cf38e14abd2db1de9d1a3b7c1910fb284d5e0a'
    assert digest(descriptor_path) == '7868cfe23305058589e175e732d7e84cd1ab19aa0e86ff2e49c7d10882be903c'
    witness = json.loads(witness_path.read_text())
    descriptor = json.loads(descriptor_path.read_text())
    floor_receipt = json.loads(floor_receipt_path.read_text())
    alpha0 = F(witness['alpha'])
    increment = F(1, 100000000000)
    alpha1 = alpha0 + increment
    assert alpha0 == F(913, 1000) and alpha1 == F(91300000001, 100000000000)
    a, V, M = (F(witness[key]) for key in ('a', 'V', 'M'))
    assert all(F(descriptor['target'][key]) == F(witness[key]) for key in ('a', 'V', 'M'))
    c, delta0 = F(witness['potential_coefficient']), F(witness['delta'])
    k = [[F(x) for x in row] for row in witness['h_Bernstein_curvatures']]
    m = [[F(x) for x in row] for row in witness['m_Bernstein_coefficients']]
    h_knots = list(map(F, witness['h_knots']))
    g_knots = list(map(F, witness['signal_knots']))
    K, D = max(map(max, k)), max(map(max, m))
    assert min(map(min, k)) > 0 and min(map(min, m)) > 0 and c > 0
    mass = c + sum(((hi-lo)*sum(row)/len(row)
                    for lo,hi,row in zip(h_knots,h_knots[1:],k)), F(0))
    mass += sum(((hi-lo)*sum(row)/len(row)
                 for lo,hi,row in zip(g_knots,g_knots[1:],m)), F(0))
    assert mass == 1
    # G_1=G_0+c*(alpha1-alpha0)*(r^2-1)/2 leaves m and mass unchanged.
    # H=s*h'-h = int_1^s t*k(t)dt, so |H|<=K*M*|s-1|.
    # |H+c*(r^2-1)/2|*|s-r| <= 2*(K*M+c*V)*W.
    alpha_lipschitz = 2 * (K*M + c*V)
    retained_lower = delta0 - increment*alpha_lipschitz
    declared_margin = F(1, 1250000)
    assert retained_lower > declared_margin > 0

    # Recheck every scalar inequality directly with the already certified
    # conservative C and N. S,P,R,A,B are unchanged, so their bounds remain valid.
    S, P = F(descriptor['square_S']), F(descriptor['square_P'])
    I, C, N = F(floor_receipt['I']), F(floor_receipt['C']['lower']), F(floor_receipt['N']['upper'])
    square_K = 1-alpha1/2+P*(1+S)
    c1 = 2-alpha1/2-(S*S+S-2*P)
    c0 = alpha1/2-(P*P+(1+S)*P)
    initial = F(descriptor['initial_a'])
    initial_margin = square_K-alpha1/(1-(1-alpha1)*initial)
    compatibility = (1-square_K)*N-max(F(0),I+C)**2
    assert c1 > 0 and c0 > 0 and alpha1 < square_K < 1
    assert initial_margin > 0 and compatibility > 0
    stages = []
    floor = initial
    for raw in descriptor['stages']:
        ceiling, floor_out = F(raw['V']), F(raw['a_out'])
        shift = floor*I+C*ceiling
        signal = square_K*ceiling**2+max(F(0),shift)**2/N-ceiling
        derivative = 2*square_K*ceiling-1+(2*C*shift/N if shift>0 else 0)
        density = (1-alpha1*ceiling)/(1-alpha1)-floor_out
        assert signal > 0 and derivative > 0 and density > 0
        stages.append({'signal':str(signal),'derivative':str(derivative),'density':str(density)})
        floor = floor_out
    upper_margin = M-(1-alpha1*a)/(1-alpha1)
    assert upper_margin > 0
    fixed_box_density_increment_cap = (1-alpha0)*F(floor_receipt['upper_density_margin'])/(M-a)
    assert increment < fixed_box_density_increment_cap

    new_witness = copy.deepcopy(witness)
    new_witness['scope'] = 'deterministic parameter-stability example on the unchanged shifted rectangle'
    new_witness['alpha'] = str(alpha1)
    new_witness['delta'] = str(declared_margin)
    new_descriptor = copy.deepcopy(descriptor)
    new_descriptor['alpha'] = str(alpha1)
    out.mkdir(parents=True, exist_ok=True)
    candidate_path = out / 'strict-extension-entropy.json'
    extended_descriptor_path = out / 'strict-extension-descriptor.json'
    candidate_path.write_text(json.dumps(new_witness, indent=2)+'\n')
    extended_descriptor_path.write_text(json.dumps(new_descriptor, indent=2)+'\n')
    receipt = {
        'status':'exact strict parameter extension passed',
        'old_alpha':str(alpha0),'new_alpha':str(alpha1),'increment':str(increment),
        'old_margin':str(delta0),'declared_margin':str(declared_margin),
        'retained_margin_lower_bound':str(retained_lower),
        'alpha_relative_residual_lipschitz':str(alpha_lipschitz),
        'K':str(K),'D':str(D),'mass':str(mass),
        'same_rectangle':{key:witness[key] for key in ('a','V','M')},
        'square_gradient_remainder':str(c1),'square_signal_remainder':str(c0),
        'initial_margin':str(initial_margin),'compatibility_margin':str(compatibility),
        'comparison_stages':stages,'upper_density_margin':str(upper_margin),
        'fixed_box_upper_density_increment_cap':str(fixed_box_density_increment_cap),
        'source_sha256':{
            str(witness_path.relative_to(repo)):digest(witness_path),
            str(descriptor_path.relative_to(repo)):digest(descriptor_path),
            str(floor_receipt_path.relative_to(repo)):digest(floor_receipt_path),
            Path(__file__).name:digest(Path(__file__)),
        },
        'generated_sha256':{
            candidate_path.name:digest(candidate_path),
            extended_descriptor_path.name:digest(extended_descriptor_path),
        },
        'scope':'quantitative openness example for finite strict shifted-calibration chains and continuous entropy feasibility',
    }
    (out/'strict-extension-audit.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({key:receipt[key] for key in ('status','new_alpha','declared_margin','mass')}))


if __name__ == '__main__':
    main()
