#!/usr/bin/env python3
"""Exact Fraction checks accompanying CONTINUUM-THEORY.md.

Checks algebra and mass-preserving approximation identities. It is not a
coefficient acceptance checker and does not prove a relaxation gap vanishes.
"""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


def add(p,q):
    out=[F(0)]*max(len(p),len(q))
    for i,x in enumerate(p):out[i]+=x
    for i,x in enumerate(q):out[i]+=x
    return out


def scale(p,c):return [c*x for x in p]


def mul(p,q):
    out=[F(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):out[i+j]+=x*y
    return out


def integral(p,L,U):return sum(x*(U**(i+1)-L**(i+1))/F(i+1) for i,x in enumerate(p))


def exact_kernel_checks():
    alpha=F(9,10);a=F(1,3);M=F(5);V=F(6,5);c=F(2,7)
    k=[F(3,4),F(1,5)];m=[F(2,9),F(1,7)]
    count=0
    for s in [a,F(3,4),F(1),F(5,4),M]:
        p=integral(k,1,s);H=integral(mul([F(0),F(1)],k),1,s)
        h=integral(mul([s,F(-1)],k),1,s)
        assert H==s*p-h
        for r in [a,F(7,8),F(1),V]:
            G=c*alpha*(r*r-1)/2+integral(m,1,r)
            D=s*(s-1)*p-(alpha*(s*p-h)+G)*(s-r)+c*s*(s-1)*(r-1)
            Ak=integral(mul([s*(s-1),-alpha*(s-r)],k),1,s)
            Bm=-(s-r)*integral(m,1,r)
            C=s*(s-1)*(r-1)-alpha*(r*r-1)*(s-r)/2
            assert D==Ak+Bm+c*C
            count+=1
    return count


def chart_checks():
    alpha=F(9,10);c=F(2,7);count=0
    for Q in [F(-2,3),F(4)]:
        for Z in [F(-2,3),F(1,5)]:
            # Curvature is affine on each side, with nonmatching endpoint values.
            k0=F(4,5) if Q<0 else F(6,5);kb=F(1,20)
            m0=F(3,5) if Z<0 else F(7,5);mb=F(1,30)
            for chart in [0,1]:
                for theta in [F(0),F(1,3),F(1)]:
                    x=Q if chart==0 else Q*theta;y=Z*theta if chart==0 else Z
                    den=x*x+y*y
                    quad=((1-alpha)*k0*x*x+(alpha*k0-m0+(1-alpha)*c)*x*y+(m0+alpha*c)*y*y)/den
                    for rho in [F(0),F(1,7),F(1)]:
                        q=rho*x;z=rho*y
                        K0=k0+kb*q/2;K1=k0/2+kb*q/3;M0=m0+mb*z/2
                        expr=(((1+rho*x)*x*x-alpha*x*(x-y))*K0-alpha*rho*x*x*(x-y)*K1-y*(x-y)*M0+c*((1+rho*x)*x*y-alpha*y*(1+rho*y/2)*(x-y)))/den
                        if rho==0:assert expr==quad
                        else:
                            s=1+q;r=1+z;p=k0*q+kb*q*q/2;h=k0*q*q/2+kb*q**3/6
                            G=c*alpha*(r*r-1)/2+m0*z+mb*z*z/2
                            D=s*q*p-(alpha*(s*p-h)+G)*(s-r)+c*s*q*z
                            assert expr==D/(q*q+z*z)
                        count+=1
    return count


def center_mass_checks():
    count=0
    for length in [F(2,3),F(4),F(1,5)]:
        polynomial=[F(1,3),F(1,5),F(1,40)]
        for n in [1,2,3,8]:
            width=length/n
            av=[integral(polynomial,i*width,(i+1)*width)/width for i in range(n)]
            center_interpolant=width*av[0]/2+width*av[-1]/2
            center_interpolant+=sum(width*(x+y)/2 for x,y in zip(av[:-1],av[1:]))
            original=integral(polynomial,F(0),length)
            assert center_interpolant==width*sum(av)==original
            count+=1
    return count


def atom_discontinuity():
    alpha=F(9,10);s=F(5,4);r=F(3,4)
    values=[]
    for n in [10,100,1000]:
        eps=F(1,n)
        left_p=F(1);left_h=eps/2;left_H=s*left_p-left_h
        right_p=right_h=right_H=F(0)
        Dl=s*(s-1)*left_p-alpha*left_H*(s-r)
        Dr=s*(s-1)*right_p-alpha*right_H*(s-r)
        limiting_jump=s*((s-1)-alpha*(s-r))
        assert Dl-Dr==limiting_jump+alpha*eps*(s-r)/2
        values.append({'n':n,'left_joint':str(Dl),'right_joint':str(Dr)})
    return {'limiting_jump':str(limiting_jump),'approximants':values}


def singular_example():
    same=[F(5),F(9),F(-5),F(1)]
    opposite=[F(5),F(-9),F(5),F(1)]
    same_sos=add(mul([F(0),F(1)],add(mul([F(-5,2),F(1)],[F(-5,2),F(1)]),[F(11,4)])),[F(5)])
    opp_sos=add([F(0),F(0),F(0),F(1)],add(scale(mul([F(-9,10),F(1)],[F(-9,10),F(1)]),F(5)),[F(19,20)]))
    assert same==same_sos and opposite==opp_sos
    # u<=5: P_same>=5>(u^3+1)/32. u>=5:
    # u(u-5/2)^2>=u^3/4, so the same lower bound follows.
    assert F(5)>F(5**3+1,32)
    eps=F(1,1024);sqrt_eps=F(1,32)
    assert F(8,5)*eps==F(1,640)
    mass=3*sqrt_eps
    assert mass==F(3,32) and F(1,640)/mass==F(1,60)
    return {'alpha':'9/10','local_box_a':str(1-eps),'local_box_M_and_V':str(1+eps),'unnormalized_delta':'1/640','global_mass':str(mass),'normalized_delta_lower_bound':'1/60','curvature_and_m':'integrable inverse-square-root singularities','scope':'local regularity example; no general-data endpoint and no relaxation-gap claim'}


def source_bindings():
    verifier=Path(__file__).resolve()
    repository=verifier.parents[3]
    theory_relative='theory/continuum-entropy-optimization.md'
    theory=repository/theory_relative
    return {'path_base':'repository-root',
            'theory':theory_relative,
            'theory_sha256':hashlib.sha256(theory.read_bytes()).hexdigest(),
            'verifier':'verification/continuum-20261015/continuum/verify_continuum_identities.py',
            'verifier_sha256':hashlib.sha256(verifier.read_bytes()).hexdigest()}


if __name__=='__main__':
    print(json.dumps({'source_bindings':source_bindings(),'status':'exact-continuum-identities-passed','kernel_cases':exact_kernel_checks(),'chart_cases':chart_checks(),'mass_preserving_interpolant_cases':center_mass_checks(),'atom_discontinuity':atom_discontinuity(),'singular_regularization_example':singular_example()},indent=2))
