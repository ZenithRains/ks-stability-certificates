"""Independent round-9 algebra audit; no original research scripts imported."""
import json
import sympy as S

z = S.symbols('z')
alpha = S.Rational(19, 20)
ksq = S.Rational(17, 7)


def plus(*ds):
    out = {}
    for d in ds:
        for n, c in d.items():
            out[n] = out.get(n, 0) + c
    return {n: S.factor(c) for n, c in out.items() if c != 0}


def bilinear(a, b):
    out = {}
    for j, x in a.items():
        for k, y in b.items():
            n = j + k
            term = x*y*(-1 + alpha*ksq*n*k/(1+ksq*k*k))
            out[n] = out.get(n, 0) + term
    return out


def linear(a, inv_lambda):
    return {n: (1-inv_lambda*ksq*n*n)*c for n, c in a.items()}


def bessel(a):
    return {n: c/(1+ksq*n*n) for n, c in a.items()}


def laurent(a):
    return sum(c*z**n for n, c in a.items())


def mean_rational(expr, interior_pole):
    integrand = S.cancel(expr/z)
    return S.factor(S.residue(integrand, z, 0)
                    + S.residue(integrand, z, interior_pole))


def jensen_jet(m, lam):
    u = {0: m, -1: m*S.Rational(12, 25), 1: m*S.Rational(12, 25)}
    u1 = plus(linear(u, 1/lam), bilinear(u, u))
    u2 = plus(linear(u1, 1/lam), bilinear(u1, u), bilinear(u, u1))
    u3 = plus(linear(u2, 1/lam), bilinear(u2, u), bilinear(u, u2),
              bilinear(u1, u1), bilinear(u1, u1))
    a, a1, a2 = map(laurent, (u, u1, u2))
    a3 = laurent(u3)
    b, b1, b2 = map(lambda q: laurent(bessel(q)), (u, u1, u2))
    b3 = laurent(bessel(u3))
    J1 = mean_rational(b1/b, -S.Rational(1, 7)) - mean_rational(a1/a, -S.Rational(3, 4))
    J2 = mean_rational(b2/b-b1*b1/(b*b), -S.Rational(1, 7)) - mean_rational(a2/a-a1*a1/(a*a), -S.Rational(3, 4))
    J3 = mean_rational(b3/b-3*b1*b2/(b*b)+2*b1**3/b**3, -S.Rational(1, 7)) - mean_rational(a3/a-3*a1*a2/(a*a)+2*a1**3/a**3, -S.Rational(3, 4))
    return J1, J2, J3


def moments_audit():
    a, b = S.symbols('a b', positive=True)
    p0=(2-a)/4
    p1=2*a/(2+a)
    p2=(2-a)**2/(4*(2+a))
    b0=2/(2-a)
    A=p1/2+p2*b
    B=p1/4+p2*b*b
    T=p1/8+p2*b**3
    scale=A/B
    m=A*A/B
    H=m-(1-a/2)*scale**3*T-a*m*m/2
    assert S.factor(p0+p1+p2-1) == 0
    assert S.factor(H.subs(b,b0)) == 0
    assert S.factor(S.diff(H,b).subs(b,b0)+a*(2-a)**2/(16*(2+a))) == 0
    return {'H_at_root': '0', 'H_derivative': str(S.factor(S.diff(H,b).subs(b,b0)))}


def bounded_floor_audit():
    a = S.Rational(457,500)
    m = S.Rational(19,20)
    levels = [S.Rational(53,100), S.Rational(21,20), S.Rational(53,50), S.Integer(6)]
    weights = [S.Rational(6436075,31484226), S.Rational(22501,107514),
               S.Rational(641075,1093602), S.Rational(98759,1117393002)]
    assert all(p > 0 for p in weights) and sum(weights) == 1
    assert sum(p*x for p,x in zip(weights,levels)) == m
    assert sum(p*x*x for p,x in zip(weights,levels)) == m
    assert sum(p*x**3 for p,x in zip(weights,levels)) == m*(1-a*m/2)/(1-a/2)
    b = S.symbols('b')
    xs = levels[:-1]+[b]
    A = sum(p*x for p,x in zip(weights,xs))
    B = sum(p*x*x for p,x in zip(weights,xs))
    T = sum(p*x**3 for p,x in zip(weights,xs))
    scale=A/B
    mm=A*A/B
    H=mm-(1-a/2)*scale**3*T-a*mm*mm/2
    hp=S.factor(S.diff(H,b).subs(b,6))
    assert hp == -S.Rational(43355201,11880840000)

    # Range-reduced logarithms: all atanh arguments have magnitude <= 1/3.
    def small_log(x):
        r=(x-1)/(x+1)
        assert 0 <= r <= S.Rational(1,3)
        n=12
        partial=2*sum(r**(2*j+1)/S.Integer(2*j+1) for j in range(n))
        tail=2*r**(2*n+1)/((2*n+1)*(1-r*r))
        return partial, partial+tail
    l2,u2=small_log(S.Integer(2))
    l106,u106=small_log(S.Rational(53,50))
    l105,u105=small_log(S.Rational(21,20))
    l15,u15=small_log(S.Rational(3,2))
    bounds=[(l106-u2,u106-l2),(l105,u105),(l106,u106),(l15+2*l2,u15+2*u2)]
    low=-1+m
    high=-1+m
    for p,x,(lo,hi) in zip(weights,levels,bounds):
        coeff=a*p*(x-m)
        low+=coeff*(lo if coeff>=0 else hi)
        high+=coeff*(hi if coeff>=0 else lo)
    assert low > S.Rational(49,10000)
    assert high-low < S.Rational(1,10**12)
    return {'H_derivative':str(hp),'R_lower':str(low),'R_upper':str(high),
            'certified_R_lower':'49/10000','interval_width_below':'1/1000000000000'}


if __name__ == '__main__':
    out = {'moment_construction': moments_audit(),
           'bounded_floor_construction': bounded_floor_audit(), 'jensen': []}
    for m, lam, expected in [
        (S.Integer(1), S.Integer(400),
         (S.Rational(1088527,352800000),
          -S.Rational(1760129668692593599,20910597120000000000),
          S.Rational(777706795537086860383569840169,12806921040592896000000000000000))),
        (S.Rational(1,100), S.Integer(1000000),
         (S.Rational(6290527,35280000000),
          S.Rational(36332033826840184481,209105971200000000000000),
          S.Rational(1955152583097859437916602793620409,12806921040592896000000000000000000000)))
    ]:
        J1, J2, J3 = jensen_jet(m, lam)
        assert (J1,J2,J3) == expected
        out['jensen'].append({'mean': str(m), 'lambda': str(lam),
                              'J_tau': str(J1), 'J_tautau': str(J2),
                              'J_tautautau': str(J3)})
    J1, _, _ = jensen_jet(S.Integer(1), S.oo)
    assert J1 == S.Rational(929611,50400000)
    out['inviscid_J_tau_at_mean_one'] = str(J1)
    print(json.dumps(out, indent=2))
