"""Periodic cross-check from the original PDE; not an acceptance certificate."""
from pathlib import Path
import json
import numpy as np
from numpy.polynomial.legendre import Legendre
D=json.loads((Path(__file__).resolve().parent/'new_certificate.json').read_text())
signal=Legendre(np.array(D['signal']['coefficients'])/D['signal']['denominator'])
entropy=Legendre(np.array(D['entropy']['coefficients'])/D['entropy']['denominator'])
c=455700829/1e9
alpha=.753
for dim,N in [(1,4096),(2,384)]:
    grids=np.meshgrid(*([np.arange(N)*2*np.pi/N]*dim),indexing='ij')
    wave=np.sin(2*grids[0])+.15*np.cos(3*grids[0])
    if dim==2:wave=wave+.32*np.cos(grids[1])+.1*np.sin(grids[0]+grids[1])
    u=.391+1.32*(wave-wave.min())/(wave.max()-wave.min())
    freq=np.meshgrid(*([np.fft.fftfreq(N,1/N)]*dim),indexing='ij')
    k2=sum(k*k for k in freq)
    def B(f):return np.fft.ifftn(np.fft.fftn(f)/(1+k2)).real
    def lap(f):return np.fft.ifftn(-k2*np.fft.fftn(f)).real
    def grad(f,j):return np.fft.ifftn(1j*freq[j]*np.fft.fftn(f)).real
    v=B(u);gu=[grad(u,j) for j in range(dim)];gv=[grad(v,j) for j in range(dim)]
    divflux=sum(grad(u*gv[j],j) for j in range(dim))
    m=u.min();Qoriginal=B(u*u)+alpha*B(divflux)
    Ps=v*v*(1-alpha/2+signal(2*m/v-1))
    margin=(Qoriginal-Ps).min();assert margin>-1e-9
    hp=np.empty_like(u);hpp=np.empty_like(u);h=np.empty_like(u)
    mask=u<1;x=1-u[mask];y=x/(611/1000)
    AA=entropy(2*y-1);AP=2*entropy.deriv()(2*y-1);APP=4*entropy.deriv(2)(2*y-1)
    h[mask]=x*x*AA;hp[mask]=-x*(2*AA+y*AP);hpp[mask]=2*AA+4*y*AP+y*y*APP
    ss=u[~mask];h[~mask]=c*(ss-1-np.log(ss));hp[~mask]=c*(1-1/ss);hpp[~mask]=c/(ss*ss)
    H=u*hp-h;R=u*(u-1)*hp
    for lam in [1.,1e4]:
        ut=lap(u)-alpha*lam*divflux+lam*u*(1-u)
        direct=np.mean(hp*ut)
        identity=-np.mean(hpp*sum(a*a for a in gu))-lam*np.mean(R)+alpha*lam*np.mean(H*(u-v))
        rel=abs(direct-identity)/(1+abs(direct)+abs(identity))
        print(f'd={dim}, N={N}, lambda={lam:g}, identity relative error={rel:.3e}, minimum signal margin={margin:.5g}')
        assert rel<1e-3
