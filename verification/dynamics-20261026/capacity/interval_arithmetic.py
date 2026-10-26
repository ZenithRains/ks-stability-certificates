"""Outward rational intervals and exponential-polynomial arithmetic.

Arithmetic primitives preserved from the project capacity replay.
Source: verification/continuum-20261016/static-ceiling-0914/replay_capacity.py
at main 56e9bbfb96f26a071852ff8778ea4a77e859b5b9.
"""
from fractions import Fraction as F
GRID=10**70
class I:
    def __init__(self,lo,hi=None):
        self.lo=F(lo);self.hi=F(lo if hi is None else hi)
        if self.lo>self.hi:raise ValueError('interval order')
    @staticmethod
    def rounded(lo,hi):return I(F(lo.numerator*GRID//lo.denominator,GRID),F(-((-hi.numerator*GRID)//hi.denominator),GRID))
    def __add__(self,x):
        x=iv(x);return I.rounded(self.lo+x.lo,self.hi+x.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,x):return self+-iv(x)
    def __rsub__(self,x):return iv(x)+-self
    def __mul__(self,x):
        x=iv(x);r=[u*v for u in [self.lo,self.hi] for v in [x.lo,x.hi]]
        return I.rounded(min(r),max(r))
    __rmul__=__mul__
    def reciprocal(self):
        if not(self.lo>0 or self.hi<0):raise ValueError('division by interval containing zero')
        return I.rounded(1/self.hi,1/self.lo)
    def __truediv__(self,x):return self*iv(x).reciprocal()
    def __pow__(self,n):
        if n<0:return self.reciprocal()**(-n)
        z=I(1)
        for _ in range(n):z=z*self
        return z
def iv(x):return x if isinstance(x,I) else I(x)
def add(p,q):
    d=dict(p)
    for k,c in q.items():d[k]=d.get(k,I(0))+c
    return d
def mul(p,q):
    d={}
    for (i,j),c in p.items():
        for (k,l),b in q.items():d[i+k,j+l]=d.get((i+k,j+l),I(0))+c*b
    return d
def scale(p,c):return {k:v*c for k,v in p.items()}
def diff(p):
    d={}
    for (i,j),c in p.items():
        if i:d[i-1,j]=d.get((i-1,j),I(0))+i*c
        if j:d[i,j]=d.get((i,j),I(0))+j*c
    return d
def report(z):return {'lower':str(z.lo),'upper':str(z.hi),'display_lower':float(z.lo),'display_upper':float(z.hi)}

