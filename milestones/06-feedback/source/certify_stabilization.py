"""Independent exact certificate for chi/mu <= 753/1000.

Run: python certify_stabilization.py
Dependency: sympy. Coefficients are fixed integer literals. Acceptance uses
rational arithmetic, with no numerical solver, floating-point input or mesh
sampling. Printed decimal margins are diagnostic only.
"""
from __future__ import annotations
from fractions import Fraction as Q
from math import comb
from collections import deque
from pathlib import Path
import json
import sympy as sp

OUT=Path(__file__).resolve().parent

def toq(x):return Q(int(sp.numer(x)),int(sp.denom(x)))
def bernstein(poly,var):
 p=sp.Poly(poly,var);n=p.degree(); aa=[toq(p.nth(i)) for i in range(n+1)]
 return [sum((aa[j]*Q(comb(k,j),comb(n,j)) for j in range(k+1)),Q(0)) for k in range(n+1)]
def split(row):
 row=list(row);l=[row[0]];r=[row[-1]]
 while len(row)>1:
  row=[(x+y)/2 for x,y in zip(row,row[1:])];l.append(row[0]);r.append(row[-1])
 return l,r[::-1]
def certify(poly,var,name,target=Q(0),maxdepth=24):
 co=bernstein(poly-sp.Rational(target.numerator,target.denominator),var)
 todo=deque([(co,0,Q(0),Q(1))]);leaf=[]
 while todo:
  row,d,l,r=todo.popleft()
  if min(row)>=0:
   leaf.append({'left':str(l),'right':str(r),'depth':d,'coefficients':[str(v+target) for v in row]});continue
  if max(row)<0:raise AssertionError(f'NEGATIVE {name}: {l},{r}')
  if d>=maxdepth:raise AssertionError(f'UNCERTIFIED {name}: {l},{r}; min {float(min(row))}')
  a,b=split(row);m=(l+r)/2;todo.append((a,d+1,l,m));todo.append((b,d+1,m,r))
 print(f'PASS {name} >= {target}: degree={len(co)-1}, pieces={len(leaf)}, depth={max(l["depth"] for l in leaf)}',flush=True)
 return {'name':name,'lower_bound':str(target),'degree':len(co)-1,'leaves':leaf}

if __name__=='__main__':
 w=sp.Symbol('w');y=sp.Symbol('y');a0=sp.Rational(753,1000);be=1-a0
 fc=[234581467650, 94023216471, 15884819909, 36952523047, -9614960367, -1614700600, 14885432382, -20259548621, 20865508379, -16575747486, 11270046601, -6138519919, 2852132128, -926113825, 246661682]
 f=sp.expand(sum(sp.Rational(v,10**12)*sp.legendre(j,2*w-1) for j,v in enumerate(fc)))
 G=2*f-w*sp.diff(f,w);C=2*f-2*w*sp.diff(f,w)+w*w*sp.diff(f,w,2)
 S=sp.expand(2*be*a0-4*be*f-G**2)
 stats=[]
 for name,p,t in [('signal_HJ',S,Q(1,10**8)),('signal_convexity',C,Q(1,1000)),('signal_positive',f,Q(1,10)),('signal_upper',a0/2-f,Q(1,10**8)),('signal_cap_increasing',1-a0/2+f-w*sp.diff(f,w),Q(1,10))]:
  stats.append(certify(p,w,name,t))
 ac=[2738541789, 1446109791, 659750812, 206002172, 177878272, -1110405, 91491476, -35705018, 62596045, -34790412, 42980623, -24566254, 26347476, -13154923, 13116610, -4369960, 4216033]
 A=sp.expand(sum(sp.Rational(v,10**10)*sp.legendre(j,2*y-1) for j,v in enumerate(ac)))
 b=sp.Rational(611,1000);gam=sp.Rational(7531,10000)
 Z=(1-b*y)*(2*A+y*sp.diff(A,y));W=Z+b*y*A+1
 F=sp.expand(4*Z-gam*W**2);CC=2*A+4*y*sp.diff(A,y)+y*y*sp.diff(A,y,2)
 stats.append(certify(F,y,'entropy_dissipation',Q(1,10000)))
 stats.append(certify(CC,y,'entropy_convexity',Q(1,10000)))
 c=2*A.subs(y,0);assert c>0 and 4*c-gam*(1+c)**2>0
 print('PASS upper entropy branch; c=',c,flush=True)
 # Finite comparison ladder; inequalities are rational after f is fixed.
 ms=[sp.Rational(371,1000),sp.Rational(773,2000),sp.Rational(3887,10000),sp.Rational(389,1000)]
 kneeded=a0/(1-be*ms[0]);vv=2*kneeded-1
 assert vv>0 and 1-a0*a0-vv*vv>0
 print('PASS original floor >',ms[0],flush=True)
 ladder=[]
 for m,mn in zip(ms,ms[1:]):
  V=(1-be*mn)/a0
  err=sp.factor(V*(1-a0/2+f.subs(w,m/V))-1)
  assert err>sp.Rational(1,100000), (m,mn,err)
  print('PASS comparison',m,'->',mn, 'margin=',float(err),flush=True)
  ladder.append({'from':str(m),'to':str(mn),'signal_cap':str(V),'margin':str(err)})
 result={'alpha':str(a0),'gamma':str(gam),'floor':str(ms[-1]),'signal':{'denominator':10**12,'coefficients':fc},'entropy':{'denominator':10**10,'coefficients':ac},'upper_entropy_coefficient':str(c),'ladder':ladder,'witnesses':stats}
 (OUT/'new_certificate.json').write_text(json.dumps(result,indent=2))
 print('ALL EXACT CHECKS PASSED',flush=True)
