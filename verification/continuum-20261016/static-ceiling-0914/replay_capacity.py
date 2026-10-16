#!/usr/bin/env python3
"""Fixed rational monotone piecewise-linear static-capacity trial.

Every operation after reading the rational descriptor uses Fraction intervals.
The density is even, constant at its floor plus a scaled decreasing polygon.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import argparse,json,hashlib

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

def verify(data):
    alpha,a,V,L=map(F,(data['alpha'],data['a'],data['V'],data['spacing']))
    y=list(map(F,data['shape_values']));N=len(y)-1
    assert 0<alpha<1 and 0<a<1<V and 0<L<=3 and 1<=N<=64
    assert F(data['gap_floor'])>0 and F(data['slope_ceiling'])<0
    assert F(data['density_upper'])>V
    assert a==(1-alpha*V)/(1-alpha)
    assert y[0]>0 and y[-1]==0 and all(u>=v>=0 for u,v in zip(y,y[1:]))
    lower=sum(L**j/F(factorial(j)) for j in range(101))
    upper=lower+(L**101/F(factorial(101)))/(1-L/F(102))
    E=I(lower,upper).reciprocal()
    slopes=[(v-u)/L for u,v in zip(y,y[1:])]
    jumps=[v-u for u,v in zip(slopes,slopes[1:]+[F(0)])]
    F0=y[0]+slopes[0]+sum((d*E**j for j,d in enumerate(jumps,1)),I(0))
    assert F0.lo>0
    t=(I(V-a))/F0
    def primitive(i,k,n):
        if n is None:
            assert k<0;return I(0)
        x=n*L
        if k==0:return I(x**(i+1)/F(i+1))
        factor=sum(F((-1)**j*factorial(i),factorial(i-j))*x**(i-j)/F(k)**(j+1) for j in range(i+1))
        return factor*E**(-k*n)
    def integrate(p,i,end):return sum((c*(primitive(d,k-1,end)-primitive(d,k-1,i)) for (d,k),c in p.items() if c.lo or c.hi),I(0))
    U2=UV=V2=D1=D2=I(0)
    for i in range(N+1):
        m=slopes[i] if i<N else F(0);b=y[i]-m*i*L
        A=sum((jumps[j-1]*E**j/2 for j in range(i+1,N+1)),I(0))
        B=I(slopes[0])+sum((jumps[j-1]*(E**(-j)+E**j)/2 for j in range(1,i+1)),I(0))+A
        u={(0,0):a+t*b,(1,0):t*m}
        v=add(u,{(0,1):t*A,(0,-1):t*B});vp=diff(v);vpp=diff(vp)
        end=i+1 if i<N else None
        U2=U2+integrate(mul(u,u),i,end);UV=UV+integrate(mul(u,v),i,end);V2=V2+integrate(mul(v,v),i,end)
        D1=D1+integrate(mul(vp,vp),i,end);D2=D2+integrate(mul(vpp,vpp),i,end)
    Q=U2-alpha*UV/2+3*alpha*V2/4-alpha*V*V/4
    Qoriginal=(1-alpha)*U2+alpha*(V*V+V2)/2+3*alpha*D1/2+alpha*D2
    slope=-UV/2+3*V2/4-V*V/4
    assert max(Q.lo,Qoriginal.lo)<=min(Q.hi,Qoriginal.hi)
    assert Q.hi<V-F(data['gap_floor']) and slope.hi<F(data['slope_ceiling'])
    assert (a+t*y[0]).hi<F(data['density_upper'])
    assert Q.hi-Q.lo<F(1,10**45) and Qoriginal.hi-Qoriginal.lo<F(1,10**45)
    return {'status':'PASS','alpha':str(alpha),'a':str(a),'V':str(V),'spacing':str(L),'pieces':N,'E':report(E),'F0':report(F0),'scale':report(t),'density_maximum':report(a+t*y[0]),'Q':report(Q),'Q_original':report(Qoriginal),'gap':report(V-Q),'dQ_dalpha':report(slope),'checks':['exact characteristic identity','positive decreasing density shape','positive normalization','signal global maximum by even monotone convolution','two exact signal quadratic formulas overlap','strict capacity gap','negative alpha slope','width below 1e-45']}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('descriptor',type=Path);ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
    result=verify(json.loads(args.descriptor.read_text()))
    result['descriptor_sha256']=hashlib.sha256(args.descriptor.read_bytes()).hexdigest();result['verifier_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['status','alpha','pieces','gap','dQ_dalpha']},indent=2))
