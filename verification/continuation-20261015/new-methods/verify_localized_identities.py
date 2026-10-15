#!/usr/bin/env python3
"""Exact finite-Fourier checks of localized identities and the floor shift.

All coefficients and Fourier multipliers use fractions.Fraction. These checks
verify calculus identities; they do not certify a new stabilization endpoint.
"""
from fractions import Fraction as Q
from itertools import product
import json
from verify_bochner_identity import add,scale,mul,dotgrad,lap,hessian_square,compose,avg


def B(p):return {k:v/(1+sum(i*i for i in k)) for k,v in p.items()}


def hess_flux(phi,v):
    out={}
    for k,a in phi.items():
        for l,b in v.items():
            for m,c in v.items():
                key=tuple(x+y+z for x,y,z in zip(k,l,m))
                coefficient=sum(x*y for x,y in zip(k,l))*sum(x*y for x,y in zip(l,m))*a*b*c
                out[key]=out.get(key,Q(0))+coefficient
    return {k:v for k,v in out.items() if v}


def localized(d):
    zero=(0,)*d;one={zero:Q(1)};v=dict(one);phi=dict(one)
    for j in range(d):
        for sign in [-1,1]:
            k=[0]*d;k[j]=sign
            v[tuple(k)]=Q(1,64*(j+1));phi[tuple(k)]=Q(1,32*(j+1))
    u=add(v,scale(lap(v),-1));q=add(u,scale(one,-1));z=add(v,scale(one,-1))
    outputs=[]
    for coeffs in [[Q(-1,2),Q(1)],[Q(2),Q(0),Q(-1,4)]]:
        F=compose(coeffs,v,d);Fp=compose([i*a for i,a in enumerate(coeffs) if i],v,d)
        Fpp=compose([i*(i-1)*a for i,a in enumerate(coeffs) if i>=2],v,d)
        g2=dotgrad(v,v);Del=lap(v)
        left=avg(mul(mul(phi,F),dotgrad(u,v)),d)
        main=avg(mul(phi,add(mul(F,g2),scale(mul(F,mul(Del,Del)),Q(1,3)),scale(mul(F,hessian_square(v,d)),Q(2,3)),scale(mul(Fpp,mul(g2,g2)),Q(-1,3)))),d)
        flux=avg(add(scale(mul(mul(F,Del),dotgrad(phi,v)),Q(1,3)),scale(mul(F,hess_flux(phi,v)),Q(2,3)),scale(mul(mul(Fp,g2),dotgrad(phi,v)),Q(-1,3))),d)
        assert left==main+flux,(d,coeffs,left,main,flux)
        outputs.append({'F_power_coefficients':list(map(str,coeffs)),'weighted_left':str(left),'weighted_main':str(main),'weighted_flux':str(flux)})
    w=add(B(mul(phi,q)),scale(mul(phi,z),-1));psi=add(mul(phi,z),scale(w,Q(1,2)))
    diffusion_left=avg(mul(psi,lap(q)),d)
    diffusion_right=avg(add(mul(mul(phi,q),add(z,scale(q,-1))),mul(q,dotgrad(phi,z)),scale(mul(mul(q,z),lap(phi)),Q(1,2)),scale(mul(q,w),Q(1,2))),d)
    assert diffusion_left==diffusion_right
    return {'dimension':d,'weighted_bochner':outputs,'potential_diffusion_left':str(diffusion_left),'potential_diffusion_right':str(diffusion_right)}


def signal_Q(u,v,alpha,d):
    return add(scale(B(mul(u,u)),1-alpha),scale(add(mul(v,v),B(mul(v,v))),alpha/2),scale(dotgrad(v,v),alpha/2),scale(B(dotgrad(v,v)),3*alpha/2),scale(B(hessian_square(v,d)),alpha))


def shift():
    d=1;zero=(0,);alpha=Q(17,20);m=Q(2,5);eps=Q(1,8);k=2
    w={zero:eps,(k,):eps/2,(-k,):eps/2};z=B(w)
    u=add(w,{zero:m});v=add(z,{zero:m})
    difference=add(signal_Q(u,v,alpha,d),scale(signal_Q(w,z,alpha,d),-1))
    expected=add(scale(z,m*(2-alpha)),scale(B(z),m*alpha),{zero:m*m})
    assert difference==expected
    missing=add(difference,scale(z,-2*m),{zero:-m*m})
    value_at_zero=sum(missing.values());formula=-alpha*m*eps*k*k/(1+k*k)**2
    assert value_at_zero==formula<0
    return {'alpha':str(alpha),'floor':str(m),'epsilon':str(eps),'wavenumber':k,'full_shift_identity':'passed','actual_cross_minus_2mz_at_zero':str(value_at_zero)}


if __name__=='__main__':
    print(json.dumps({'status':'exact-localized-and-shift-identities-passed','localized':[localized(d) for d in [2,3]],'floor_shift':shift()},indent=2))
