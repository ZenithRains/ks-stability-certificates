#!/usr/bin/env python3
"""Independent checks for oscillatory_stabilization.tex.

Run: python verify.py
Dependencies: sympy, mpmath (in addition to the Python standard library).
The PDE proofs are analytic. These checks audit algebra and fixed examples;
no time-discretized PDE simulation or sampling is used to establish a theorem.
"""
from __future__ import annotations
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
from typing import Dict

Poly = Dict[int, Q]

def add(*items: Poly) -> Poly:
    out: Poly = {}
    for p in items:
        for n, a in p.items():
            out[n] = out.get(n, Q(0)) + a
    return {n: a for n, a in out.items() if a}

def scale(p: Poly, a: Q) -> Poly:
    return {n: a*c for n, c in p.items() if a*c}

def mul(p: Poly, q: Poly) -> Poly:
    out: Poly = {}
    for n, a in p.items():
        for j, b in q.items():
            out[n+j] = out.get(n+j, Q(0)) + a*b
    return {n: a for n, a in out.items() if a}

def mean(p: Poly) -> Q:
    return p.get(0, Q(0))

def check_moments() -> dict:
    import sympy as s
    m, V, S, alpha, lam, D = s.symbols('m V S alpha lam D', positive=True)
    original = -D + lam*(V+m*(m*m+V)
                -(1-alpha/2)*(m*m+V)**2/m-alpha*(m*m+S)**2/(2*m))
    stated = -D + lam*(1-(1-alpha)*m)*V-lam*(1-alpha/2)*V**2/m-alpha*lam*m*S-alpha*lam*S**2/(2*m)
    assert s.expand(original-stated) == 0
    # All Fourier coefficients are exact rationals. Positivity follows from
    # u=7/5+(3/5)cos(y)+(1/5)cos(2y) >=3/5.
    u: Poly = {0: Q(7,5), 1: Q(3,10), -1: Q(3,10), 2: Q(1,10), -2: Q(1,10)}
    u2, u3 = mul(u,u), mul(mul(u,u),u)
    mu, M2, M3 = mean(u), mean(u2), mean(u3)
    var = M2-mu*mu
    cases = 0
    smallest_gap = None
    for k2 in [Q(1,100), Q(1), Q(25)]:
        v = {n: a/(1+k2*n*n) for n,a in u.items()}
        C = mean(mul(u2,v)); uv = mean(mul(u,v)); S0=uv-mu*mu
        grad = sum((k2*n*n*a*u.get(-n,Q(0)) for n,a in u.items()), Q(0))
        for a in [Q(1,5), Q(9,10), Q(99,100)]:
            for l in [Q(1,10), Q(1), Q(100)]:
                chem: Poly = {}
                for n, cn in u.items():
                    for j, cj in v.items():
                        N=n+j
                        chem[N]=chem.get(N,Q(0))+a*l*k2*N*j*cn*cj
                rhs=add({n:-k2*n*n*cn for n,cn in u.items()}, chem, scale(add(u,scale(u2,Q(-1))),l))
                half_var_derivative=mean(mul(u,rhs))-mu*mean(rhs)
                exact=-grad+l*(var+mu*M2-(1-a/2)*M3-a*C/2)
                bound=-grad+l*(1-(1-a)*mu)*var-l*(1-a/2)*var**2/mu-a*l*mu*S0-a*l*S0**2/(2*mu)
                gap=l*((1-a/2)*(M3-M2*M2/mu)+a*(C-uv*uv/mu)/2)
                assert half_var_derivative == exact
                assert bound-half_var_derivative == gap and gap >= 0
                assert S0 >= 0 and M3*mu>=M2*M2 and C*mu>=uv*uv
                smallest_gap=gap if smallest_gap is None else min(smallest_gap,gap)
                cases+=1
    return {'task':'moment identities', 'exact_fourier_cases':cases,
            'minimum_exact_gap':str(smallest_gap), 'symbolic_identity':'PASS'}

def check_smoothing() -> dict:
    import sympy as s
    import mpmath as mp
    x,k,e,C=s.symbols('x k epsilon C', positive=True)
    f=C*(2+s.tanh(e*x))
    F=-f*s.cos(k*x)/k
    r=s.diff(f,x)*s.cos(k*x)/k
    assert s.simplify(s.diff(F,x)+r-f*s.sin(k*x)) == 0
    z=s.symbols('z', positive=True)
    assert s.factor(1/z-z/(1+z)**2)==(2*z+1)/(z*(z+1)**2)
    assert s.simplify(s.diff(z/(1+z)**2,z)-(1-z)/(z+1)**3) == 0
    # The local semigroup formula is checked only as a scalar diagnostic.
    mp.mp.dps=45
    errors=[]
    for theta in [mp.mpf('0.1'),mp.mpf('1'),mp.mpf('8')]:
        for frequency_squared in [mp.mpf('0'),mp.mpf('0.7'),mp.mpf('5')]:
            def fun(t):
                if t==0:
                    return theta
                return mp.exp(-(1+frequency_squared)*t)*mp.sqrt(theta/t)*mp.besselj(1,2*mp.sqrt(theta*t))
            represented=1-mp.quad(fun,[0,1,mp.inf])
            exact=mp.exp(-theta/(1+frequency_squared))
            errors.append(abs(represented-exact))
    err=max(errors)
    assert err<mp.mpf('1e-35')
    # Bielecki constants: each contribution to the integral is <=1/4.
    count=0
    for d in [1,2,4,8]:
        cd=mp.gamma(mp.mpf(d+1)/2)/mp.gamma(mp.mpf(d)/2)
        Cd=mp.sqrt(mp.pi)*cd
        for alpha in [mp.mpf('0.79'),mp.mpf('0.9'),mp.mpf('0.99')]:
            lam=mp.mpf(3); M=2/(1-alpha)
            a1=2*alpha*lam*cd*Cd*M; b1=lam*(1+2*M)
            omega=max(4*b1,16*mp.pi*a1*a1)
            assert b1/omega+a1*mp.sqrt(mp.pi)/mp.sqrt(omega)<=mp.mpf('0.5000000000000000000000000000001')
            count+=1
    return {'task':'smoothing and corrector', 'corrector':'PASS',
            'spectral_factorization':'PASS', 'bielecki_cases':count,
            'bessel_diagnostic_max_error':mp.nstr(err,8),
            'note':'Quadrature is diagnostic; the manuscript proves the representation by an absolutely convergent operator series.'}

def main() -> None:
    import json
    from pathlib import Path
    with ProcessPoolExecutor(max_workers=2) as pool:
        results=[f.result() for f in [pool.submit(check_moments),pool.submit(check_smoothing)]]
    out={'status':'PASS','independent_local_worker_processes':2,'language_model_subagents':0,'results':results}
    target=Path(__file__).with_name('verification.json')
    target.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':
    main()
