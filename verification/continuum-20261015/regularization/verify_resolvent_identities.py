#!/usr/bin/env python3
"""Exact polynomial and finite-graph checks for coupled resolvent density.

The eight formal variables Q,Z,P,T,h,c,e,alpha use Fraction coefficients.
The script checks identities, not a new coefficient parameter endpoint.
"""
from fractions import Fraction as F
import hashlib,json
from pathlib import Path

N=8
ZERO=(0,)*N

def const(x):return {ZERO:F(x)} if x else {}
def var(i):
    k=[0]*N;k[i]=1
    return {tuple(k):F(1)}
def add(*ps):
    out={}
    for p in ps:
        for k,x in p.items():out[k]=out.get(k,F(0))+x
    return {k:x for k,x in out.items() if x}
def scale(p,c):return {k:x*c for k,x in p.items() if x*c}
def neg(p):return scale(p,-1)
def sub(p,q):return add(p,neg(q))
def mul(*ps):
    out=const(1)
    for p in ps:
        new={}
        for k,x in out.items():
            for l,y in p.items():
                m=tuple(i+j for i,j in zip(k,l));new[m]=new.get(m,F(0))+x*y
        out={k:x for k,x in new.items() if x}
    return out

def joint(q,z,P,h,T,c,a):
    s=add(const(1),q);d=sub(q,z)
    return add(mul(s,q,P),neg(mul(add(mul(a,sub(mul(s,P),h)),T),d)),mul(c,s,q,z))

def formal_checks():
    Q,Z,P,T,h,c,e,a=[var(i) for i in range(N)]
    beta=sub(const(1),a)
    q=add(Q,mul(a,e,P));z=add(Z,mul(e,T))
    hnew=add(h,scale(mul(a,e,P,P),F(1,2)))
    old=joint(Q,Z,P,h,T,c,a);new=joint(q,z,P,hnew,T,c,a)
    leading=lambda x,y:add(mul(beta,x,P),mul(a,y,P),neg(mul(sub(x,y),T)))
    buffer=mul(e,add(mul(a,beta,P,P),mul(T,T)))
    assert sub(leading(q,z),leading(Q,Z))==buffer
    sigma=add(const(1),Q);s=add(const(1),q)
    compact=add(mul(e,add(mul(a,sub(mul(sub(const(2),a),sigma),const(1)),P,P),mul(T,T),mul(a,a,P,h),mul(a,T,sub(mul(Q,P),h)),scale(mul(a,a,P,P,sub(q,z)),F(-1,2)))),mul(a,a,e,e,P,P,P))
    pot=sub(mul(c,s,q,z),mul(c,sigma,Q,Z))
    assert sub(new,old)==add(compact,pot)
    e1=add(mul(a,beta,P,P),mul(T,T),mul(a,add(mul(sub(const(2),scale(a,F(3,2))),Q),scale(mul(a,Z),F(1,2))),P,P),mul(a,h,sub(mul(a,P),T)),mul(a,Q,P,T),mul(c,add(mul(a,P,add(const(1),scale(Q,2)),Z),mul(T,add(const(1),Q),Q))))
    e2=add(mul(a,a,sub(const(1),scale(a,F(1,2))),P,P,P),scale(mul(a,a,P,P,T),F(1,2)),mul(c,add(mul(a,a,P,P,Z),mul(a,P,T,add(const(1),scale(Q,2))))))
    e3=mul(c,a,a,P,P,T)
    assert sub(new,old)==add(mul(e,e1),mul(e,e,e2),mul(e,e,e,e3))
    # The exact new/old norm pullback is a formal square identity.
    Wnew=add(mul(q,q),mul(z,z));Wold=add(mul(Q,Q),mul(Z,Z))
    norm_delta=add(scale(mul(e,add(mul(a,Q,P),mul(Z,T))),2),mul(e,e,add(mul(a,a,P,P),mul(T,T))))
    assert sub(Wnew,Wold)==norm_delta
    return {'formal_variables':['Q','Z','P','T','h','c','epsilon','alpha'],'leading_cancellation':'passed','full_compact_identity':'passed','full_epsilon_cubic_expansion':'passed','quadratic_norm_pullback_identity':'passed','full_difference_nonzero_monomials':len(sub(new,old))}


def resolvent_affine_step(x,lam,k,jump,location):
    left=(x)/(1+lam*k)
    if left<location:return left,k*left
    right=(x-lam*jump)/(1+lam*k)
    if right>location:return right,k*right+jump
    old=location;out=(x-old)/lam
    assert k*location<=out<=k*location+jump
    return old,out


