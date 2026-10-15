"""Cosine Fourier--Galerkin check; numerical evidence, not a PDE proof."""
import numpy as np
from scipy.integrate import solve_ivp
import json

def simulate(J):
    a=.9;lam=100.;base=2.
    k=base*np.arange(-J,J+1);rr=1/(1+k*k)
    def rhs(t,c):
        z=np.r_[c[:0:-1],c]
        zz=np.convolve(z,z)[J:3*J+1]
        ch=np.convolve(z,k*rr*z)[J:3*J+1]
        out=(-k*k+lam)*z-lam*zz+a*lam*k*ch
        return out[J:]
    c=np.zeros(J+1);c[0]=.7;c[1]=.665/2
    times=np.array([0,.001,.002,.005,.01,.02,.05,.1,.2,.5,1.])
    sol=solve_ivp(rhs,(0,1),c,method='BDF',t_eval=times,rtol=2e-10,atol=2e-12)
    if not sol.success:raise RuntimeError(sol.message)
    x=np.arange(8192)*2*np.pi/8192
    records=[]
    for t,v in zip(sol.t,sol.y.T):
        U=v[0]+2*(v[1:,None]*np.cos(base*np.arange(1,J+1)[:,None]*x)).sum(axis=0)
        E=.5*(v[0]-1)**2+np.sum(v[1:]**2)
        records.append(dict(time=float(t),mean=float(v[0]),mode_2_cosine=float(2*v[1]),mode_4_cosine=float(2*v[2]),minimum=float(U.min()),maximum=float(U.max()),L2_energy=float(E),Linf_error=float(np.max(np.abs(U-1)))))
    return records

out={str(J):simulate(J) for J in (16,32,64)}
print(json.dumps(out['64'],indent=2))
for J in ('16','32'):
    error=max(abs(a[f]-b[f]) for a,b in zip(out[J],out['64']) for f in ('mean','mode_2_cosine','mode_4_cosine','L2_energy'))
    print('max recorded resolution difference',J,'versus64',error)
with open('/mnt/data/ks_fourier_research/simulation_results.json','w') as f:json.dump(out,f,indent=2)
