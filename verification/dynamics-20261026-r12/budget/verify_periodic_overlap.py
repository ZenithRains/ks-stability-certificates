#!/usr/bin/env python3
"""Exact finite algebra and parameter certificates for periodic overlap.

The circle-kernel sign partition and PDE implications are analytic proof
steps. This program checks their algebra and the stated rational witnesses.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json


class Poly:
    names = ('t', 'z', 'alpha', 'u', 'v', 'p', 'vx', 'P', 'V', 'm', 'U')

    def __init__(self, terms=0):
        if isinstance(terms, dict):
            self.terms = {m: F(c) for m, c in terms.items() if c}
        else:
            self.terms = {} if not terms else {(0,) * len(self.names): F(terms)}

    @classmethod
    def var(cls, name, exponent=1):
        m = [0] * len(cls.names)
        m[cls.names.index(name)] = exponent
        return cls({tuple(m): F(1)})

    def __add__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        out = dict(self.terms)
        for m, c in other.terms.items():
            out[m] = out.get(m, F(0)) + c
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.terms.items()})

    def __sub__(self, other):
        return self + -(other if isinstance(other, Poly) else Poly(other))

    def __rsub__(self, other):
        return Poly(other) + -self

    def __mul__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        out = {}
        for m, a in self.terms.items():
            for n, b in other.terms.items():
                mn = tuple(x+y for x, y in zip(m, n))
                out[mn] = out.get(mn, F(0)) + a*b
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        if n < 0:
            assert len(self.terms) == 1
            m, c = next(iter(self.terms.items()))
            return Poly({tuple(n*x for x in m): c**n})
        p = Poly(1)
        for _ in range(n):
            p = p*self
        return p


checks = []


def same(label, left, right):
    difference = left-right
    assert not difference.terms, (label, difference.terms)
    checks.append(label)


t, z, alpha, u, v, p, vx, P, variance, m, U = map(Poly.var, Poly.names)
sinh_half_L = (t**2-t**-2)*F(1, 2)
cosh_quarter_L = (t+t**-1)*F(1, 2)
sinh_half_s = (z-z**-1)*F(1, 2)
sinh_half_L_minus_half_s = (t**2*z**-1-t**-2*z)*F(1, 2)
cosh_quarter_L_minus_half_s = (t*z**-1+t**-1*z)*F(1, 2)
same('exact kernel-overlap hyperbolic identity',
     (sinh_half_s+sinh_half_L_minus_half_s)*cosh_quarter_L,
     sinh_half_L*cosh_quarter_L_minus_half_s)

beta = 1-alpha
same('expanded density-gradient coefficient',
     -alpha*(v-u)*p+(1-2*beta*u-alpha*v)*p-alpha*u*vx,
     (1+(3*alpha-2)*u-2*alpha*v)*p-alpha*u*vx)
same('mean balance from second moment',
     P-(P**2+variance), P-P**2-variance)
same('reciprocal-mean identity after clearing denominator',
     -(P-P**2-variance), -P+P**2+variance)
same('variance interval identity',
     (U+m)*P-(P**2+variance)-m*U,
     (U-P)*(P-m)-variance)

witnesses = []
for coefficient, period in [(F(99,100),F(1,2)),
                            (F(999,1000),F(1,6)),
                            (F(9999,10000),F(1,32))]:
    x = period/4
    # Starting with x^2/2, consecutive even Taylor terms have ratio
    # at most x^2/12. The whole infinite tail is bounded geometrically.
    ratio = x*x/12
    assert 0 < ratio < 1
    cosh_upper = 1+(x*x/2)/(1-ratio)
    sech_lower = 1/cosh_upper
    gap_lower = 1-coefficient*(2-sech_lower)
    assert gap_lower > 0
    witnesses.append({'alpha':str(coefficient),'period':str(period),
                      'cosh_upper':str(cosh_upper),
                      'sech_lower':str(sech_lower),
                      'positive_contraction_gap_lower':str(gap_lower)})

assert witnesses[0]['cosh_upper'] == '773/767'
assert witnesses[0]['positive_contraction_gap_lower'] == '179/77300'

root = Path(__file__).resolve().parent
proof = root/'growth-independent-periodic-stability.md'
receipt = {
    'status':'passed',
    'scope':'Exact finite algebra and rational Taylor certificates; analytic kernel and PDE proof reviewed separately.',
    'identities':checks,
    'witnesses':witnesses,
    'source_sha256':{
        proof.name:hashlib.sha256(proof.read_bytes()).hexdigest(),
        Path(__file__).name:hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    },
}
(root/'periodic-overlap-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
