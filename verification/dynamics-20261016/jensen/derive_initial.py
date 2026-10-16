from fractions import Fraction as F
from math import comb
import json
import sys
import sympy as sp
x=sp.symbols('x')
alpha=sp.Rational(19,20); lam=sp.Rational(sys.argv[2]) if len(sys.argv)>2 else sp.Integer(400); s=sp.Rational(17,7)
m=sp.Rational(sys.argv[1]) if len(sys.argv)>1 else sp.Integer(1)
u=m*(1+sp.Rational(24,25)*x)

def B(p):
 p=sp.Poly(p,x);r=sp.Integer(0)
 for n in range(p.degree(),-1,-1):
  cn=sp.chebyshevt(n,x)
  c=p.nth(n)/sp.Poly(cn,x).nth(n)
  if c:
   r+=c*cn/(1+n*n*s);p=sp.Poly(p.as_expr()-c*cn,x)
 return sp.expand(r)
def dx2(p):return sp.expand((1-x*x)*sp.diff(p,x,2)-x*sp.diff(p,x))
def div(p,q):return sp.expand((1-x*x)*(sp.diff(p,x)*sp.diff(q,x)+p*sp.diff(q,x,2))-x*p*sp.diff(q,x))
def vector(p):return sp.expand(s/lam*dx2(p)-alpha*s*div(p,B(p))+p-p*p)
def linear(p,w):return sp.expand(s/lam*dx2(w)-alpha*s*(div(w,B(p))+div(p,B(w)))+w-2*p*w)
v=B(u);u1=vector(u);u2=linear(u,u1);u3=sp.expand(linear(u,u2)-2*alpha*s*div(u1,B(u1))-2*u1*u1)
v1=B(u1);v2=B(u2);v3=B(u3)

def avg(n):return sp.Rational(comb(n,n//2),2**n) if n%2==0 else sp.Integer(0)
def int_ratio(p,a,root,power):
 p=sp.Poly(p,x); deg=p.degree();base=[[avg(n) for n in range(deg+1)]]
 for j in range(1,power+1):
  # inverse moments for a positive mean m
  I0={1:1/root,2:m/root**3,3:(2*m*m+a*a)/(2*root**5)}[j]
  line=[I0]
  for n in range(1,deg+1):line.append(sp.cancel((base[j-1][n-1]-m*line[n-1])/a))
  base.append(line)
 return sp.cancel(sum(p.nth(n)*base[power][n] for n in range(deg+1)))

def int_u(p,j=1):return int_ratio(p,m*sp.Rational(24,25),m*sp.Rational(7,25),j)
def int_v(p,j=1):return int_ratio(p,m*sp.Rational(7,25),m*sp.Rational(24,25),j)
J1=int_v(v1)-int_u(u1)
J2=int_v(v2)-int_v(v1*v1,2)-int_u(u2)+int_u(u1*u1,2)
J3=int_v(v3)-3*int_v(v1*v2,2)+2*int_v(v1**3,3)-int_u(u3)+3*int_u(u1*u2,2)-2*int_u(u1**3,3)
results={"mean":str(m),"alpha":str(alpha),"lambda":str(lam),"k_squared":str(s),"u0":str(u),"v0":str(v),"time":"tau=lambda*t","u_tau":str(u1),"u_tautau":str(u2),"J_tau":str(J1),"J_tautau":str(J2),"J_tautautau":str(J3),"decimal_J_derivatives":[float(q) for q in [J1,J2,J3]]}
print(json.dumps(results,indent=2));open(__file__.replace('derive_initial.py','initial_derivatives'+('_small_mean' if m!=1 else '')+'.json'),'w').write(json.dumps(results,indent=2)+'\n')
