#!/usr/bin/env python3
"""Rational-interval first jet of the static-capacity trial along the PDE.

Imports only arithmetic primitives from the archived verifier. It never edits
archived files. All displayed decimals accompany rational interval endpoints.
"""
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import importlib.util
import json
import os

def find_repository():
    here=Path(__file__).resolve()
    candidates=([Path(os.environ['KS_CERT_REPO'])] if os.environ.get('KS_CERT_REPO') else [])
    candidates+=list(here.parents)+[p/'history-reconstruction' for p in here.parents]
    for p in candidates:
        if (p/'docs/model.md').is_file() and (p/'verification/continuum-20261016/static-ceiling-0914/replay_capacity.py').is_file():return p
    raise RuntimeError('Repository not found. Set KS_CERT_REPO to the repository root.')
ROOT=find_repository()
SOURCE=ROOT/'verification/continuum-20261016/static-ceiling-0914/replay_capacity.py'
spec=importlib.util.spec_from_file_location('capacity_interval_arithmetic',SOURCE)
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
I,add,mul,scale,diff,report=mod.I,mod.add,mod.mul,mod.scale,mod.diff,mod.report

def shift(p,k):return {(d,j+k):c for (d,j),c in p.items()}
def const(c):return {(0,0):c}
def primitive(p):
    out={}
    for (d,k),c in p.items():
        if k==0:
            out=add(out,{(d+1,0):c/F(d+1)})
        else:
            out=add(out,{(d-j,k):c*F((-1)**j*factorial(d),factorial(d-j))/F(k)**(j+1) for j in range(d+1)})
    return out

