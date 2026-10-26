#!/usr/bin/env python3
"""Exact symbolic checks of the algebra in the mismatch-window proof.

Standard library only. These polynomial identities verify the indicated
algebra, not parabolic comparison, compactness, or the local-basin theorem.
"""
from fractions import Fraction
from pathlib import Path
import hashlib
import json

NAMES = ('alpha', 'lam', 'u', 'v', 'lap_h', 'grad_h_sq', 'cross', 'a', 'D', 'z', 'A', 'B')
DIM = len(NAMES)

class P:
    def __init__(self, terms=None):
        self.terms = {m: Fraction(c) for m, c in (terms or {}).items() if c}
    @staticmethod
    def const(x):
        return P({(0,) * DIM: Fraction(x)})
    @staticmethod
    def var(name):
        m = [0] * DIM
        m[NAMES.index(name)] = 1
        return P({tuple(m): 1})
    def __add__(self, other):
        if not isinstance(other, P): other = P.const(other)
        out = dict(self.terms)
        for m, c in other.terms.items(): out[m] = out.get(m, 0) + c
        return P(out)
    __radd__ = __add__
    def __neg__(self): return P({m: -c for m, c in self.terms.items()})
    def __sub__(self, other): return self + (-other if isinstance(other, P) else -P.const(other))
    def __rsub__(self, other): return P.const(other) - self
    def __mul__(self, other):
        if not isinstance(other, P): other = P.const(other)
        out = {}
        for m, c in self.terms.items():
            for n, d in other.terms.items():
                mn = tuple(x + y for x, y in zip(m, n))
                out[mn] = out.get(mn, 0) + c * d
        return P(out)
    __rmul__ = __mul__

alpha, lam, u, v, lap_h, grad_h_sq, cross, a, D, z, A, B = [P.var(n) for n in NAMES]
checks = []
def equal(name, left, right):
    assert not (left - right).terms, name
    checks.append(name)

# Divide the density equation by u and insert Delta v = v-u,
# Delta u/u = Delta log(u) + |grad log(u)|^2.
lhs = lap_h + grad_h_sq - alpha * lam * cross - alpha * lam * (v-u) + lam * (1-u)
rhs = lap_h + grad_h_sq - alpha * lam * cross + lam * (1-u+alpha*(u-v))
equal('exact logarithmic PDE identity', lhs, rhs)

# Denominator-cleared unforced p_- and p_+ flow identities, z=exp(-lam*t).
equal('lower logarithmic logistic branch', -lam*A*z, -lam*((1+A*z)-1))
equal('upper logarithmic logistic branch', -lam*B*z, -lam*(1-(1-B*z)))

# e^(lam*T)=2+1/(aD) equals the unsimplified sum in the proof.
# Multiply by aD; 1/E=(1+D)/D.
equal('waiting-time simplification', 2*a*D+1, a*D+(1-a)+a*(1+D))

# Exact positive numerators of the two strict branch margins.
# z_T=aD/(1+2aD), E=D/(1+D), a in (0,1], D>0.
equal('lower branch margin numerator', D*(1+2*a*D)-(1-a)*D, a*D*(1+2*D))
equal('upper branch margin numerator', D*(1+2*a*D)-a*D*(1+D), D*((1-a)+a*D))
equal('delta versus square-root parameter', (1+D)*(1+D)-1, 2*D+D*D)

root = Path(__file__).resolve().parent
proof = root / 'mismatch-window-and-entire-reduction.md'
receipt = {
    'status': 'all exact polynomial identities passed',
    'identity_count': len(checks),
    'checks': checks,
    'analytic_scope': 'The PDE comparison, scalar barrier order, occupancy, and compactness arguments require the separate proof review.',
    'proof_sha256': hashlib.sha256(proof.read_bytes()).hexdigest(),
    'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
out = root / 'mismatch-identity-receipt.json'
out.write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt, indent=2))
