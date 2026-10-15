"""Numerical localization of the two-scalar closure endpoint.

These decimals are exploratory approximations. Accepted theorem and exclusion
statements are verified separately by exact rational certificates.
Requires scipy and numpy.
"""
from __future__ import annotations
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def signal_floor(alpha: float) -> float:
    beta=1-alpha
    xi=(np.sqrt(1+2*alpha/beta)-1)/2
    def logT(z):
        return -xi/(2*xi+1)*np.log1p(-z/xi)-(xi+1)/(2*xi+1)*np.log1p(z/(xi+1))
    def residual(z):return logT(z)+np.log1p(-z*z)
    z=brentq(residual,xi*1e-4,xi*(1-1e-14),xtol=2e-14)
    return (1-z*z)/(1-beta*z*z)

def entropy_floor(gamma: float) -> float:
    c=(1-np.sqrt(1-gamma))/(1+np.sqrt(1-gamma))
    x0=1e-8
    def f(x,p):
        disc=1-gamma*(1+p[0]/x)
        return [x*(1-np.sqrt(max(disc,0.0)))**2/(gamma*(1-x))]
    def event(x,p):return 1-gamma*(1+p[0]/x)
    event.terminal=True;event.direction=-1
    sol=solve_ivp(f,(x0,1-1e-10),[c*x0*x0/2],events=event,
                  rtol=5e-12,atol=1e-15,max_step=2e-4)
    if len(sol.t_events[0])!=1:raise RuntimeError('entropy event was not located')
    return 1-sol.t_events[0][0]

if __name__=='__main__':
    root=brentq(lambda a:signal_floor(a)-entropy_floor(a),.753,.7533,xtol=2e-11)
    for a in [.75,.753,root,.7533]:
        print(f'alpha={a:.13f}; signal floor={signal_floor(a):.12f}; entropy floor={entropy_floor(a):.12f}')
    print(f'Exploratory crossing alpha ~= {root:.12f}; reciprocal ~= {1/root:.12f}')
    print('Use exact certificates for alpha<=753/1000 and for the method obstruction at alpha=7533/10000.')
