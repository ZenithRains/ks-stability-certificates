"""Exact checks for two obstructions and a stabilizing harmonic feedback.
Only the Python standard library is required. Spatial averages are normalized.
"""
from fractions import Fraction as F
from collections import defaultdict
import json

def add(*xs):
    r=defaultdict(F)
    for x in xs:
        for k,v in x.items():r[k]+=v
    return {k:v for k,v in r.items() if v}
def scale(x,a):return {k:v*a for k,v in x.items() if v*a}
def mul(x,y):
    r=defaultdict(F)
    for k,v in x.items():
        for l,w in y.items():r[k+l]+=v*w
    return {k:v for k,v in r.items() if v}
def K(x):return {k:v/F(1+k*k) for k,v in x.items()}
def lap(x):return {k:-k*k*v for k,v in x.items() if k}
def div_flux(x,y):
    r=defaultdict(F)
    for k,v in x.items():
        for l,w in y.items():r[k+l]-=(k+l)*l*v*w
    return {k:v for k,v in r.items() if v}
def rhs(U,alpha,lam):
    return add(lap(U),scale(div_flux(U,K(U)),-alpha*lam),scale(add(U,scale(mul(U,U),-1)),lam))
def derivative_rhs(U,f,alpha,lam):
    return add(lap(f),scale(add(div_flux(f,K(U)),div_flux(U,K(f))),-alpha*lam),scale(add(f,scale(mul(U,f),-2)),lam))

def main():
    alpha=F(9,10);lam=F(100)
    c=F(7,10);amp=F(133,200);k=2
    U={0:c,k:amp/2,-k:amp/2}
    ut=rhs(U,alpha,lam)
    utt=derivative_rhs(U,ut,alpha,lam)
    cprime=ut[0];aprime=2*ut[k];bprime=2*ut[2*k]
    g0=(c-1)*cprime;gk=amp*aprime/2
    assert cprime==F(-889,800)
    assert aprime==F(532,125)
    assert bprime==F(194579,20000)
    assert g0==F(2667,8000) and gk==F(17689,12500)
    assert all(ut.get(j,F(0))==0 for j in range(1,7) if j not in (k,2*k))
    s=F(k*k);rho=s/(1+s)
    H=1-alpha*s*(1/(1+4*s)-1/(2*(1+s)))
    G=alpha*rho-F(1,2)
    ell=-s+lam*(1-(2-alpha*rho)*c)
    positive_terms=ell*aprime-lam*(2-alpha*rho)*cprime*amp
    feedback=-lam*H*amp*bprime
    asecond=2*utt[k]
    assert asecond==positive_terms+feedback
    eps=F(1,100);Up={0:1-eps,1:eps,-1:eps}
    Vt=K(rhs(Up,alpha,lam));vp=sum(Vt.values())
    assert vp==F(4251,10000)
    out={
      'parameters':{'alpha':str(alpha),'lambda':str(lam)},
      'universal_quadratic_obstruction':{
        'initial_density':'7/10 + (133/200)*cos(2*x)',
        'density_min':str(c-amp),'density_max':str(c+amp),
        'mean_derivative':str(cprime),'fundamental_cosine_derivative':str(aprime),
        'second_harmonic_cosine_derivative':str(bprime),
        'coefficient_of_weight_at_zero':str(g0),
        'coefficient_of_weight_at_plus_minus_two':str(gk),
        'H':str(H),'G':str(G),
        'amplitude_second_derivative':str(asecond),
        'amplitude_second_derivative_float':float(asecond),
        'second_harmonic_feedback_contribution':str(feedback),
        'remaining_contribution_to_amplitude_second_derivative':str(positive_terms)},
      'positive_potential_part_obstruction':{
        'initial_density':'99/100 + (1/50)*cos(x)',
        'initial_potential':'99/100 + (1/100)*cos(x)',
        'potential_derivative_at_zero':str(vp)}}
    print(json.dumps(out,indent=2))
    return out

if __name__=='__main__':main()
