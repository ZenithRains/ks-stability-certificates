#!/usr/bin/env python3
"""Checks accompanying analytic proofs.

Symbolic identities are checked exactly. Quadrature/Fourier calculations are
floating-point diagnostics; they are not interval certificates or PDE proofs.
Dependencies: numpy, scipy, sympy, mpmath.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.integrate import quad
from scipy.special import j1

ROOT=Path(__file__).resolve().parent

def exact_checks():
    m,V,lam=sp.symbols('m V lambda',positive=True)
    r=1/m-1
    mdot=lam*(m-m*m-V)
    assert sp.simplify(sp.diff(r,m)*mdot+lam*r-lam*V/m**2)==0
    print('PASS exact reciprocal-mean identity')
    q,z,alpha=sp.symbols('q z alpha',real=True)
    beta=1-alpha
    # Expand the reaction term after transporting the linear chemotactic part.
    assert sp.expand((1+q)*(1-(1+q)) + alpha*(q-z) - (-beta*q-alpha*z-q*q))==0
    print('PASS exact normalized linear/nonlinear split')
    u,v,p,W=sp.symbols('u v p W',positive=True)
    # First variations of the Jensen gap under the logistic vector field.
    raw=-u**(-p-1)*lam*u*(1-u)+v**(-p-1)*lam*(v-v*v-W)
    target=-lam*(u**(-p)-v**(-p))-lam*v**(-p-1)*W-lam*(v**(1-p)-u**(1-p))
    assert sp.simplify(raw-target)==0
    print('PASS exact reciprocal-power reaction identity')
    t,d=sp.symbols('t d',positive=True)
    # At the polynomial level the logistic secant is <=1 for positive values.
    assert sp.expand(u*(1-u)-m*(1-m)-(u-m)*(1-u-m))==0
    print('PASS exact logistic secant identity for variance estimate')
    alpha,z=sp.symbols('alpha z',real=True)
    assert sp.expand((1-2*(1-alpha)*u-alpha*v+alpha*u) - (1-2*(1-alpha)*u+alpha*(u-v)))==0
    print('PASS exact cancellation in the amplitude-independent gradient bound')

def semigroup_diagnostics():
    worst=0.
    for theta in [.01,.3,2.,10.]:
      for s in [0.,.2,1.,8.]:
        def fun(r):
          if r==0:return theta
          return np.exp(-(1+s)*r)*np.sqrt(theta/r)*j1(2*np.sqrt(theta*r))
        integral,error=quad(fun,0,np.inf,epsabs=2e-12,epsrel=2e-12,limit=250)
        defect=abs((1-integral)-np.exp(-theta/(1+s)))
        worst=max(worst,defect)
        assert defect<2e-10
    print(f'DIAGNOSTIC Bessel multiplier representation: max error {worst:.3e}')

def jensen_diagnostics(dim):
    n=512 if dim==1 else 64
    yy=np.meshgrid(*([2*np.pi*np.arange(n)/n]*dim),indexing='ij')
    kk=np.meshgrid(*([np.fft.fftfreq(n,1/n)]*dim),indexing='ij')
    k2=sum(k*k for k in kk)
    def B(f):return np.fft.ifftn(np.fft.fftn(f)/(1+k2)).real
    def grad(f):return [np.fft.ifftn(1j*k*np.fft.fftn(f)).real for k in kk]
    def lap(f):return np.fft.ifftn(-k2*np.fft.fftn(f)).real
    def div(fs):return sum(np.fft.ifftn(1j*k*np.fft.fftn(f)).real for k,f in zip(kk,fs))
    u=1.2+.24*np.cos(yy[0])+.09*np.sin(2*yy[0])
    if dim==2:u=u+.13*np.cos(yy[1])+.035*np.sin(yy[0]+yy[1])
    v=B(u);gu=grad(u);gv=grad(v);W=B(u*u)-v*v
    lam=2.7;alpha=.93
    worst=0.
    for p in [0.,.25,1.]:
      gap=np.mean(np.log(v/u)) if p==0 else np.mean(u**(-p)-v**(-p))/p
      lhs_var=lambda ut:np.mean(-u**(-p-1)*ut+v**(-p-1)*B(ut))
      Iu=sum(np.mean(u**(-p-2)*g*g) for g in gu)
      Iv=sum(np.mean(v**(-p-2)*g*g) for g in gv)
      diffusion=-(p+1)*(Iu-Iv)
      reaction=-lam*np.mean(W/v) if p==0 else -p*lam*gap-lam*np.mean(v**(-p-1)*W)-lam*np.mean(v**(1-p)-u**(1-p))
      taxis=(p+1)*sum(np.mean(u**(-p-1)*a*b-u*b*B(v**(-p-2)*b)) for a,b in zip(gu,gv))
      tests=[(lhs_var(lap(u)),diffusion),
             (lhs_var(lam*u*(1-u)),reaction),
             (lhs_var(-alpha*lam*div([u*g for g in gv])),alpha*lam*taxis)]
      for lhs,rhs in tests:
        defect=abs(lhs-rhs);worst=max(worst,defect)
        assert defect<2e-10
      phi=lambda a: -np.log(a) if p==0 else a**(-p)/p
      D=phi(u)-phi(v)+v**(-p-1)*(u-v)
      defect=abs(gap-(np.mean(D)+(p+1)*Iv));worst=max(worst,defect)
      assert defect<2e-10
    print(f'DIAGNOSTIC {dim}D Jensen reaction/heat/taxis and elliptic identities: max error {worst:.3e}')

def entry_constants():
    mp.mp.dps=70
    rows=[]
    for dim,aa,ll,mmin,mmax in [(1,'.9','1','.1','3'),(4,'.95','10','.02','8'),(6,'.99','100','1/100','20')]:
      a=mp.mpf(aa);lam=mp.mpf(ll);lo=mp.mpf(mmin) if '/' not in mmin else mp.mpf(1)/100;hi=mp.mpf(mmax)
      beta=1-a;cd=mp.gamma(mp.mpf(dim+1)/2)/mp.gamma(mp.mpf(dim)/2);Cd=mp.sqrt(mp.pi)*cd
      om=beta/2;b0=mp.sqrt(mp.pi*a);A=a*Cd*cd*mp.sqrt(lam);C0=1+b0/mp.sqrt(beta)
      K=(1+A*b0)/om+b0*mp.sqrt(mp.pi)/(2*om**mp.mpf('1.5'))+A*mp.sqrt(mp.pi)/mp.sqrt(om)
      rho=min(mp.mpf(1)/8,1/(8*C0*K));e=rho/8;bm=1-e;bp=1+e;M=max(hi,1/beta)
      Dm=max(bm/lo-1,0);Dp=max(1-bp/hi,0)
      T=max(mp.mpf(1),mp.log(1+2*bm*Dm/e)/bm,mp.log(2*bp/e)/bp)
      ymin=bm/(1+Dm*mp.exp(-bm*T));ymax=bp/(1-Dp*mp.exp(-bp*T))
      assert ymin>=1-2*e and ymax<=1+2*e
      logL=mp.log(e/(2*a*Cd))-(1+2*e)*T
      row={'dimension':dim,'alpha':aa,'lambda':ll,'m0':mmin,'M0':mmax,
           'rho':mp.nstr(rho,20),'reaction_time_T':mp.nstr(T,20),
           'log10_Lstar':mp.nstr(logL/mp.log(10),20),
           'short_period_k_threshold':mp.nstr(mp.sqrt(lam*(1+a*M)),20)}
      rows.append(row)
    (ROOT/'example_constants.json').write_text(json.dumps(rows,indent=2))
    print('DIAGNOSTIC entry comparisons checked on three parameter sets')
    print('The conservative Lstar can be extremely small; the examples report log10(Lstar).')

if __name__=='__main__':
    exact_checks();semigroup_diagnostics();jensen_diagnostics(1);jensen_diagnostics(2);entry_constants()
    print('CHECKS COMPLETED: analytic proofs, exact algebra, and numerical diagnostics are distinct.')
