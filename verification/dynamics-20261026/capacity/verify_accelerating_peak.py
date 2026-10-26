#!/usr/bin/env python3
"""Exact first jets for an accelerating signal peak in the complete PDE.

Adapted from the reviewed round-9 capacity derivation. The fixed new profile
and uniform positive signs are independent of the old negative-jet witness.
No floating-point values enter acceptance.
"""
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import json
import interval_arithmetic as mod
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
    data={'alpha':'457/500','a':'226519301767/430000000000','V':'1001/1000','spacing':'1/4','shape_values':['1']+[str(F(2,5)*F(10-i,9)) for i in range(1,11)]}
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
    exterior_floor_growth=a*(1-a)-alpha*a*(evaluate(vs[N],N)-a)
    out={'alpha':str(alpha),'direction':direction,'a':str(a),'V':str(V) if peak_interval is None else report(V),'Bv_at_origin':report(weighted_sum(vs)),'density_peak':report(u0),'gap_R':report(V-Q),'g0_resolvent':report(g0),'R_tau_inviscid':report(Rdot),'R_tau_diffusion_coefficient':report(RdotD),'v_tau_diffusion_coefficient':report(gD0),'Q_tau_inviscid':report(Qdot),'Q_tau_diffusion_coefficient':report(QdotD),'u_tau_peak_inviscid':report(evaluate(fs[0],0)),'exterior_floor_growth_lower':report(exterior_floor_growth),'status':'PASS','scope':'Exact first-jet interval audit of the unsmoothed continuous polygon; smoothed profiles converge to these jets. Diffusion coefficients are distributional limits.'}
    return out


def interval(rec,key):return I(rec[key]['lower'],rec[key]['upper'])

def main():
    lo=F(457,500);hi=F(1);mid=(lo+hi)/2
    samples=[audit(str(x)) for x in [lo,mid,hi]]
    p0,pm,p1=[interval(x,'R_tau_inviscid') for x in samples]
    bernstein=[p0,2*pm-(p0+p1)/2,p1]
    assert all(x.lo>F(1,50) for x in bernstein)
    # R and the diffusion coefficient are affine in alpha.
    for rec in [samples[0],samples[-1]]:
        assert interval(rec,'gap_R').lo>F(46,100000)
        assert interval(rec,'R_tau_diffusion_coefficient').lo>F(28,5)
        assert interval(rec,'density_peak').hi<F(1901,1000)
        assert interval(rec,'density_peak').lo>F(1001,1000)
        assert interval(rec,'u_tau_peak_inviscid').hi<0
    lam=F(3000)
    assert F(46,100000)-1/lam>F(1,10000)
    assert F(1,50)-1/lam**2>F(19,1000)
    rows=[audit(str(alpha)) for alpha in [lo,F(19,20),F(99,100),hi]]
    result={'status':'PASS','alpha_interval':[str(lo),str(hi)],
        'profile':{'floor':samples[0]['a'],'signal_peak':'1001/1000',
            'shape_knots':[['0','1'],['1/4','2/5'],['5/2','0']],
            'density_peak':samples[0]['density_peak']},
        'R_tau_quadratic_Bernstein_coefficients':[report(x) for x in bernstein],
        'uniform_bounds':{'R':'>46/100000','R_tau_inviscid':'>1/50',
            'R_tau_diffusion_coefficient':'>28/5','density_peak':'<1901/1000'},
        'smoothed_conclusion':{'lambda':'>=3000','H':'>1/10000','H_tau':'>19/1000',
            'smoothing':'Every sufficiently small positive heat time, uniformly over alpha; existence of a smoothing threshold is analytic.'},
        'sample_jets':rows,
        'scope':'The interval arithmetic certifies polygon jets and their smoothing limits. The companion proof transfers them to smooth actual full-PDE initial states. No lifetime or stabilization assertion follows from these initial signs.'}
    Path(__file__).with_name('accelerating-peak-certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'PASS','Bernstein':[report(x) for x in bernstein],
        'samples':[{k:r[k] for k in ['alpha','gap_R','R_tau_inviscid','R_tau_diffusion_coefficient','density_peak']} for r in rows]},indent=2))

if __name__=='__main__':main()
