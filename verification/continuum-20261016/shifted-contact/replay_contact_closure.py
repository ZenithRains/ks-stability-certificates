#!/usr/bin/env python3
"""Exact contact-closure checks for a fixed zero dual; standard library only."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import sys
sys.set_int_max_str_digits(0)


def require(test, label):
    if not test:
        raise ValueError(label)


def sign(q):
    return (q > 0) - (q < 0)


def verify(source):
    raw = source.read_bytes()
    data = json.loads(raw)
    require(data['schema'] == 'continuous-entropy-mass-dual-v1', 'dual schema')
    alpha, a, V, M = (Q(data[k]) for k in ('alpha', 'a', 'V', 'M'))
    require(0 < alpha < 1 and 0 < a < 1 < V <= M, 'rectangle')
    require(Q(data['delta_upper']) == 0, 'zero upper bound')
    density, signal, ss = {}, {}, []
    c_sum = weight_sum = Q(0)

    def event(target, point, constant, slope=Q(0)):
        v = target.get(point, (Q(0), Q(0)))
        target[point] = (v[0] + constant, v[1] + slope)

    for state in data['states']:
        s, r, w = (Q(state[k]) for k in ('s', 'r', 'D_weight'))
        require(a <= s <= M and a <= r <= V and w > 0, 'positive state')
        q, z, d = s - 1, r - 1, s - r
        W = q*q + z*z
        require(W > 0, 'non-equilibrium state')
        y = w / W
        weight_sum += w
        ss.append(s)
        if q:
            left, right = sorted((s, Q(1)))
            c0, c1 = y*sign(q)*s*q, -y*sign(q)*alpha*d
            event(density, left, c0, c1)
            event(density, right, -c0, -c1)
        if z:
            left, right = sorted((r, Q(1)))
            b0 = -y*d*sign(z)
            event(signal, left, b0)
            event(signal, right, -b0)
        # Direct coefficient of c after G=alpha*c*(r^2-1)/2+integral m.
        c_sum += y*(s*q*z-alpha*(r*r-1)*d/2)
    require(weight_sum == 1, 'mass normalization')
    require(c_sum <= 0, 'potential kernel')
    left_flat, right_flat = min(ss), max(ss)
    density_nodes = sorted({a, M, Q(1)} | set(density))
    c0 = c1 = Q(0)
    internal = total_density = 0
    zero_endpoints = 0
    for left, right in zip(density_nodes, density_nodes[1:]):
        dc0, dc1 = density.get(left, (Q(0), Q(0)))
        c0 += dc0
        c1 += dc1
        vl, vr = c0+c1*left, c0+c1*right
        require(vl <= 0 and vr <= 0, 'density endpoint kernel')
        total_density += 1
        zero_endpoints += int(vl == 0) + int(vr == 0)
        if left_flat <= left < right <= right_flat:
            require(c0+c1*(left+right)/2 < 0,
                    'strict negative midpoint on forced-flat interval')
            internal += 1
    signal_nodes = sorted({a, V, Q(1)} | set(signal))
    b0 = Q(0)
    for left, right in zip(signal_nodes, signal_nodes[1:]):
        b0 += signal.get(left, (Q(0), Q(0)))[0]
        require(b0 <= 0, 'signal kernel')

    # Once h=h'=0 on this interval, these two states force c=0.
    slow, shigh, r0 = Q(3, 4), Q(9, 8), Q(99, 100)
    require(left_flat < slow < 1 < shigh < right_flat,
            'flat states lie strictly in forced-flat interval')
    require(a < r0 < 1 and slow < r0 < shigh, 'signal test state')
    low_bound = -slow*(slow-1)*(r0-1)/(r0-slow)
    high_bound = shigh*(shigh-1)*(r0-1)/(shigh-r0)
    require(low_bound == -Q(1, 128), 'lower G bound')
    require(high_bound == -Q(1, 96), 'upper G bound')
    require(low_bound > high_bound, 'positive c contradiction')

    # Explicit normalized W^{2,infinity} zero-margin optimizer.
    beta = 1-alpha
    t = (1-alpha*V)/beta
    T = (1-alpha*t)/beta
    p = 11
    margin = (beta*p+alpha)*a-alpha*V
    require(a < t < 1 and p >= 2 and margin >= 0,
            'normalized boundary-layer optimizer')
    require(t <= left_flat < 1 and V < right_flat < T < M,
            'flat interval extends from the zero signal state')
    b = (1-alpha*a)/beta
    require(V < b < M, 'upper quadratic boundary-layer optimizer')
    return {
        'status': 'exact-zero-dual-contact-closure',
        'dual_sha256': sha256(raw).hexdigest(),
        'dual_states': len(data['states']),
        'density_intervals_checked': total_density,
        'internal_strict_midpoints_checked': internal,
        'signal_intervals_checked': len(signal_nodes)-1,
        'potential_kernel': str(c_sum),
        'forced_flat_interval': [str(left_flat), str(right_flat)],
        'extended_flat_interval': [str(t), str(T)],
        'zero_signal_interval': [str(t), str(V)],
        'boundary_layer_widths': [str(t-a), str(M-T)],
        'flat_test_density_states': [str(slow), str(shigh)],
        'flat_test_signal_state': str(r0),
        'G_over_c_lower': str(low_bound),
        'G_over_c_upper': str(high_bound),
        'positive_potential_coefficient_excluded': True,
        'optimizer': {'c': '0', 'G': '0', 'power': p, 't': str(t),
                      'width': str(t-a), 'curvature_mass': '1',
                      'fiber_factor_lower_bound': str(margin)},
        'upper_quadratic_optimizer': {'c': '0', 'G': '0', 'power': 2,
                                     'b': str(b), 'width': str(M-b),
                                     'curvature_mass': '1'},
        'scope': 'fixed rectangle; convex anchored C1 entropy and Lipschitz G',
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('dual', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    receipt = verify(args.dual)
    receipt['verifier_sha256'] = sha256(Path(__file__).read_bytes()).hexdigest()
    text = json.dumps(receipt, indent=2)+'\n'
    if args.output:
        args.output.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
