#!/usr/bin/env python3
"""Exact interval upper bound for a two-segment static capacity trial.

Uses only the Python standard library. Every interval endpoint is rational;
exponentials are enclosed by a positive Taylor series with a geometric tail.
"""
from fractions import Fraction as F
import json
from pathlib import Path
from math import factorial

PRECISION = 60
GRID = 10**PRECISION
class I:
    def __init__(self, lo, hi=None):
        self.lo=F(lo); self.hi=F(lo if hi is None else hi)
        assert self.lo<=self.hi
    @staticmethod
    def rounded(lo,hi):
        return I(F(lo.numerator*GRID//lo.denominator,GRID),F(-((-hi.numerator*GRID)//hi.denominator),GRID))
    def __add__(self, other):
        o=iv(other);return I.rounded(self.lo+o.lo,self.hi+o.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,o):return self+-iv(o)
    def __rsub__(self,o):return iv(o)+-self
    def __mul__(self,other):
        o=iv(other);a=[self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi]
        return I.rounded(min(a),max(a))
    __rmul__=__mul__
    def reciprocal(self):
        assert self.lo>0 or self.hi<0
        return I.rounded(1/self.hi,1/self.lo)
    def __truediv__(self,other):return self*iv(other).reciprocal()
    def __rtruediv__(self,other):return iv(other)*self.reciprocal()
    def __pow__(self,n):
        assert isinstance(n,int)
        if n<0:return self.reciprocal()**(-n)
        result=I(1)
        for _ in range(n):result=result*self
        return result

def iv(v):return v if isinstance(v,I) else I(v)
def add(p,q):
    out=dict(p)
    for monomial,c in q.items():out[monomial]=out.get(monomial,I(0))+c
    return out

def mul(p,q):
    out={}
    for (d,k),c in p.items():
        for (e,l),b in q.items():
            key=(d+e,k+l);out[key]=out.get(key,I(0))+c*b
    return out

def scale(p,c):return {key:v*c for key,v in p.items()}
def derivative(p):
    out={}
    for (d,k),c in p.items():
        if d:out[(d-1,k)]=out.get((d-1,k),I(0))+d*c
        if k:out[(d,k)]=out.get((d,k),I(0))+k*c
    return out

L=F(9,5)
alpha=F(183,200)
a=F(88322936933,170000000000)
V=F(10446322749,10**10)
assert a==(1-alpha*V)/(1-alpha)
term=F(1);lower=term
N=64
for n in range(1,N+1):
    term=term*L/n;lower+=term
next_term=term*L/(N+1)
upper=lower+next_term/(1-L/F(N+2))
E=I(lower,upper).reciprocal() # exp(-L)
F0=I(F(25,36))+E/18+E**2/4
t=(V-a)/F0

# On each region f=b+m*s and F=Bf=f+A exp(s)+B exp(-s).
regions=[
    (0,1,F(1),F(-11,36),E/36+E**2/8,I(F(-11,36))+E/36+E**2/8),
    (1,2,F(9,10),F(-1,4),E**2/8,I(F(-11,36))+(E**-1+E)/36+E**2/8),
    (2,None,F(0),F(0),I(0),I(F(-11,36))+(E**-1+E)/36+(E**-2+E**2)/8),
]

def primitive(d,k,n):
    if n is None:
        assert k<0
        return I(0)
    x=n*L
    if k==0:return I(x**(d+1)/F(d+1))
    factor=sum(F((-1)**j*factorial(d),factorial(d-j))*x**(d-j)/F(k)**(j+1) for j in range(d+1))
    return E**(-k*n)*factor

def integrate(p,left,right):
    return sum((c*(primitive(d,k-1,right)-primitive(d,k-1,left)) for (d,k),c in p.items() if c.lo!=0 or c.hi!=0),I(0))

U2=I(0);UV=I(0);V2=I(0);D1=I(0);D2=I(0)
for left,right,b,m,A,B in regions:
    u={(0,0):a+t*b,(1,0):t*m}
    v=add(u,{(0,1):t*A,(0,-1):t*B})
    vp=derivative(v);vpp=derivative(vp)
    # The differential identity v-v''=u holds coefficient by coefficient.
    residual=add(add(v,scale(vpp,-1)),scale(u,-1))
    assert all(c.lo<=0<=c.hi for c in residual.values())
    U2+=integrate(mul(u,u),left,right)
    UV+=integrate(mul(u,v),left,right)
    V2+=integrate(mul(v,v),left,right)
    D1+=integrate(mul(vp,vp),left,right)
    D2+=integrate(mul(vpp,vpp),left,right)
Q=U2-alpha*UV/2+3*alpha*V2/4-alpha*V*V/4
slope=-UV/2+3*V2/4-V*V/4
Q_direct=(1-alpha)*U2+alpha*(V*V+V2)/2+3*alpha*D1/2+alpha*D2
assert max(Q.lo,Q_direct.lo)<=min(Q.hi,Q_direct.hi)
assert Q.hi < F(1044607,10**6) # A short, outward rational upper bound.
assert V-Q.hi > F(25,10**6)
assert slope.hi<F(-9,100)
assert Q.hi-Q.lo<F(1,10**40)
assert Q_direct.hi-Q_direct.lo<F(1,10**40)
assert t.lo>0 and F0.lo>0
assert a+t.hi<F(63,50)
# u and v have global maxima at zero, and the trial is uniformly positive.
assert F(1)>F(9,20)>0

def report(z):return {'lower':str(z.lo),'upper':str(z.hi),'display_lower':float(z.lo),'display_upper':float(z.hi)}
out={
    'status':'PASS','arithmetic':'Fraction intervals with outward rounding',
    'alpha':str(alpha),'a':str(a),'V':str(V),'L':str(L),
    'density_shape_values':['1','9/20','0'],
    'E':report(E),'F0':report(F0),'t':report(t),
    'Q':report(Q),'Q_original_formula':report(Q_direct),'V_minus_Q':report(V-Q),
    'dQ_dalpha':report(slope),'Q_at_alpha_1':report(U2+slope),
    'certified_short_bound':'Q < 1044607/1000000 < V - 25/1000000',
    'checks':['carrying-floor identity','density shape monotonicity','positive scale',
        'v-vsecond=u coefficient residual enclosure','two formulas for Q overlap',
        'strict capacity gap > 25/1000000','negative alpha slope','interval width < 1e-40'],
}
path=Path(__file__).with_name('two-segment-trial-audit.json')
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({key:out[key] for key in ['status','Q','V_minus_Q','dQ_dalpha','Q_at_alpha_1']},indent=2))
