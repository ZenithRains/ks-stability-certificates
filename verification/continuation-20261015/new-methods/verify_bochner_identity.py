#!/usr/bin/env python3
"""Exact Fraction checks of the weighted Bochner/anchored elliptic identities.

Finite Fourier polynomials have rational, real coefficients. dotgrad multiplies
Fourier coefficients by -k.l directly, so no floating-point complex numbers are
introduced. The examples are positive periodic densities and screened signals.
"""
from fractions import Fraction as Q
import json
from itertools import product


def add(*polys):
    out={}
    for p in polys:
        for k,v in p.items():out[k]=out.get(k,Q(0))+v
    return {k:v for k,v in out.items() if v}

def scale(p,c):return {k:v*c for k,v in p.items() if v*c}

def mul(p,q):
    out={}
    for k,a in p.items():
        for l,b in q.items():
            m=tuple(x+y for x,y in zip(k,l));out[m]=out.get(m,Q(0))+a*b
    return {k:v for k,v in out.items() if v}

def dotgrad(p,q):
    out={}
    for k,a in p.items():
        for l,b in q.items():
            m=tuple(x+y for x,y in zip(k,l));v=-sum(x*y for x,y in zip(k,l))*a*b
            out[m]=out.get(m,Q(0))+v
    return {k:v for k,v in out.items() if v}

def lap(p):return {k:-sum(x*x for x in k)*v for k,v in p.items() if any(k)}

def hessian_square(p,d):
    out={}
    for i in range(d):
        for j in range(d):
            Hij={k:-k[i]*k[j]*v for k,v in p.items() if k[i]*k[j]}
            out=add(out,mul(Hij,Hij))
    return out

def compose(coeffs,p,d):
    one={(0,)*d:Q(1)};out={};power=one
    for a in coeffs:out=add(out,scale(power,a));power=mul(power,p)
    return out

def avg(p,d):return p.get((0,)*d,Q(0))

def example(d,coeffs):
    zero=(0,)*d;v={zero:Q(1)}
    for j in [0,1]:
        for s in [-1,1]:
            k=[0]*d;k[j]=s;v[tuple(k)]=Q(1,32)
    for s,t in product([-1,1],repeat=2):
        k=[0]*d;k[0]=s;k[1]=t;v[tuple(k)]=Q(1,64)
    if d==3:
        for sign in [-1,1]:k=[0]*d;k[2]=sign;v[tuple(k)]=Q(1,128)
    Delta=lap(v);u=add(v,scale(Delta,-1));vmin=v[zero]-sum(abs(z) for k,z in v.items() if k!=zero)
    vmax=v[zero]+sum(abs(z) for k,z in v.items() if k!=zero)
    umin=u[zero]-sum(abs(z) for k,z in u.items() if k!=zero)
    assert umin>0 and vmin>0
    F=compose(coeffs,v,d);Fp=compose([i*a for i,a in enumerate(coeffs) if i],v,d)
    Fpp=compose([i*(i-1)*a for i,a in enumerate(coeffs) if i>=2],v,d)
    # Both example functions are concave and positive on the certified interval.
    def scalar(x):return sum(a*x**i for i,a in enumerate(coeffs))
    assert min(scalar(vmin),scalar(vmax))>0
    assert len(coeffs)<=3 and (len(coeffs)<3 or coeffs[2]<=0)
    g2=dotgrad(v,v);J=mul(Delta,Delta);H=hessian_square(v,d)
    T=avg(mul(F,dotgrad(u,v)),d)
    RHS=avg(add(mul(F,g2),scale(mul(F,J),Q(1,3)),scale(mul(F,H),Q(2,3)),scale(mul(Fpp,mul(g2,g2)),Q(-1,3))),d)
    assert T==RHS and T>=0
    F1=sum(coeffs);anchored=add(mul(u,F),{zero:-F1})
    elliptic=avg(mul(anchored,add(u,scale(v,-1))),d)
    assert elliptic==T+avg(mul(mul(u,Fp),g2),d)
    eta=Q(d+2,3*d)
    remainder=T-avg(mul(F,g2),d)-eta*avg(mul(F,J),d)
    assert remainder>=0
    return {'dimension':d,'F_power_coefficients':list(map(str,coeffs)),
            'positive_density_floor':str(umin),'signal_interval':[str(vmin),str(vmax)],
            'bochner_left':str(T),'bochner_right':str(RHS),
            'anchored_elliptic_identity':'passed','eta':str(eta),
            'retained_trace_remainder':str(remainder)}

if __name__=='__main__':
    results=[example(d,coeffs) for d in [2,3] for coeffs in [[Q(-1,2),Q(1)],[Q(2),Q(0),Q(-1,4)]]]
    print(json.dumps({'status':'exact-calculus-examples-passed','results':results},indent=2))
