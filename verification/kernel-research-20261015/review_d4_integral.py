#!/usr/bin/env python3
"""Independent exact cell and tail replay for the d4 elementary calibration."""
from fractions import Fraction as F
from pathlib import Path
from math import factorial,isqrt
import argparse,json,hashlib

def up(x):return (x.numerator+x.denominator-1)//x.denominator

def square(p):
    out={}
    for i,x in enumerate(p):
        for j,y in enumerate(p):out[i+j]=out.get(i+j,F(0))+x*y
    return out

def replay(path):
    raw=path.read_bytes();d=json.loads(raw)
    alpha,t,b,c=[F(d[k]) for k in ('alpha','t','b','c')]
    step=F(d['step']);R=F(d['tail_start']);S=d['scale'];n=d['cells']
    assert 0<alpha<1 and t>F(-1,2) and step>0 and n*step==R and S>0
    beta=1+t;rate=1+2*t;A=2-alpha/2;C=alpha/2;E=3*(1-alpha);H=3+F(9,2)*(1-alpha)
    q=(2*b+beta**2,3*c-beta*b,-beta*c)
    assert b<0 and c<0 and q[0]>0 and q[2]>0 and 4*q[0]*q[2]>q[1]*q[1]
    polynomial_exp=sum(((rate*step)**k/F(factorial(k)) for k in range(17)),F(0))
    exp_step=up(S/polynomial_exp)
    assert exp_step==d['exponential_step_upper_numerator']
    def kernel(r):return F(31,20)*r+F(93,80)-F(13,80)/(1+F(169,100)*r)
    exp_units=S;cell_units=0
    for k in range(n):
        left=k*step;right=left+step
        min_root=isqrt((S*S*kernel(left).numerator)//kernel(left).denominator)
        assert min_root>0
        sr=-2*beta+b*right+c*right**2
        qmax=max(q[0]+q[1]*left+q[2]*left**2,q[0]+q[1]*right+q[2]*right**2)
        reciprocal_D=right**2/(A*right**2+E*right+H)
        bound=2*right*(1+sr**2*reciprocal_D+qmax**2/C)
        cell_units+=up(step*exp_units*bound*S/min_root)
        exp_units=up(F(exp_units*exp_step,S))
    ss,qq=square((-2*beta,b,c)),square(q)
    coeff={1:F(2)}
    for j in range(5):coeff[j+1]=coeff.get(j+1,F(0))+2*abs(ss.get(j,F(0)))/A+2*abs(qq.get(j,F(0)))/C
    tail_poly=sum((v*sum((F(factorial(j),factorial(j-k))*R**(j-k)/rate**(k+1) for k in range(j+1)),F(0)) for j,v in coeff.items()),F(0))
    tail_units=up(exp_units*tail_poly)
    upper=F(cell_units+tail_units,S);target=F(d['target']);K=1-alpha/2+1/target
    assert upper==F(d['integral_upper']) and upper<target
    assert K==F(d['K']) and alpha<K<1
    return {'artifact':path.name,'artifact_SHA256':hashlib.sha256(raw).hexdigest(),'reviewer':'Codex AI subagent; separate Fraction cell and polynomial-tail implementation','status':'exact outward integral replay passed','alpha':str(alpha),'dimension_bound':'4','cells':n,'integral_upper':str(upper),'target':str(target),'strict_integral_margin':str(target-upper),'K':str(K),'K_minus_alpha':str(K-alpha),'external_PDE_review':'pending'}
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('artifact',type=Path);parser.add_argument('--output',required=True,type=Path);a=parser.parse_args();r=replay(a.artifact);a.output.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
