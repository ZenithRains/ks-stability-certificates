#!/usr/bin/env python3
"""Independent periodic Fourier checks of the new entropy calculation.
These numerical checks supplement, and do not replace, the analytic proof.
"""
import numpy as np
from scipy.special import eval_legendre
from numpy.polynomial.legendre import legval,legder
from certify_entropy import COEFFICIENT_NUMERATORS,DENOMINATOR

coef=np.array(COEFFICIENT_NUMERATORS,dtype=float)/DENOMINATOR
b=49/80
c=2*legval(-1,coef)

def entropy(u):
 h=np.empty_like(u);hp=np.empty_like(u);hpp=np.empty_like(u)
 low=u<=1
 x=1-u[low];y=x/b;w=2*y-1
 A=legval(w,coef);Ay=2*legval(w,legder(coef));Ayy=4*legval(w,legder(coef,2))
 h[low]=x*x*A;hp[low]=-x*(2*A+y*Ay)
 hpp[low]=2*A+4*y*Ay+y*y*Ayy
 s=u[~low]
 h[~low]=c*(s-1-np.log(s));hp[~low]=c*(1-1/s);hpp[~low]=c/(s*s)
 return h,hp,hpp

def run(dim,seed):
 rng=np.random.default_rng(seed)
 shape=(16384,) if dim==1 else (1024,1024)
 xx=np.meshgrid(*[2*np.pi*np.arange(n)/n for n in shape],indexing='ij')
 u=np.ones(shape)*1.10
 for _ in range(6):
  freq=rng.integers(1,7,size=dim);phase=rng.random()*2*np.pi
  u+=.10*np.cos(sum(k*x for k,x in zip(freq,xx))+phase)
 # All densities are above the certified floor and bounded independently of lambda.
 u=.388+(u-u.min())*1.7/(u.max()-u.min())
 assert u.min()>=31/80
 kk=np.meshgrid(*[np.fft.fftfreq(n,1/n) for n in shape],indexing='ij')
 k2=sum(k*k for k in kk)
 U=np.fft.fftn(u);v=np.fft.ifftn(U/(1+k2)).real
 du=[np.fft.ifftn(1j*k*U).real for k in kk]
 dv=[np.fft.ifftn(1j*k*U/(1+k2)).real for k in kk]
 lap=np.fft.ifftn(-k2*U).real
 div=sum(np.fft.ifftn(1j*k*np.fft.fftn(u*g)).real for k,g in zip(kk,dv))
 h,hp,hpp=entropy(u);q=u-1;z=v-1
 H=u*hp-h;R=u*q*hp
 maxrelative=0.
 for lam in [1.,100.,10000.]:
  ut=lap-.75*lam*div+lam*u*(1-u)
  direct=np.mean(hp*ut)
  identity=-np.mean(hpp*sum(g*g for g in du))-lam*np.mean(R)+.75*lam*np.mean(H*(q-z))
  rel=abs(direct-identity)/max(1,abs(direct),abs(identity))
  maxrelative=max(rel,maxrelative)
  assert direct<0
 # h is C^2 with a jump in its third derivative at 1; convergence is algebraic.
 assert maxrelative<1e-4,(dim,seed,maxrelative)
 pairing=np.mean(H*(q-z));bound=.25*np.mean((H+q)**2)
 assert pairing<=bound+1e-12
 print(f'PASS periodic crosscheck: d={dim}, seed={seed}, max_relative_identity_error={maxrelative:.3e}, scalar_margin={np.min(R-.751/4*(H+q)**2):.3e}')

if __name__=='__main__':
 for d,seed in [(1,12),(1,42),(2,5),(2,23)]:run(d,seed)
