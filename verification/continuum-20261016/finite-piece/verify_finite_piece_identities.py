#!/usr/bin/env python3
"""Formal Fraction-polynomial checks accompanying finite-piece-continuum-completeness.md.

This verifies the displayed algebra. The analytic density theorem is proved
in the note, including its uniform relative-W bounds.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json

NAMES = ('q', 'z', 'p', 'g', 'h', 'c', 'alpha',
         'theta_q', 'theta_z', 'theta_rho', 'k', 'b')
NV = len(NAMES)
ZERO = (0,) * NV


class P(dict):
    def __add__(self, other):
        other = polynomial(other)
        out = P(self)
        for mon, value in other.items():
            out[mon] = out.get(mon, F(0)) + value
            if not out[mon]:
                del out[mon]
        return out

    __radd__ = __add__

    def __neg__(self):
        return P({mon: -value for mon, value in self.items()})

    def __sub__(self, other):
        return self + (-polynomial(other))

    def __rsub__(self, other):
        return polynomial(other) + (-self)

    def __mul__(self, other):
        other = polynomial(other)
        out = P()
        for amon, avalue in self.items():
            for bmon, bvalue in other.items():
                mon = tuple(a + b for a, b in zip(amon, bmon))
                out[mon] = out.get(mon, F(0)) + avalue * bvalue
                if not out[mon]:
                    del out[mon]
        return out

    __rmul__ = __mul__

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        out = polynomial(1)
        for _ in range(power):
            out = out * self
        return out


def polynomial(value):
    if isinstance(value, P):
        return value
    value = F(value)
    return P({ZERO: value}) if value else P()


def variable(index):
    mon = list(ZERO)
    mon[index] = 1
    return P({tuple(mon): F(1)})


q, z, p, g, h, c, alpha, tq, tz, tr, k, b = (
    variable(i) for i in range(NV)
)
beta = 1 - alpha


def leading(pv, gv):
    return (beta * q + alpha * z) * pv - (q - z) * gv + c * q * z


checks = {}
full = (1 + q) * q * p - (
    alpha * ((1 + q) * p - h) + g
) * (q - z) + c * (1 + q) * q * z
remainder = q**2 * p - alpha * q * p * (q-z) + alpha*h*(q-z) + c*q**2*z
assert not full - leading(p, g) - remainder
checks['full_joint_minus_leading_remainder'] = True

quadratic = beta*k*q**2 + (alpha*k-b+c)*q*z + b*z**2
assert not leading(k*q, b*z) - quadratic
checks['quadrant_tangent_quadratic'] = True

patched_p = (1-tq)*p+tq*k*q
patched_g = (1-tz)*g+tz*b*z
mixture = (1-tr)*leading(p, g)+tr*leading(k*q, b*z)
error = (tq-tr)*(k*q-p)*(beta*q+alpha*z)-(tz-tr)*(b*z-g)*(q-z)
assert not leading(patched_p, patched_g)-mixture-error
checks['unequal_cutoff_mixing_identity'] = True

# The negative margin of the elementary finite-piece zero-approximating
# family is at least -epsilon/(1-a-epsilon)^2; its support is away from 1.
controls = []
for a in (F(1, 4), F(1, 2), F(3, 4)):
    previous = None
    for n in (4, 8, 16, 32):
        eps = (1-a)/n
        lower = -eps/(1-a-eps)**2
        assert lower < 0
        if previous is not None:
            assert previous < lower
        previous = lower
        controls.append({'a': str(a), 'epsilon': str(eps), 'margin_lower': str(lower)})

root = Path(__file__).resolve().parents[3]
receipt = {
    'status': 'PASS',
    'formal_polynomial_identities': checks,
    'rational_zero_supremum_controls': controls,
    'scope': 'algebra checks accompanying the analytic finite-piece density proof',
    'sha256': {
        name: hashlib.sha256((root/name).read_bytes()).hexdigest()
        for name in ('theory/finite-piece-continuum-completeness.md',
                     'verification/continuum-20261016/finite-piece/verify_finite_piece_identities.py')
    },
}
print(json.dumps(receipt, indent=2, sort_keys=True))
