"""Rebuild the two accepted witnesses using exact rational arithmetic.

Run: python verify_all.py
Requires SymPy. No optimization, floating-point inputs, or mesh acceptance.
"""
from pathlib import Path
import json
import sympy as sp
from bernstein import certificate

ROOT=Path(__file__).resolve().parent

def verify(stem,expected):
 d=json.loads((ROOT/(stem+'_coefficients.json')).read_text())
 alpha,a,V,M,delta=tuple(sp.Rational(d[k]) for k in ('alpha','a','V','M','delta'))
 assert (alpha,a,V,M,delta)==expected
 assert d['denominator']==10**13
 assert d['h_convexity']==d['G_derivative']=='1/50000'
 den=d['denominator'];q,z,x,y=sp.symbols('q z x y')
 def poly(cs,arg):
  return sp.expand(sum(sp.Rational(c,den)*sp.legendre(j,arg) for j,c in enumerate(cs)))
 hm=sp.expand(q*q*poly(d['lo'],-2*q/(1-a)-1))
 hp=sp.expand(q*q*poly(d['hi'],2*q/(M-1)-1))
 G=sp.expand(z*poly(d['G'],2*(1+z-a)/(V-a)-1))
 for h in (hm,hp):
  assert h.subs(q,0)==sp.diff(h,q).subs(q,0)==0
  assert sp.diff(h,q,2).subs(q,0)==1
 assert G.subs(z,0)==0
 checks=[]
 sides=[('low',hm,1-a,-1),('high',hp,M-1,1)]
 for name,h,Q,sgn in sides:
  checks.append(certificate(sp.diff(h,q,2).subs(q,sgn*Q*x)-sp.Rational(1,50000),x,y,'convex_'+name,maxdepth=55))
 checks.append(certificate(sp.diff(G,z).subs(z,a-1+(V-a)*x)-sp.Rational(1,50000),x,y,'G_increasing',maxdepth=55))
 for name,h,Q,sgn in sides:
  H=(1+q)*sp.diff(h,q)-h;R=(1+q)*q*sp.diff(h,q)
  P=sp.Poly(sp.expand(R-(alpha*H+G)*(q-z)-delta*(q*q+z*z)),q,z)
  assert all(i+j>=2 for (i,j),v in P.terms())
  for zn,Z,sz in [('low',1-a,-1),('high',V-1,1)]:
   for tri in (0,1):
    E=sum(c*(sgn*Q)**i*(sz*Z)**j*x**(i+j-2)*y**(j if tri==0 else i) for (i,j),c in P.terms())
    checks.append(certificate(E,x,y,f'P_{name}_{zn}_triangle{tri}',maxdepth=55))
 eta=sp.Integer(0) if d['dimension_bound']=='all' else sp.Rational(1,4)
 beta=1-alpha+alpha*eta
 S=(1+alpha*eta)**2-alpha**2
 kap=(1-alpha*eta+sp.sqrt(S))/2
 r=(1+sp.sqrt(S)/beta)/2
 assert sp.simplify(beta*r*(r-1)-alpha/2)==0
 # Verify the full square identity, not only its scalar coefficients.
 A,C,T,GG,LV,LG,H0=sp.symbols('A C T GG LV LG H0')
 original=(1-alpha)*A+alpha*(LV+C+LG)/2+3*alpha*GG/2+alpha*(eta*(A-2*T+C)+H0)
 square=kap*LV+beta*(A-2*r*T+r*r*C)+(2*kap+alpha/2)*GG+alpha*LG/2+alpha*H0
 assert sp.simplify((original-square).subs(T,(LV+C)/2+GG))==0
 kreq=max(1/V,alpha/(1-(1-alpha)*a))
 rootreq=2*kreq-1+alpha*eta
 assert rootreq>0 and S>rootreq**2
 assert M>(1-alpha*a)/(1-alpha)
 print('PASS exact square identity and eventual comparison bounds:',stem,flush=True)
 print('  square-root margin:',str(S-rootreq**2),flush=True)
 print('  upper-density margin:',str(M-(1-alpha*a)/(1-alpha)),flush=True)
 output=dict(parameters=d,checks=checks)
 (ROOT/(stem+'_certificate.json')).write_text(json.dumps(output,indent=2))
 print('ACCEPTED',stem,'pieces',sum(len(z['leaves']) for z in checks),'max_depth',max(l['depth'] for z in checks for l in z['leaves']),flush=True)

if __name__=='__main__':
 verify('all_dimensions',(sp.Rational(781,1000),sp.Rational(1757,10000),sp.Rational(1539,1250),sp.Rational(79,20),sp.Rational(1,1000)))
 verify('dimensions_at_most_four',(sp.Rational(161,200),sp.Rational(243,1000),sp.Rational(148,125),sp.Rational(207,50),sp.Rational(1,1000)))
 print('ALL ACCEPTED IN EXACT ARITHMETIC',flush=True)
