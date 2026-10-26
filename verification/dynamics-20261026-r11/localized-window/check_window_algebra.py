#!/usr/bin/env python3
"""Exact polynomial checks accompanying localized-mass-window.md.

These checks cover algebra only. Kernel estimates, regularity and the PDE
entry implication are proved in the note and reviewed independently.
"""
from fractions import Fraction as Q
from pathlib import Path
import json


class Poly:
    names = ('v', 'vx', 'vxx', 'vxxx', 'a', 'k', 'r')

    def __init__(self, data=0):
        if isinstance(data, dict):
            self.d = {m: Q(c) for m, c in data.items() if c}
        else:
            self.d = {} if not data else {(0,) * len(self.names): Q(data)}

    @classmethod
    def var(cls, name):
        m = [0] * len(cls.names)
        m[cls.names.index(name)] = 1
        return cls({tuple(m): 1})

    def __add__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        out = dict(self.d)
        for m, c in other.d.items():
            out[m] = out.get(m, 0) + c
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.d.items()})

    def __sub__(self, other):
        return self + -other if isinstance(other, Poly) else self + -Poly(other)

    def __rsub__(self, other):
        return Poly(other) + -self

    def __mul__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        out = {}
        for m, c in self.d.items():
            for n, b in other.d.items():
                p = tuple(x + y for x, y in zip(m, n))
                out[p] = out.get(p, 0) + c * b
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        out = Poly(1)
        for _ in range(n):
            out = out * self
        return out

    def diff(self, name):
        i = self.names.index(name)
        out = {}
        for m, c in self.d.items():
            if m[i]:
                n = list(m)
                n[i] -= 1
                out[tuple(n)] = c * m[i]
        return Poly(out)


v, vx, vxx, vxxx, a, k, r = map(Poly.var, Poly.names)


def dx(p):
    return p.diff('v') * vx + p.diff('vx') * vxx + p.diff('vxx') * vxxx


checks = {}


def zero(name, p):
    assert not p.d, (name, p.d)
    checks[name] = True


u = v - vxx
D = v**2 - vx**2
q = u - 1
zero('stress_derivative', dx(D) - 2*u*vx)
zero('stress_second_derivative', dx(dx(D)) - 2*dx(u*vx))
zero('reaction_square_completion', u-u**2+q+q**2)

# If f=a-k*r, the derivative of -exp(-r)*P is exp(-r)*(P-P_r).
f = a-k*r
P = f**2-2*k*f+2*k**2
zero('exponential_integral_antiderivative', P-P.diff('r')-f**2)
# Exact coefficient arithmetic for the elementary terminal-cost lower bound.
assert Q(1,4)*Q(1,2)*Q(1,2) == Q(1,16)
assert Q(1,16)-Q(1,32) == Q(1,32)
checks['terminal_cost_coefficient'] = True
checks['nonentry_scale_coefficient'] = True

receipt = {
    'status': 'passed',
    'scope': 'exact polynomial and rational identities; analytic PDE claims reviewed separately',
    'checks': checks,
}
path = Path(__file__).with_name('window-algebra-receipt.json')
path.write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt))
