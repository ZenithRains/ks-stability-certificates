#!/usr/bin/env python3
"""Independent exact Laurent-polynomial integration of the two-segment trial.

Integrate symbolically in E=exp(-9/5) first, then bound the resulting rational
functions with unrounded Fraction interval arithmetic. No proposer code used.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json,hashlib


def plus(*polys):
    out={}
    for p in polys:
        for k,v in p.items():out[k]=out.get(k,Q(0))+v
    return {k:v for k,v in out.items() if v}


def scalar(p,c):return {k:c*v for k,v in p.items() if c*v}


def times(p,q):
    out={}
    for i,x in p.items():
        for j,y in q.items():out[i+j]=out.get(i+j,Q(0))+x*y
    return {k:v for k,v in out.items() if v}


def mono(k,c=Q(1)):return {k:c} if c else {}


def term_add(*polys):
    out={}
    for p in polys:
        for k,v in p.items():out[k]=plus(out.get(k,{}),v)
    return {k:v for k,v in out.items() if v}


def term_mul(p,q):
    out={}
    for (i,j),v in p.items():
        for (k,l),w in q.items():out[i+k,j+l]=plus(out.get((i+k,j+l),{}),times(v,w))
    return {k:v for k,v in out.items() if v}


L=Q(9,5);alpha=Q(183,200);a=Q(88322936933,170000000000);V=Q(10446322749,10**10);d=V-a
D={0:Q(25,36),1:Q(1,18),2:Q(1,4)}


def primitive(i,k,n):
    if n is None:
        assert k<0
        return {}
    x=n*L
    if k==0:return mono(0,x**(i+1)/Q(i+1))
    coefficient=sum(Q((-1)**j*factorial(i),factorial(i-j))*x**(i-j)/Q(k)**(j+1) for j in range(i+1))
    return mono(-k*n,coefficient)


def integrate(poly,left,right):
    out={}
    for (i,k),coef in poly.items():out=plus(out,times(coef,plus(primitive(i,k-1,right),scalar(primitive(i,k-1,left),-1))))
    return out


regions=[(0,1,Q(1),Q(-11,36),{1:Q(1,36),2:Q(1,8)},{0:Q(-11,36),1:Q(1,36),2:Q(1,8)}),
         (1,2,Q(9,10),Q(-1,4),{2:Q(1,8)},{0:Q(-11,36),-1:Q(1,36),1:Q(1,36),2:Q(1,8)}),
         (2,None,Q(0),Q(0),{},{0:Q(-11,36),-1:Q(1,36),1:Q(1,36),-2:Q(1,8),2:Q(1,8)})]
U2={};UV={};V2={}
for left,right,b,m,A,C in regions:
    u={(0,0):plus(scalar(D,a),mono(0,d*b)),(1,0):mono(0,d*m)}
    v=term_add(u,{(0,1):scalar(A,d),(0,-1):scalar(C,d)})
    U2=plus(U2,integrate(term_mul(u,u),left,right))
    UV=plus(UV,integrate(term_mul(u,v),left,right))
    V2=plus(V2,integrate(term_mul(v,v),left,right))
denom=times(D,D)
slope=plus(scalar(UV,-Q(1,2)),scalar(V2,Q(3,4)),scalar(denom,-V*V/4))
numerator=plus(U2,scalar(slope,alpha))
assert min(numerator)>=0 and min(slope)>=0


def iadd(x,y):return (x[0]+y[0],x[1]+y[1])
def imul(x,y):
    v=[a*b for a in x for b in y];return min(v),max(v)
def ipow(x,n):
    if n<0:assert x[0]>0;x=(1/x[1],1/x[0]);n=-n
    out=(Q(1),Q(1))
    for _ in range(n):out=imul(out,x)
    return out
def ieval(poly,x):
    out=(Q(0),Q(0))
    for n,c in poly.items():out=iadd(out,imul((c,c),ipow(x,n)))
    return out
def idiv(x,y):assert y[0]>0;return imul(x,(1/y[1],1/y[0]))

lower=sum(L**j/Q(factorial(j)) for j in range(81))
upper=lower+(L**81/Q(factorial(81)))/(1-L/Q(82))
E=(1/upper,1/lower)
qb=idiv(ieval(numerator,E),ieval(denom,E));sb=idiv(ieval(slope,E),ieval(denom,E))
assert qb[1]<Q(1044607,10**6)<V-Q(1,40000)
assert sb[1]<-Q(9,100)
assert qb[1]-qb[0]<Q(1,10**70) and sb[1]-sb[0]<Q(1,10**70)
base=Path(__file__).resolve().parents[3]/'theory'
def show(x):return {'lower':str(x[0]),'upper':str(x[1]),'decimal_lower':float(x[0]),'decimal_upper':float(x[1])}
out={'status':'independent symbolic-integration exact capacity upper trial passed',
     'Q':show(qb),'dQ_dalpha':show(sb),'E':show(E),
     'numerator_polynomial':{str(k):str(v) for k,v in sorted(numerator.items())},
     'slope_numerator_polynomial':{str(k):str(v) for k,v in sorted(slope.items())},
     'denominator_polynomial':{str(k):str(v) for k,v in sorted(denom.items())},
     'short_bound':'Q < 1044607/1000000 < V - 1/40000','slope_bound':'dQ/dalpha < -9/100',
     'scope':'static capacity for every floor <= a_star and alpha >= 183/200 up to 1',
     'review_source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'reviewed_note_sha256':hashlib.sha256((base/'two-segment-capacity-obstruction.md').read_bytes()).hexdigest()}
Path(__file__).with_name('capacity-independent.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'Q':float(qb[1]),'slope':float(sb[1]),'polynomial_degrees':[max(numerator),max(slope),max(denom)]},indent=2))
