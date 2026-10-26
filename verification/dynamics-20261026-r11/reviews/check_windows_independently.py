#!/usr/bin/env python3
"""Independent exact finite-mode replay of both mass-window identities.

The nonzero complex phases and coarse resolvent are reconstructed here.
These finite tests complement, and do not replace, the analytic review.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
import json


@dataclass(frozen=True)
class C:
    re: F = F(0)
    im: F = F(0)

    def __add__(self, b):
        if not isinstance(b, C):
            b = C(F(b))
        return C(self.re + b.re, self.im + b.im)

    __radd__ = __add__

    def __neg__(self):
        return C(-self.re, -self.im)

    def __sub__(self, b):
        return self + (-b)

    def __mul__(self, b):
        if not isinstance(b, C):
            b = C(F(b))
        return C(self.re*b.re-self.im*b.im,
                 self.re*b.im+self.im*b.re)

    __rmul__ = __mul__

    def conjugate(self):
        return C(self.re, -self.im)


ZERO = C()
ONE = {0: C(F(1))}


def add(*ps):
    result = {}
    for p in ps:
        for k, c in p.items():
            result[k] = result.get(k, ZERO) + c
    return {k: c for k, c in result.items() if c != ZERO}


def scale(p, c):
    return {k: c*v for k, v in p.items() if c*v != ZERO}


def mul(p, q):
    result = {}
    for j, c in p.items():
        for k, b in q.items():
            result[j+k] = result.get(j+k, ZERO) + c*b
    return {k: c for k, c in result.items() if c != ZERO}


def dx(p):
    return {k: C(F(0), F(k))*c for k, c in p.items() if k}


def resolvent(p, radius=F(1)):
    return {k: F(1, 1+radius*radius*k*k)*c for k, c in p.items()}


def zero(p):
    assert not p, p


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--scope', choices=('localized', 'periodic', 'both'), default='both')
    args = parser.parse_args()
    fixtures = []
    for mean, positive_modes in [
        (F(3, 4), {1: C(F(1, 32), F(1, 64))}),
        (F(5, 4), {1: C(F(-1, 32), F(1, 64)),
                   2: C(F(1, 64), F(-1, 96))}),
        (F(1), {3: C(F(1, 128), F(1, 64)),
                7: C(F(-1, 128), F(-1, 256))}),
    ]:
        u = {0: C(mean)}
        for k, c in positive_modes.items():
            u[k], u[-k] = c, c.conjugate()
        assert mean > 2*sum(abs(c.re)+abs(c.im)
                            for c in positive_modes.values())
        fixtures.append(u)

    checks = 0
    for u in fixtures:
        v = resolvent(u)
        vx = dx(v)
        stress = add(mul(v, v), scale(mul(vx, vx), F(-1)))
        q = add(u, scale(ONE, F(-1)))
        q2 = mul(q, q)
        zero(add(dx(stress), scale(mul(u, vx), F(-2))))
        for alpha, epsilon in [(F(0), F(1)),
                               (F(457, 500), F(1, 3000)),
                               (F(1), F(1, 100))]:
            # Full PDE assembled directly in divergence form.
            rhs = add(scale(dx(dx(u)), epsilon),
                      scale(dx(mul(u, vx)), -alpha),
                      u, scale(mul(u, u), F(-1)))
            assert rhs.get(0, ZERO) == C(F(1))-u[0]-q2.get(0, ZERO)
            for radius in (F(1), F(2), F(5, 2)):
                W = resolvent(u, radius)
                h = add(ONE, scale(W, F(-1)))
                hdot = scale(resolvent(rhs, radius), F(-1))
                stress_average = resolvent(stress, radius)
                flux = scale(add(scale(add(W, scale(u, F(-1))), epsilon),
                                 scale(add(stress_average,
                                           scale(stress, F(-1))), -alpha/2)),
                             F(1)/(radius*radius))
                zero(add(hdot, h, scale(resolvent(q2, radius), F(-1)), flux))
                # Check resolvent scaling independently on both u and stress.
                for f in (u, stress):
                    zero(add(resolvent(dx(dx(f)), radius),
                             scale(add(resolvent(f, radius), scale(f, F(-1))),
                                   -F(1)/(radius*radius))))
                checks += 1

    # Different cutoff from the author's series replay, with a complete tail bound.
    cutoff = 8
    lower = F(1)+2*sum((F(1, (1+k*k)**2)
                       for k in range(1, cutoff+1)), F(0))
    upper = lower + F(2, 3*cutoff**3)
    assert F(8, 5) < lower < upper < F(13, 8)
    assert F(8, 13)*upper < 1

    root = Path(__file__).resolve().parent.parent
    sources = []
    if args.scope in ('localized', 'both'):
        sources.append(root / 'localized-window/localized-mass-window.md')
    if args.scope in ('periodic', 'both'):
        sources.append(root / 'window/periodic-mass-window-entry.md')
    receipt = {
        'status': 'passed',
        'source_binding_scope': args.scope,
        'scope': 'Exact finite Fourier fixtures and series tail; continuum proof reviewed separately.',
        'phase_sensitive_full_PDE_window_checks': checks,
        'independent_series_cutoff': cutoff,
        'series_bound': '8/5 < S_(2*pi) < 13/8',
        'source_sha256': {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
                          for p in sources},
    }
    out = Path(__file__).with_name('independent-'+args.scope+'-window-receipt.json')
    out.write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps({'status': 'passed', 'phase_sensitive_full_PDE_window_checks': checks,
                      'series_bound': receipt['series_bound']}))


if __name__ == '__main__':
    main()
