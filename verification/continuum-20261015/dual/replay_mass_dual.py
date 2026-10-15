"""Independent Fraction upper bounds for continuous positive-potential entropy.

The normalization is integral h'' + integral (G'-c*alpha*r) + c = 1.
Every proposed state is checked away from equilibrium.  No optimizer is used
in replay: affine and step curvature kernels are checked on every interval.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import sys

sys.set_int_max_str_digits(0)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sign(value):
    return (value > 0) - (value < 0)


def verify(data):
    require(data['schema'] == 'continuous-entropy-mass-dual-v1', 'schema')
    alpha, a, V, M = (Q(data[k]) for k in ('alpha', 'a', 'V', 'M'))
    require(0 < alpha < 1 and 0 < a < 1 < V <= M, 'parameter box')
    states = data['states']
    require(0 < len(states) <= 4096, 'state count')
    density, signal = {}, {}
    c_kernel, D_mass = Q(0), Q(0)

    def event(events, node, dc, dm=Q(0)):
        old = events.get(node, (Q(0), Q(0)))
        events[node] = (old[0] + dc, old[1] + dm)

    for state in states:
        s, r, w = (Q(state[k]) for k in ('s', 'r', 'D_weight'))
        require(a <= s <= M and a <= r <= V and w > 0, 'state or weight')
        q, z, d = s - 1, r - 1, s - r
        D = q*q + z*z
        require(D > 0, 'equilibrium cannot be a normalized dual state')
        y = w / D
        D_mass += w
        if q:
            constant = y * sign(q) * s * q
            slope = -y * sign(q) * alpha * d
            left, right = sorted((s, Q(1)))
            event(density, left, constant, slope)
            event(density, right, -constant, -slope)
        if z:
            value = -y * d * sign(z)
            left, right = sorted((r, Q(1)))
            event(signal, left, value)
            event(signal, right, -value)
        C = (1-alpha)*q*z + q*q*z + alpha*z*z - alpha*q*z*z/2 + alpha*z*z*z/2
        c_kernel += y*C
    require(D_mass == 1, 'dual D-mass must equal one exactly')
    density_nodes = sorted({a, Q(1), M} | set(density))
    signal_nodes = sorted({a, Q(1), V} | set(signal))
    maximum, family, where = c_kernel, 'potential', None
    constant, slope = Q(0), Q(0)
    for left, right in zip(density_nodes, density_nodes[1:]):
        jump = density.get(left, (Q(0), Q(0)))
        constant += jump[0]
        slope += jump[1]
        for point, side in ((left, 'right'), (right, 'left')):
            value = constant + slope*point
            if value > maximum:
                maximum, family, where = value, 'density', (str(point), side)
    constant = Q(0)
    for left, right in zip(signal_nodes, signal_nodes[1:]):
        constant += signal.get(left, (Q(0), Q(0)))[0]
        if constant > maximum:
            maximum, family, where = constant, 'signal', (str(left), str(right))
    upper = Q(data['delta_upper'])
    require(maximum <= upper, 'a continuous curvature kernel exceeds the claimed upper bound')
    return {
        'status': 'exact-continuous-margin-upper-bound',
        'alpha': str(alpha), 'a': str(a), 'V': str(V), 'M': str(M),
        'normalization': 'integral h_second + integral modified_G_derivative + c = 1',
        'states': len(states), 'dual_D_mass': str(D_mass),
        'density_intervals': len(density_nodes)-1,
        'signal_intervals': len(signal_nodes)-1,
        'all_one_sided_kernel_bounds': 'passed',
        'largest_kernel_family': family, 'largest_kernel_location': where,
        'delta_upper': str(upper), 'delta_upper_decimal': float(upper),
        'strict_positive_margin_excluded': upper <= 0,
        'scope': 'this fixed comparison rectangle and normalized continuous convex entropy family',
        'external_PDE_review': 'pending',
    }, maximum


def convert(proposal):
    box = proposal['box']
    require('INVALID' not in proposal.get('status', ''), 'invalidated numerical proposal')
    states = []
    require(len(proposal['points']) == len(proposal['weights_D_float']), 'proposal point/weight count')
    weights = [Q(str(w)) for w in proposal['weights_D_float']]
    require(all(w >= 0 for w in weights), 'proposal weights must be nonnegative')
    total = sum(weights, Q(0))
    require(total > 0, 'positive proposed total mass')
    for (s, r), w in zip(proposal['points'], weights):
        if w:
            states.append({'s': str(Q(s)), 'r': str(Q(r)), 'D_weight': str(w/total)})
    data = {'schema': 'continuous-entropy-mass-dual-v1',
            **{k: box[k] for k in ('alpha', 'a', 'V', 'M')},
            'states': states, 'delta_upper': '1000000000000000000000000000000'}
    _, exact_maximum = verify(data)
    scale = 10**15
    rounded = -((-exact_maximum.numerator*scale)//exact_maximum.denominator)
    data['delta_upper'] = str(Q(rounded, scale))
    verify(data)
    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('input')
    parser.add_argument('--from-proposal', action='store_true')
    parser.add_argument('--artifact')
    parser.add_argument('--output')
    args = parser.parse_args()
    source = Path(args.input)
    data = json.loads(source.read_text())
    if args.from_proposal:
        data = convert(data)
        require(args.artifact, 'conversion requires an artifact output path')
        Path(args.artifact).write_text(json.dumps(data, indent=2)+'\n')
    report, _ = verify(data)
    artifact = Path(args.artifact) if args.from_proposal else source
    report['artifact_sha256'] = hashlib.sha256(artifact.read_bytes()).hexdigest()
    report['reviewer'] = 'Independent Codex Fraction replay; shared mathematical sources'
    if args.output:
        Path(args.output).write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
