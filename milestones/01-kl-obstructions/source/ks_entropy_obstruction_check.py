#!/usr/bin/env python3
"""Verify an instantaneous Lyapunov obstruction for logistic Keller--Segel.

Dependency: mpmath (python -m pip install mpmath)
Run: python ks_entropy_obstruction_check.py

Normalized equation, in reaction time tau = lambda*t:
    u_tau = delta*u_xx - alpha*(u*v_x)_x + u*(1-u),
    v - v_xx = u.
Here alpha=chi/mu=9/10, delta=1/lambda=1/10000, and
    u(x,0) = a*(1+b*cos(k*x)), a=17/20, b=99/100, k=4.
The brackets below denote the spatial average over a period.

This script evaluates CLOSED ELEMENTARY FORMULAS with outward-rounded
interval arithmetic. It does not discretize or integrate the PDE.
All six relative-entropy derivatives are strictly positive at tau=0.
The two occupied Fourier modes also make a strictly positive contribution
to the derivative of EVERY positive translation-invariant quadratic energy.

This is an obstruction to instantaneous global monotonicity. It does not
establish instability, exclude eventual monotonicity, or exclude nonlinear
state-dependent / finite-time Lyapunov constructions.
"""
from __future__ import annotations

try:
    from mpmath import iv
except ImportError as exc:
    raise SystemExit("Install the dependency with: python -m pip install mpmath") from exc


def verify() -> None:
    iv.dps = 45
    a, b, k = iv.mpf(17)/20, iv.mpf(99)/100, iv.mpf(4)
    alpha, delta = iv.mpf(9)/10, iv.mpf(1)/10000
    D, D2 = 1+k*k, 1+4*k*k
    c = b/D
    sb, sc = iv.sqrt(1-b*b), iv.sqrt(1-c*c)
    tb, tc = b/(1+sb), c/(1+sc)
    Lu, Lv = iv.ln(a*(1+sb)/2), iv.ln(a*(1+sc)/2)

    # u_tau=A0+A1*cos(k*x)+A2*cos(2*k*x); v_tau=B u_tau.
    A0 = a-a*a*(1+b*b/2)
    A1 = a*b*(1-2*a)+alpha*a*a*b*k*k/D-delta*a*b*k*k
    A2 = a*a*b*b*(alpha*k*k/D-iv.mpf(1)/2)
    B1, B2 = A1/D, A2/D2

    # <cos(j*y)/(1+b*cos(y))>=(-tb)^j/sb, j>=0.
    # <log(1+b*cos(y))*cos(y)>=tb;
    # <log(1+b*cos(y))*cos(2*y)>=-tb^2/2.
    Rb = (A0-A1*tb+A2*tb*tb)/sb
    Rc = (A0-B1*tc+B2*tc*tc)/sc
    Fu = A0*Lu+A1*tb-A2*tb*tb/2
    Ru = A0-Rb/a
    Fv = A0*Lv+B1*tc-B2*tc*tc/2
    Rv = A0-Rc/a
    UV = Fu-(A0*Lv+A1*tc-A2*tc*tc/2)+(1-D)*(A0-Rc)
    VU = Fv-(A0*Lu+B1*tb-B2*tb*tb/2)+(1-1/D)*(A0-Rb)

    results = {
        "d/dtau <D(u||1)>": Fu,
        "d/dtau <D(1||u)>": Ru,
        "d/dtau <D(v||1)>": Fv,
        "d/dtau <D(1||v)>": Rv,
        "d/dtau <D(u||v)>": UV,
        "d/dtau <D(v||u)>": VU,
        "quadratic zero-mode contribution (before multiplier)": (a-1)*A0,
        "quadratic k-mode contribution (before multiplier)": a*b*A1/2,
    }
    print("D(f||g) := f*log(f/g)-f+g; averages are per period.\n")
    print("u_min =", a*(1-b), "\nu_max =", a*(1+b))
    print("A0 =", A0, "\nA1 =", A1, "\nA2 =", A2, "\n")
    for name, enclosure in results.items():
        if not (enclosure > 0):
            raise ArithmeticError(f"Strict positivity was not certified for {name}: {enclosure}")
        print(f"{name}:\n  {enclosure}\n")
    print("PASS: every displayed interval is strictly above zero.")


if __name__ == "__main__":
    verify()
