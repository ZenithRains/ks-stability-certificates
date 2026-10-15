#!/usr/bin/env python3
"""Check a Keller--Segel signal square identity and its stability thresholds.

Dependencies: sympy, mpmath.
Run: python ks_signal_square_check.py

This verifies algebraic coefficients and computes high-precision scalar roots.
It does not numerically solve the PDE or replace its comparison/entropy proof.
The reported root decimals are numerical approximations, not interval certificates.
"""
from __future__ import annotations

import mpmath as mp
import sympy as sp


def check_algebra() -> None:
    a, eta, r = sp.symbols("alpha eta r", real=True)
    A, C, T, G, V2, g, H0 = sp.symbols("A C T G V2 g H0", real=True)
    # A=B(u^2), C=B(v^2), T=B(uv), G=B(|grad v|^2).
    # V2=v(x)^2, g=|grad v(x)|^2.
    # eta=1/d and H0=B(|Hess v|^2-eta*(Delta v)^2).
    beta = 1-a+a*eta
    kappa = beta*r+a/2-a*eta
    original = ((1-a)*A + a*(V2+g)/2 + a*C/2
                + 3*a*G/2 + a*(eta*(A-2*T+C)+H0))
    squares = (kappa*V2 + beta*(A-2*r*T+r*r*C)
               + (2*kappa+a/2)*G + a*g/2 + a*H0)
    defect = sp.factor((original-squares).subs(T, (V2+C)/2+G))
    constraint = beta*r*(r-1)-a/2
    assert sp.simplify(defect + constraint*C) == 0
    discriminant = sp.expand((1+a*eta)**2-a*a)
    root_r = (1+sp.sqrt(discriminant)/beta)/2
    assert sp.simplify(constraint.subs(r, root_r)) == 0
    explicit_kappa = (1-a*eta+sp.sqrt(discriminant))/2
    assert sp.simplify(kappa.subs(r, root_r)-explicit_kappa) == 0
    print("PASS: exact square identity using B(uv)=(v^2+B(v^2))/2+B(|grad v|^2).")
    print("PASS: exact formula kappa=(1-alpha*eta+sqrt((1+alpha*eta)^2-alpha^2))/2.")

    # Exact sufficient conditions for the two clean rational corollaries.
    # alpha=5/7, eta=0: kappa>45/53, hence L>5/9.
    assert 6*106**2 > 259**2
    assert sp.Rational(755, 1029) > sp.Rational(5, 7)
    # The rational on the left is a lower bound for Theta(5/9),
    # obtained from log x > 2*(z+z^3/3), z=(x-1)/(x+1).
    print("PASS: alpha<=5/7 in arbitrary dimension, using L>5/9 and Theta(5/9)>5/7.")
    # alpha=20/27, eta=1/4: kappa=(11+2*sqrt(39))/27>140/161,
    # hence L>4/7. A two-term atanh-series bound gives Theta(4/7)>20/27.
    assert 39*322**2 > 2009**2
    assert sp.Rational(992, 1331) > sp.Rational(20, 27)
    print("PASS: alpha<=20/27 for d<=4, using L>4/7 and Theta(4/7)>20/27.")


def kappa(a: mp.mpf, eta: mp.mpf) -> mp.mpf:
    return (1-a*eta+mp.sqrt((1+a*eta)**2-a*a))/2


def lower(a: mp.mpf, eta: mp.mpf) -> mp.mpf:
    k = kappa(a, eta)
    return (1-a/k)/(1-a)


def theta(x: mp.mpf) -> mp.mpf:
    if x <= 0:
        raise ValueError("Theta requires a positive argument")
    if x == 1:
        return mp.mpf(1)
    return x*mp.log(x)/(x-1)


def threshold(eta: mp.mpf) -> mp.mpf:
    # kappa(alpha)>alpha up to 4*(1+eta)/(5+4*eta).
    upper = 4*(1+eta)/(5+4*eta)
    lo, hi = mp.mpf("0.5"), upper-mp.mpf("1e-30")
    f = lambda a: theta(lower(a, eta))-a
    assert f(lo) > 0 and f(hi) < 0
    for _ in range(260):
        mid = (lo+hi)/2
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def main() -> None:
    check_algebra()
    mp.mp.dps = 90
    print("\nNumerical roots of Theta(L_d(alpha))=alpha:")
    for name, eta in [("all d (eta=0)", mp.mpf(0))] + [
        (f"d={d}", mp.mpf(1)/d) for d in range(1, 5)
    ]:
        root = threshold(eta)
        print(name)
        print("  alpha_* =", mp.nstr(root, 45))
        print("  1/alpha_* =", mp.nstr(1/root, 45))
        print("  L(alpha_*) =", mp.nstr(lower(root, eta), 35))
        print("  residual =", mp.nstr(theta(lower(root, eta))-root, 5))


if __name__ == "__main__":
    main()
