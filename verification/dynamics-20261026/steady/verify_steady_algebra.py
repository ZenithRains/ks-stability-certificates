"""Standard-library exact checks for the steady-state research increment.

The analytic proof is in steady-rigidity-and-curvature.md. These checks
target the coefficient cancellations used there, plus exact curvature
thresholds at rational parameter samples with rational spectral minima.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def poly_add(*terms):
    out = {}
    for term in terms:
        for degree, coefficient in term.items():
            out[degree] = out.get(degree, F(0)) + coefficient
    return {degree: coefficient for degree, coefficient in out.items() if coefficient}


def poly_mul(left, right):
    out = {}
    for dl, cl in left.items():
        for dr, cr in right.items():
            degree = tuple(a+b for a,b in zip(dl,dr))
            out[degree] = out.get(degree, F(0)) + cl*cr
    return {degree: coefficient for degree, coefficient in out.items() if coefficient}


def scale(poly, coefficient):
    return {degree: coefficient*c for degree,c in poly.items() if coefficient*c}


# Multivariate exact polynomial variables: alpha, q, z, V.
one = {(0,0,0,0): F(1)}
alpha = {(1,0,0,0): F(1)}
q = {(0,1,0,0): F(1)}
z = {(0,0,1,0): F(1)}
V = {(0,0,0,1): F(1)}
beta = poly_add(one, scale(alpha,-1))
u = poly_add(one,q)
v = poly_add(one,z)

# Expanded reaction: u[1-beta u-alpha v] = -beta q-alpha z-beta q^2-alpha qz.
reaction = poly_mul(u, poly_add(one,scale(poly_mul(beta,u),-1),scale(poly_mul(alpha,v),-1)))
expected = poly_add(scale(poly_mul(beta,q),-1),scale(poly_mul(alpha,z),-1),
                    scale(poly_mul(beta,poly_mul(q,q)),-1),scale(poly_mul(alpha,poly_mul(q,z)),-1))
assert reaction == expected

# The q-equation has -q^2-alpha div(q grad z); expanding its nonlinear
# divergence adds alpha q^2-alpha qz and gives the preceding coefficients.
nonlinear = poly_add(scale(poly_mul(q,q),-1),poly_mul(alpha,poly_mul(q,q)),
                     scale(poly_mul(alpha,poly_mul(q,z)),-1))
assert nonlinear == poly_add(scale(poly_mul(beta,poly_mul(q,q)),-1),
                            scale(poly_mul(alpha,poly_mul(q,z)),-1))

# beta*(V-(1-alpha V)/beta) = V-1, used in the p-flow limiting exponent.
assert poly_add(poly_mul(beta,V),scale(one,-1),poly_mul(alpha,V)) == poly_add(V,scale(one,-1))

# The exact cubic coefficients after integration by parts sum to one.
assert poly_add(poly_add(one,scale(alpha,F(-1,2))),scale(alpha,F(1,2))) == one

# Rational samples: (alpha, lambda, sqrt(alpha/lambda), spectral minimum).
samples = [
    (F(81,100), F(100), F(9,100), F(9,25)),
    (F(99,100), F(9900), F(1,100), F(1,100)+F(1,50)-F(1,9900)),
    (F(9,10), F(90), F(1,10), F(1,10)+F(1,5)-F(1,90)),
]
rows=[]
for a,lam,root,g in samples:
    assert root**2==a/lam and a*lam>1
    b=1-a
    assert g==b+2*root-1/lam and g>=b
    # Unique continuous minimizer s*=sqrt(alpha*lambda)-1.
    sstar=lam*root-1
    assert sstar>0
    assert sstar/lam+b+a/(1+sstar)==g
    sharp=lam*b*g/a
    coarse=lam*b*b/a
    assert sharp>=coarse>0
    rows.append({'alpha':str(a),'lambda':str(lam),'spectral_gap':str(g),
                 'relative_laplacian_lower_bound':str(sharp),
                 'coarse_lower_bound':str(coarse)})

receipt={'status':'PASS','polynomial_checks':4,'parameter_checks':rows,
         'scope':'analytic stationary statements require independent proof review'}
Path(__file__).with_name('steady-algebra-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