def audit(alpha_value=None,direction='full',peak_interval=None):
    data=json.loads((ROOT/'verification/continuum-20261016/static-ceiling-0914/capacity-trial.json').read_text())
    alpha,a,V,L=map(F,(data['alpha'],data['a'],data['V'],data['spacing']))
    if alpha_value is not None:alpha=F(alpha_value)
    if peak_interval is not None:V=I(*peak_interval)
    ys=list(map(F,data['shape_values']));N=len(ys)-1
    elo=sum(L**j/F(factorial(j)) for j in range(101))
    ehi=elo+L**101/F(factorial(101))/(1-L/F(102))
    E=I(elo,ehi).reciprocal()
    slopes=[(q-p)/L for p,q in zip(ys,ys[1:])]
    jumps=[q-p for p,q in zip(slopes,slopes[1:]+[F(0)])]
    D=ys[0]+slopes[0]+sum((j*E**i for i,j in enumerate(jumps,1)),I(0))
    t=mod.iv(V-a)/D
    def evaluate(p,n):
        if n is None:
            for (d,k),c in p.items():
                if c.lo or c.hi:assert k<0,(d,k)
            return I(0)
        return sum((c*(n*L)**d*E**(-k*n) for (d,k),c in p.items()),I(0))
    def integral(p,n,end):
        P=primitive(p);return evaluate(P,end)-evaluate(P,n)
    us=[];vs=[];fs=[]
    for i in range(N+1):
        m=slopes[i] if i<N else F(0);b=ys[i]-m*i*L
        A=sum((jumps[j-1]*E**j/2 for j in range(i+1,N+1)),I(0))
        C=I(slopes[0])+sum((jumps[j-1]*(E**(-j)+E**j)/2 for j in range(1,i+1)),I(0))+A
        u={(0,0):a+t*b,(1,0):t*m}
        v=add(u,{(0,1):t*A,(0,-1):t*C})
        reaction=add(u,scale(mul(u,u),-1))
        taxis=scale(diff(mul(u,diff(v))),-alpha)
        f=add(reaction,taxis) if direction=='full' else reaction if direction=='reaction' else taxis
        us.append(u);vs.append(v);fs.append(f)
    def weighted_sum(pieces):
        return sum((integral(shift(p,-1),i,i+1 if i<N else None) for i,p in enumerate(pieces)),I(0))
    g0=weighted_sum(fs)
    gs=[];prefix_plus=prefix_minus=I(0)
    for i,f in enumerate(fs):
        Pp=primitive(shift(f,1));Pm=primitive(shift(f,-1))
        left=add(Pp,const(prefix_plus-evaluate(Pp,i)))
        right=scale(Pm,-1) if i==N else add(scale(Pm,-1),const(g0-prefix_minus+evaluate(Pm,i)))
        g=scale(add(add(shift(left,-1),shift(right,1)),const(I(0))),F(1,2))
        g=add(g,{(0,-1):g0/2})
        gs.append(g)
        if i<N:
            prefix_plus=prefix_plus+integral(shift(f,1),i,i+1)
            prefix_minus=prefix_minus+integral(shift(f,-1),i,i+1)
    U2=weighted_sum([mul(u,u) for u in us]);UV=weighted_sum([mul(u,v) for u,v in zip(us,vs)]);V2=weighted_sum([mul(v,v) for v in vs])
    Q=U2-alpha*UV/2+3*alpha*V2/4-alpha*V*V/4
    if direction=='full':assert max(g0.lo,(V-Q).lo)<=min(g0.hi,(V-Q).hi)
    u0=evaluate(us[0],0)
    Qdot=2*weighted_sum([mul(u,f) for u,f in zip(us,fs)])-alpha/2*weighted_sum([add(mul(f,v),mul(u,g)) for u,v,f,g in zip(us,vs,fs,gs)])+3*alpha/2*weighted_sum([mul(v,g) for v,g in zip(vs,gs)])-alpha*V*g0/2
    Rdot=g0-Qdot
    # Distributional diffusion variation: u_xx is a finite signed measure.
    B_uuxx=t*slopes[0]*u0
    B_vuxx=t*slopes[0]*V
    for i,j in enumerate(jumps,1):
        B_uuxx=B_uuxx+t*j*E**i*evaluate(us[min(i,N)],i)
        B_vuxx=B_vuxx+t*j*E**i*evaluate(vs[min(i,N)],i)
    gD0=V-u0
    QdotD=2*B_uuxx-alpha/2*(B_vuxx+UV-U2)+3*alpha/2*(V2-UV)-alpha*V*gD0/2
    RdotD=gD0-QdotD
    # Independent pointwise resolvent check of g and derivative continuity.
    residuals=[]
    for f,g in zip(fs,gs):
        residual=add(add(g,scale(diff(diff(g)),-1)),scale(f,-1))
        assert all(c.lo<=0<=c.hi for c in residual.values())
    assert evaluate(diff(gs[0]),0).lo<=0<=evaluate(diff(gs[0]),0).hi
    for i in range(1,N+1):
        for deriv in [lambda p:p,diff]:
            z=evaluate(deriv(gs[i-1]),i)-evaluate(deriv(gs[i]),i)
            assert z.lo<=0<=z.hi
    if direction=='full' and alpha==F(457,500):assert Rdot.hi<F(-1,10000)
    exterior_floor_growth=a*(1-a)-alpha*a*(evaluate(vs[N],N)-a)
    out={'alpha':str(alpha),'direction':direction,'a':str(a),'V':str(V) if peak_interval is None else report(V),'Bv_at_origin':report(weighted_sum(vs)),'density_peak':report(u0),'gap_R':report(V-Q),'g0_resolvent':report(g0),'R_tau_inviscid':report(Rdot),'R_tau_diffusion_coefficient':report(RdotD),'v_tau_diffusion_coefficient':report(gD0),'Q_tau_inviscid':report(Qdot),'Q_tau_diffusion_coefficient':report(QdotD),'u_tau_peak_inviscid':report(evaluate(fs[0],0)),'exterior_floor_growth_lower':report(exterior_floor_growth),'status':'PASS','scope':'Exact first-jet interval audit of the unsmoothed continuous polygon; smoothed profiles converge to these jets. Diffusion coefficients are distributional limits.'}
    return out

if __name__=='__main__':
    result=[audit(q) for q in ['457/500','183/200','19/20','99/100','1']]+[audit('457/500',d) for d in ['reaction','taxis']]
    path=Path(__file__).with_name('exact-initial-derivatives.json');path.write_text(json.dumps(result,indent=2)+'\n')
    for r in result:
        print(r['alpha'],r['direction'],{k:r[k]['display_lower'] for k in ['gap_R','R_tau_inviscid','R_tau_diffusion_coefficient','v_tau_diffusion_coefficient','u_tau_peak_inviscid','exterior_floor_growth_lower']})
