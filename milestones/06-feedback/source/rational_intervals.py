"""Minimal exact rational intervals for the elementary feedback certificate."""
from __future__ import annotations
from fractions import Fraction as Q
from math import isqrt

class I:
    def __init__(self,lo,hi=None):
        self.lo=Q(lo); self.hi=Q(lo if hi is None else hi)
        if self.lo>self.hi:raise ValueError('reversed interval')
    @staticmethod
    def of(v):return v if isinstance(v,I) else I(v)
    def __add__(self,v):
        v=I.of(v);return I(self.lo+v.lo,self.hi+v.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,v):return self+-I.of(v)
    def __rsub__(self,v):return I.of(v)+-self
    def __mul__(self,v):
        v=I.of(v);a=[x*y for x in [self.lo,self.hi] for y in [v.lo,v.hi]]
        return I(min(a),max(a))
    __rmul__=__mul__
    def reciprocal(self):
        if self.lo<=0<=self.hi:raise ZeroDivisionError('interval contains zero')
        return I(1/self.hi,1/self.lo)
    def __truediv__(self,v):return self*I.of(v).reciprocal()
    def __rtruediv__(self,v):return I.of(v)*self.reciprocal()
    def sqrt(self,digits=32):
        if self.lo<0:raise ValueError('negative sqrt interval')
        D=10**digits
        a=isqrt(self.lo.numerator*D*D//self.lo.denominator)
        b=isqrt(self.hi.numerator*D*D//self.hi.denominator)
        if b*b*self.hi.denominator<self.hi.numerator*D*D:b+=1
        return I(Q(a,D),Q(b,D))
    def log(self,terms=36):
        if self.lo<=0:raise ValueError('log needs positivity')
        low=logq(self.lo,terms); high=logq(self.hi,terms)
        return I(low.lo,high.hi)

def series_log(q:Q,n:int)->I:
    assert 1<=q<=2
    z=(q-1)/(q+1);z2=z*z; power=z;s=Q(0)
    for j in range(n):
        s+=2*power/(2*j+1);power*=z2
    error=2*power/((2*n+1)*(1-z2))
    return I(s,s+error)

def logq(q:Q,n:int)->I:
    if q<=0:raise ValueError('log input')
    k=q.numerator.bit_length()-q.denominator.bit_length()
    two=Q(2)**k;t=q/two
    while t<1:t*=2;k-=1
    while t>=2:t/=2;k+=1
    return series_log(t,n)+k*series_log(Q(2),n)
