#!/usr/bin/env python3
"""Independent checks for the all-dimensional Keller--Segel stabilization note.

Run: python verify.py
Dependencies: sympy, mpmath, numpy (versions printed).
Checks: symbolic square expansion, Fourier differentiation (1D and 2D),
exact rational brackets for the endpoint, and rational 7/5 bound.
The script checks identities/constants; it is not a PDE existence proof.
"""
from fractions import Fraction as F
from math import isqrt
import sys
import sympy as sp
import mpmath as mp
import numpy as np

print('PYTHON',sys.version.split()[0], 'SymPy',sp.__version__, 'mpmath',mp.__version__, 'NumPy',np.__version__)

a,r,U2,V2,UV,g,Bg,H2=sp.symbols('a r U2 V2 UV g Bg H2',real=True)
beta=1-a
Bv2=sp.symbols('Bv2',real=True)
# U2 denotes B(u^2), UV denotes B(uv), Bv2 denotes B(v^2).
orig=beta*U2 + a*(V2+Bv2)/2 + a*g/2+3*a*Bg/2+a*H2
kap=a/2+beta*r
family=(kap*V2+beta*(U2-2*r*UV+r*r*Bv2)
        +(a/2-beta*r*(r-1))*Bv2
        +(3*a/2+2*beta*r)*Bg+a*g/2+a*H2)
identity=sp.factor((family-orig).subs(UV,(V2+Bv2)/2+Bg))
assert identity==0,identity
root_r=(1+sp.sqrt(1+2*a/(1-a)))/2
root_kap=(1+sp.sqrt(1-a*a))/2
assert sp.simplify((beta*r*(r-1)-a/2).subs(r,root_r))==0
assert sp.simplify((2*kap.subs(r,root_r)-1)**2-(1-a*a))==0
print('PASS symbolic all-parameter square decomposition and kappa')

# Independent Fourier check for 1D and 2D. Each frequency uses the multiplier (1+|k|^2)^{-1}.
def fft_check(dim):
    n=64
    rng=np.random.default_rng(20261014+dim)
    shape=(n,)*dim
    k=np.meshgrid(*[np.fft.fftfreq(n)*n for _ in range(dim)],indexing='ij')
    k2=sum(z*z for z in k)
    def B(x):return np.fft.ifftn(np.fft.fftn(x)/(1+k2)).real
    def deriv(x, axes):
        multiplier=1j*k[axes[0]]
        for j in axes[1:]:multiplier=multiplier*1j*k[j]
        return np.fft.ifftn(np.fft.fftn(x)*multiplier).real
    v=np.ones(shape)
    for j in range(dim):
        v+=.013*np.cos(2*np.pi*np.arange(n).reshape(tuple(n if z==j else 1 for z in range(dim)))/n*(j+1))
    for j in range(dim):
        v+=.006*np.sin(2*np.pi*np.arange(n).reshape(tuple(n if z==j else 1 for z in range(dim)))/n*2)
    lap_v=sum(deriv(v,(i,i)) for i in range(dim))
    u=v-lap_v
    grads=[deriv(v,(i,)) for i in range(dim)]
    grad_sq=sum(g*g for g in grads)
    hess_sq=sum(deriv(v,(i,j))**2 for i in range(dim) for j in range(dim))
    alpha=.71;la=3.7
    kk=(1+np.sqrt(1-alpha**2))/2
    rr=(1+np.sqrt(1+2*alpha/(1-alpha)))/2
    Q=(1-alpha)*B(u*u)+alpha/2*(v*v+B(v*v))+alpha/2*grad_sq+3*alpha/2*B(grad_sq)+alpha*B(hess_sq)
    Qsq=(kk*v*v+(1-alpha)*B((u-rr*v)**2)+(2*kk+alpha/2)*B(grad_sq)+alpha/2*grad_sq+alpha*B(hess_sq))
    err1=np.max(np.abs(Q-Qsq))
    # PDE way: v_t = B[u_t], with u_t = Delta u - a*lambda div(u grad v) + lambda u(1-u).
    lap_u=sum(deriv(u,(i,i)) for i in range(dim))
    divu=sum(deriv(u*grads[i],(i,)) for i in range(dim))
    ut=lap_u-alpha*la*divu+la*u*(1-u)
    vt=B(ut)
    vt2=lap_v+la*v-la*Q
    err2=np.max(np.abs(vt-vt2))
    assert err1<1.e-8,(dim,err1)
    assert err2<1.e-8,(dim,err2)
    print(f'PASS {dim}D Fourier Q vs squares: {err1:.3g}; B(u_t) vs signal equation: {err2:.3g}')
for dim in (1,2):fft_check(dim)

# Certified rational enclosure of the unique root. Positive F(a) means a is below the root.
def sqrt_bounds(q, decimal_digits=35):
    scale=10**decimal_digits
    floor=isqrt(q.numerator*scale*scale//q.denominator)
    return F(floor,scale),F(floor+1,scale)
def theta_bounds(l,N=55):
    # l is rational in (0,1), log(1/l)=2*atanh((1-l)/(1+l)).
    z=(1-l)/(1+l)
    s=sum((z**(2*j+1))/F(2*j+1) for j in range(N))
    lo=2*s
    hi=lo+2*z**(2*N+1)/(F(2*N+1)*(1-z*z))
    m=l/(1-l)
    return m*lo,m*hi

def comparison_bounds(alpha):
    s0,s1=sqrt_bounds(1-alpha*alpha)
    k0=(1+s0)/2;k1=(1+s1)/2
    # L increases as kappa increases.
    L0=(1-alpha/k0)/(1-alpha)
    L1=(1-alpha/k1)/(1-alpha)
    assert 0<L0<L1<1
    t0,_=theta_bounds(L0)
    _,t1=theta_bounds(L1)
    return t0-alpha,t1-alpha

alow=F(719996866730983,10**15)
ahigh=F(719996866730985,10**15)
ll,lh=comparison_bounds(alow)
hl,hh=comparison_bounds(ahigh)
assert ll>0 and hh<0
print('PASS certified endpoint bracket:')
print('   lower:',float(alow),'F(lower) in',float(ll),float(lh))
print('   upper:',float(ahigh),'F(upper) in',float(hl),float(hh))
mp.mp.dps=65
k=lambda a:(1+mp.sqrt(1-a*a))/2
L=lambda a:(1-a/k(a))/(1-a)
th=lambda s:s*mp.log(s)/(s-1)
root=mp.findroot(lambda a:th(L(a))-a,(mp.mpf('.719'),mp.mpf('.721')))
print('alpha*=',mp.nstr(root,45))
print('1/alpha*=',mp.nstr(1/root,45))

# Fully rational clean corollary, using sqrt(6) > 259/106.
assert F(6)>F(259,106)**2
assert F(755,1029)>F(5,7)
assert F(5,7)<alow
print('PASS exact rational mu >= 7 chi / 5 corollary')
