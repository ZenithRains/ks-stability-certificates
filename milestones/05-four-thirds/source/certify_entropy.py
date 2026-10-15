#!/usr/bin/env python3
"""Exact rational certificate for the entropy yielding chi/mu <= 3/4.

The search that suggested the coefficients is NOT part of this verification.
All coefficients below are fixed rationals. Polynomial positivity is certified
by Bernstein coefficients and exact dyadic subdivision using Fraction.
Dependencies: sympy (symbolic identities); the certificate uses rational arithmetic.
"""
from fractions import Fraction as Q
from math import comb
from collections import deque
import json
from pathlib import Path
import sympy as sp

# Shifted Legendre expansion A(y)=sum_j d_j P_j(2y-1).
# These eleven exact rational numbers define the final entropy.
COEFFICIENT_NUMERATORS = [27576657,13836311,7402028,1310198,2552803,-533312,1367457,-520675,700922,-211218,236565]
DENOMINATOR=100000000
B=Q(49,80)  # x=1-u; floor u=31/80.
GAMMA=Q(751,1000)
MARGIN_F=Q(1,2000)
MARGIN_CURVATURE=Q(1,1000)

def as_fraction(x):
 return Q(int(sp.numer(x)),int(sp.denom(x)))

def bernstein(poly, var):
 p=sp.Poly(poly,var);n=p.degree()
 power=[as_fraction(p.nth(j)) for j in range(n+1)]
 return [sum((power[j]*Q(comb(k,j),comb(n,j)) for j in range(k+1)),Q(0)) for k in range(n+1)]

def split_half(coeffs):
 row=list(coeffs);left=[row[0]];right=[row[-1]]
 while len(row)>1:
  row=[(row[i]+row[i+1])/2 for i in range(len(row)-1)]
  left.append(row[0]);right.append(row[-1])
 return left,list(reversed(right))

def prove_nonnegative(poly,var,name):
 root=bernstein(poly,var)
 work=deque([(root,0,Q(0),Q(1))]);leaves=[]
 while work:
  c,depth,l,r=work.popleft()
  if min(c)>=0:
   leaves.append((depth,l,r,min(c)));continue
  if max(c)<0:
   raise AssertionError(f'{name} is negative on [{l},{r}]')
  if depth>=24:
   raise AssertionError(f'{name} was not certified by depth {depth}')
  L,R=split_half(c);m=(l+r)/2
  work.append((L,depth+1,l,m));work.append((R,depth+1,m,r))
 print(f'PASS {name}: exact Bernstein certificate; degree={len(root)-1}, '
       f'leaves={len(leaves)}, maximum_depth={max(z[0] for z in leaves)}')
 return {'name':name,'degree':len(root)-1,'leaves':len(leaves),'maximum_depth':max(z[0] for z in leaves)}

def main():
 y=sp.symbols('y')
 b=sp.Rational(B.numerator,B.denominator)
 gam=sp.Rational(GAMMA.numerator,GAMMA.denominator)
 A=sp.expand(sum(sp.Rational(n,DENOMINATOR)*sp.legendre(j,2*y-1) for j,n in enumerate(COEFFICIENT_NUMERATORS)))
 Z=(1-b*y)*(2*A+y*sp.diff(A,y))
 W=Z+b*y*A+1
 F=sp.expand(4*Z-gam*W**2)
 C=sp.expand(2*A+4*y*sp.diff(A,y)+y*y*sp.diff(A,y,2))
 stats=[prove_nonnegative(F-sp.Rational(1,2000),y,'F >= 1/2000'),
        prove_nonnegative(C-sp.Rational(1,1000),y,'h_double_prime >= 1/1000')]
 # Export and verify the complete uniform-partition witnesses used in the note.
 witness={}
 for name,poly,depth,target in [('F',F,4,MARGIN_F),('C',C,2,MARGIN_CURVATURE)]:
  rows=[bernstein(poly,y)]
  for _ in range(depth):
   rows=[part for row in rows for part in split_half(row)]
  assert min(min(row) for row in rows)>=target
  witness[name]={'subdivision_depth':depth,'minimum_bound':str(target),
                 'all_bernstein_coefficients':[[str(v) for v in row] for row in rows]}
  print(f'PASS complete uniform witness for {name}: {2**depth} pieces.')
 with open(Path(__file__).resolve().parent / 'bernstein_witness.json','w') as f:
  json.dump(witness,f,indent=2)
 c=2*A.subs(y,0)
 right_margin=sp.factor(4*c-gam*(1+c)**2)
 assert c>0 and right_margin>0
 print('PASS positive-density branch u>=1: 4c - gamma(c+1)^2 =',right_margin)
 print('c=h_double_prime(1)=',c)
 print('At alpha=3/4: kappa=(4+sqrt(7))/8 and L=4-24/(4+sqrt(7)).')
 # L(3/4)>31/80 iff sqrt(7)> 876/289? derive exactly below.
 # 4-24/(4+sqrt7)>31/80 <=> 289(4+sqrt7)>1920
 # <=> sqrt7>764/289.
 assert 7*289**2>764**2
 print('PASS L(3/4)>31/80 by exact integer comparison: 7*289^2 - 764^2 =',7*289**2-764**2)
 # For u<=1: x=by, h=x^2 A(y), R=(1-x)*x*dh/dx.
 # Identity 4R-gamma(H+q)^2=x^2 F(y), H=u h'(u)-h(u), q=u-1.
 x=sp.symbols('x')
 h=x*x*A.subs(y,x/b)
 u=1-x;q=-x;hp=-sp.diff(h,x)
 R=u*q*hp;H=u*hp-h
 assert sp.expand((4*R-gam*(H+q)**2)-x*x*F.subs(y,x/b))==0
 assert sp.expand(sp.diff(h,x,2)-C.subs(y,x/b))==0
 assert h.subs(x,0)==0 and sp.diff(h,x).subs(x,0)==0
 print('PASS exact entropy algebra, equilibrium normalization, and C^2 matching.')
 print('THEOREM CERTIFICATE: gamma=751/1000 > 3/4, floor=31/80.')
 print('The analytic weighted PDE argument is separate from this finite polynomial check.')
 output={'gamma':str(GAMMA),'floor':'31/80','coefficients':[str(Q(n,DENOMINATOR)) for n in COEFFICIENT_NUMERATORS],
         'c':str(c),'stats':stats,'proof_arithmetic':'exact rational; no numerical grid used for acceptance'}
 with open(Path(__file__).resolve().parent / 'entropy_certificate.json','w') as f:json.dump(output,f,indent=2)

if __name__=='__main__':main()