def scalar_joint(q,z,p,h,G,c,a):return (1+q)*q*p-(a*((1+q)*p-h)+G)*(q-z)+c*(1+q)*q*z


def finite_graph_checks():
    a=F(2,5);eps=F(1,20);k=F(3,4);jump=F(1,7);loc=F(1,5)
    slope=F(5,6);gjump=F(1,9);gloc=F(1,10);c=F(1,8)
    qs=[F(-1,4),F(0),F(1,10),loc+a*eps*k*loc,loc+a*eps*(k*loc+jump),F(1,3)]
    zs=[F(-1,4),F(0),F(1,20),gloc+eps*slope*gloc,gloc+eps*(slope*gloc+gjump),F(1,4)]
    graph_count=0;identity_count=0
    for q in qs:
        Q,P=resolvent_affine_step(q,a*eps,k,jump,loc)
        assert q==Q+a*eps*P
        assert min(q,F(0))<=Q<=max(q,F(0))
        h=k*Q*Q/2+jump*max(Q-loc,F(0));hn=h+a*eps*P*P/2
        for z in zs:
            Z,T=resolvent_affine_step(z,eps,slope,gjump,gloc)
            assert z==Z+eps*T and min(z,F(0))<=Z<=max(z,F(0))
            old=scalar_joint(Q,Z,P,h,T,c,a);new=scalar_joint(q,z,P,hn,T,c,a)
            compact=eps*(a*((2-a)*(1+Q)-1)*P*P+T*T+a*a*P*h+a*T*(Q*P-h)-a*a*P*P*(q-z)/2)+a*a*eps*eps*P**3
            pot=c*((1+q)*q*z-(1+Q)*Q*Z)
            assert new-old==compact+pot
            graph_count+=1;identity_count+=1
    # An anchor jump is filled: zero stays anchored and nearby outputs lie in it.
    anchor=[]
    for x in [F(-1,100),F(0),F(1,100)]:
        # Graph p is [-1,1] at 0, constant on each side. For |x|<=lam,
        # its resolvent point is zero and output x/lam.
        lam=a*eps;old=F(0);P=x/lam
        assert -1<=P<=1 and x==old+lam*P
        anchor.append({'input':str(x),'old_point':'0','output':str(P)})
    return {'finite_step_graph_cases':graph_count,'exact_full_joint_cases':identity_count,'filled_anchor_graph':anchor}


def constant_checks():
    out=[]
    for a,lower,M,V in [(F(9,10),F(1,2),F(6),F(11,10)),(F(73,80),F(3,5),F(6),F(21,20)),(F(2,5),F(1,4),F(3),F(5,4))]:
        gamma=a*(1-a);b=gamma/4;R=max(1-lower,M-1)
        B=1+a*max(1-lower*lower,V*V-1)/2
        r0=min(F(1,4),gamma/(4*(4*a+a*a+1)))
        # Exact conservative near-region coefficient bounds.
        assert gamma-(F(7,2)*a+a*a)*r0>=3*gamma/4
        assert 1-a*r0/2>=3*gamma/4
        eps=min(F(1,1000),lower/(4*B));c=F(1,3)
        ce=c*(1-eps*B/lower)/(1+eps*c*a*V)
        Kc=a*V+B/lower
        assert 0<=ce<=c and c-ce<=eps*Kc
        delta=F(1,10000);t=2*delta*eps/b
        assert delta*eps*eps/t==b*eps/2
        out.append({'alpha':str(a),'a':str(lower),'M':str(M),'V':str(V),'gamma':str(gamma),'b':str(b),'near_radius':str(r0),'B_G':str(B),'epsilon':str(eps),'old_c':str(c),'repaired_c':str(ce),'c_repair_and_pullback':'passed'})
    return out


def source_bindings():
    verifier=Path(__file__).resolve()
    repository=verifier.parents[3]
    theory_relative='theory/continuum-regularization-gap.md'
    return {'path_base':'repository-root',
            'theory':theory_relative,
            'theory_sha256':hashlib.sha256((repository/theory_relative).read_bytes()).hexdigest(),
            'verifier':'verification/continuum-20261015/regularization/verify_resolvent_identities.py',
            'verifier_sha256':hashlib.sha256(verifier.read_bytes()).hexdigest()}


if __name__=='__main__':
    result={'source_bindings':source_bindings(),'status':'exact-coupled-resolvent-identities-passed','formal':formal_checks(),'finite_graphs':finite_graph_checks(),'constant_examples':constant_checks(),'scope':'algebra and graph checks; no new fixed endpoint or finite polynomial representation claim'}
    print(json.dumps(result,indent=2))
