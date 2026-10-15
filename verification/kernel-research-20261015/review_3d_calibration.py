#!/usr/bin/env python3
"""Separate keyed-polynomial Fraction review of the radial Bessel calibration."""
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import argparse,hashlib,json

def poly(values):return {i:F(v) for i,v in enumerate(values) if F(v)}
def plus(*polys):
    z={}
    for p in polys:
        for k,v in p.items():z[k]=z.get(k,F(0))+v
    return {k:v for k,v in z.items() if v}
def scaled(p,c):return {k:c*v for k,v in p.items() if c*v}
def times(a,b):
    z={}
    for i,x in a.items():
        for j,y in b.items():z[i+j]=z.get(i+j,F(0))+x*y
    return {k:v for k,v in z.items() if v}
def derivative(p):return {k-1:k*v for k,v in p.items() if k}
def shift(p,k):return {j+k:v for j,v in p.items()}
def moment(p,c):return sum((v*F(factorial(j+1),1)/c**(j+2) for j,v in p.items()),F(0))
def review(path):
    raw=path.read_bytes();d=json.loads(raw)
    alpha,beta=F(d['alpha']),F(d['beta']);assert 0<alpha<1 and beta>F(1,2)
    assert 1<=len(d['b'])<=65
    b=poly(d['b']);A=2-alpha/2;B=2*(1-alpha);E=4-2*alpha;C=alpha/2;c=2*beta-1
    den={0:E,1:B,2:A};s=times(den,b)
    assert s.get(0,F(0))==-2*beta
    # q0 = s0' +(s0+2 beta)/r -beta*s0 -beta^2.
    divided=shift(plus(s,{0:2*beta}),-1)
    assert all(j>=0 for j in divided)
    q=plus(derivative(s),divided,scaled(s,-beta),{0:-beta*beta})
    assert q==poly(d['q'])
    # Check the interior differential identity after removing e^{-beta r}:
    # (r)''_beta -(r*s0)'_beta +r*q0 =0.
    Dbeta=lambda p:plus(derivative(p),scaled(p,-beta))
    residual=plus(Dbeta(Dbeta({1:F(1)})),scaled(Dbeta(shift(s,1)),-1),shift(q,1))
    assert residual=={}
    # s0^2 /D =r^2 (Ar^2+Br+E)b^2.
    derivative_energy=times(shift(den,2),times(b,b))
    J=F(1,c*c)+moment(plus(derivative_energy,scaled(times(q,q),1/C)),c)
    K=1-alpha/2+1/J
    assert J==F(d['J']) and K==F(d['K'])
    assert alpha<K<1
    return {'artifact':path.name,'artifact_SHA256':hashlib.sha256(raw).hexdigest(),'reviewer':'Codex AI subagent, shared analytic sources; separate keyed-polynomial Fraction implementation','status':'exact radial calibration identity and moment review passed','dimension_bound':'3','alpha':str(alpha),'beta':str(beta),'degree':max(b),'s0_origin':str(s.get(0,F(0))),'interior_calibration_residual':'0','J':str(J),'K':str(K),'K_minus_alpha':str(K-alpha),'K_decimal_diagnostic':float(K),'scope':'Full-point signal quadratic Q_alpha >=K v^2 on R^d for 1<=d<=3; weighted Cauchy-Schwarz, spherical averaging and constant extension give the analytic passage','external_PDE_review':'pending'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('artifact',type=Path);p.add_argument('--output',type=Path);a=p.parse_args();r=review(a.artifact)
    if a.output:a.output.write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({k:r[k] for k in ('artifact','status','alpha','degree','K_decimal_diagnostic')}))
