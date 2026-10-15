#!/usr/bin/env python3
"""Exact rational certificate for initial growth of sup_x v/u in logistic KS.

Normalized PDE:
  u_t = u_xx - alpha*lam*(u*v_x)_x + lam*u*(1-u),
  (1-d_xx)v = u.

Let theta = sqrt(2/5)*x, a=9/10, and
  f_raw(theta)=(1-cos(theta))*(1+cos(theta)/4)**16.
Set v_raw=((1-a)-d_xx)^(-1) f_raw, normalize v(0)=1,
and set f=f_raw/v_raw(0), u=a*v+f. These are finite trigonometric
polynomials with rational Laurent coefficients. Positivity of the
periodic resolvent gives v>0, and f>=0 vanishes only at theta=0 mod 2*pi.
Thus max(v/u)=1/a is attained there. All calculations below use Fraction.
"""
from fractions import Fraction as F
from typing import Dict

Poly = Dict[int, F]


def multiply(a: Poly, b: Poly) -> Poly:
    out: Poly = {}
    for j, x in a.items():
        for k, y in b.items():
            out[j+k] = out.get(j+k, F(0)) + x*y
    return {j: x for j, x in out.items() if x}


def power(a: Poly, exponent: int) -> Poly:
    if exponent < 0:
        raise ValueError('Exponent must be nonnegative.')
    out: Poly = {0: F(1)}
    for _ in range(exponent):
        out = multiply(out, a)
    return out


def B_at_zero(a: Poly, k_squared: F) -> F:
    return sum((value/(1+k_squared*j*j) for j, value in a.items()), F(0))


def main() -> None:
    a, s = F(9,10), F(2,5)
    alpha, lam = F(99,100), F(10000)
    f_raw = multiply({0:F(1),1:F(-1,2),-1:F(-1,2)},
                     power({0:F(1),1:F(1,8),-1:F(1,8)},16))
    v_raw = {j:x/(1-a+s*j*j) for j,x in f_raw.items()}
    c = sum(v_raw.values(),F(0))
    assert c > 0
    v = {j:x/c for j,x in v_raw.items()}
    f = {j:x/c for j,x in f_raw.items()}
    u = {j:(1+s*j*j)*x for j,x in v.items()}
    assert sum(v.values(),F(0)) == 1
    assert sum(f.values(),F(0)) == 0
    assert sum(u.values(),F(0)) == a
    assert all(u.get(j,F(0)) == a*v.get(j,F(0))+f.get(j,F(0))
               for j in set(u)|set(v)|set(f))

    Q0 = B_at_zero(multiply(u,u),s)
    uv = multiply(u,v)
    du_dv: Poly = {}
    for j, uj in u.items():
        for k, vk in v.items():
            du_dv[j+k] = du_dv.get(j+k,F(0))-s*j*k*uj*vk
    P1 = {j:uv.get(j,F(0))+du_dv.get(j,F(0)) for j in set(uv)|set(du_dv)}
    Q1 = B_at_zero(P1,s)
    f_xx_at_zero = -s*sum((j*j*x for j,x in f.items()),F(0))
    diffusion = -f_xx_at_zero/a
    reaction_chemotaxis = (1-alpha)*(a-Q0)+alpha*(1-Q1)
    rate = diffusion+lam*reaction_chemotaxis

    # Strict rational inequalities, not floating point sign tests.
    assert F(1017203,1000000) < Q0 < F(1017204,1000000)
    assert F(997839,1000000) < Q1 < F(997840,1000000)
    assert F(966,1000000) < reaction_chemotaxis < F(968,1000000)
    assert F(86,10) < rate < F(861,100)

    print('EXACT RATIONAL CERTIFICATE: initial maximum v/u increases')
    print(f'alpha={alpha}, lambda={lam}, a={a}, k^2={s}')
    print('v(0)=1, u(0)=9/10, f(0)=0: EXACT')
    print('u=a*v+f, (1-d_xx)v=u: EXACT')
    print('max_x v/u=10/9, by positivity and f>=0.')
    print(f'Q0(0)=B(u^2)(0): {float(Q0):.15g}')
    print(f'Q1(0)=B(u*v+u_x*v_x)(0): {float(Q1):.15g}')
    print(f'Diffusion contribution to d_t log(v/u)(0): {float(diffusion):.15g}')
    print(f'Reaction/chemotaxis contribution divided by lambda: {float(reaction_chemotaxis):.15g}')
    print(f'd_t log(v/u)(0): {float(rate):.15g}')
    print('Verified with exact fractions: 8.6 < d_t log(v/u)(0) < 8.61.')
    print('This is a counterexample to instantaneous ratio monotonicity,')
    print('not a counterexample to eventual convergence of the PDE solution.')


if __name__ == '__main__':
    main()
