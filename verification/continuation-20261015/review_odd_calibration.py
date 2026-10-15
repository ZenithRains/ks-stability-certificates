#!/usr/bin/env python3
"""Separate keyed-polynomial Fraction review of fixed odd-dimensional calibrations."""
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import argparse,hashlib,json
MAPS={3:([1],1),5:([1,1],3),7:([3,3,1],15),9:([15,15,6,1],105)}
def poly(values):return {i:F(v) for i,v in enumerate(values) if F(v)}
def add(*ps):
    z={}
    for p in ps:
        for i,x in p.items():z[i]=z.get(i,F(0))+x
    return {i:x for i,x in z.items() if x}
def scale(p,a):return {i:x*a for i,x in p.items() if x*a}
def shift(p,k):return {i+k:x for i,x in p.items()}
def mul(a,b):
    z={}
    for i,x in a.items():
        for j,y in b.items():z[i+j]=z.get(i+j,F(0))+x*y
    return {i:x for i,x in z.items() if x}
def derivative(p):return {i-1:i*x for i,x in p.items() if i}
def integral(p,gamma):return sum((x*F(factorial(i))/gamma**(i+1) for i,x in p.items()),F(0))
def evaluate(p,x):return sum((v*x**i for i,v in p.items()),F(0))
def review(path):
    raw=path.read_bytes();d=json.loads(raw);dim=int(d.get('dimension_bound',3));assert dim in MAPS
    alpha,beta=F(d['alpha']),F(d['beta']);assert 0<alpha<1 and beta>F(1,2)
    Pvalues,cd=MAPS[dim];P=poly(Pvalues);P0=P[0];W=shift(P,1);m=dim-1;t=1-alpha;A=2-alpha/2;C=alpha/2
    # h=H/W. Verify its radial-kernel Riccati ODE without symbolic software.
    H=add(W,scale(P,dim-2),scale(shift(derivative(P),1),-1))
    residual=add(mul(derivative(H),W),scale(mul(H,derivative(W)),-1),scale(mul(H,H),-1),scale(mul(H,P),m),mul(W,W))
    assert residual=={}
    assert integral(W,F(1))==cd
    Dp=add(scale(shift(P,2),A),scale(P,m),scale(H,t*m))
    assert all(x>0 for x in Dp.values())
    b=poly(d['b']);s=mul(Dp,b);q=poly(d['q'])
    N=add(derivative(mul(W,s)),scale(mul(W,s),-beta),scale(derivative(derivative(W)),-1),scale(derivative(W),2*beta),scale(W,-beta*beta))
    assert add(N,scale(mul(W,q),-1))=={}
    assert evaluate(N,F(0))==0
    assert s.get(0,F(0))==2*P.get(1,F(0))/P0-2*beta # p'(0)=1; exact cancellation at the origin.
    assert derivative(W).get(0,F(0))/P0==1
    # Ws0 provides the first-order term; q is its exact polynomial quotient.
    gradient=mul(mul(shift(P,2),Dp),mul(b,b))
    bracket=add({0:F(1)},gradient,scale(mul(q,q),1/C))
    J=F(cd,P0*P0)*integral(mul(W,bracket),2*beta-1)
    K=1-alpha/2+1/J
    assert J==F(d['J']) and K==F(d['K'])
    claim=F(d.get('claimed_K',d['K']));assert alpha<claim<=K<1
    return {'artifact':path.name,'artifact_SHA256':hashlib.sha256(raw).hexdigest(),'reviewer':'Codex AI subagent; shared sources, separately derived radial identities and keyed-polynomial Fraction implementation','status':'exact odd-dimensional calibration and normalization review passed','external_PDE_review':'pending','dimension_bound':str(dim),'alpha':str(alpha),'beta':str(beta),'polynomial_degree':max(b),'kernel_mass':'1','kernel_Riccati_residual':'0','origin_evaluation_coefficient':'1','calibration_polynomial_residual':'0','Dp_coefficients':{str(i):str(v) for i,v in sorted(Dp.items())},'J':str(J),'certified_capacity':str(K),'claimed_K':str(claim),'capacity_margin':str(K-claim),'claimed_K_minus_alpha':str(claim-alpha),'capacity_decimal_diagnostic':float(K)}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('artifacts',type=Path,nargs='+');p.add_argument('--output',type=Path,required=True);a=p.parse_args();rs=[review(x) for x in a.artifacts];a.output.write_text(json.dumps(rs,indent=2)+'\n')
    for r in rs:print({k:r[k] for k in ('artifact','status','dimension_bound','alpha','claimed_K','capacity_decimal_diagnostic')})
