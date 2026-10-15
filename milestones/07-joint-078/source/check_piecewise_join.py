"""Split-quadrature check across the C^2 entropy join (diagnostic only)."""
from independent_crosscheck import hparts
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
u=lambda x:1.02+.31*np.cos(3*x)+.09*np.sin(5*x)
grid=np.linspace(0,2*np.pi,1001);points=[0.]
for l,r in zip(grid,grid[1:]):
 if (u(l)-1)*(u(r)-1)<0:points.append(brentq(lambda x:u(x)-1,l,r,xtol=1e-14))
points.append(2*np.pi)
for lam in [1.,37.,10000.]:
 def integrand(x,side):
  s=u(x);du=-.93*np.sin(3*x)+.45*np.cos(5*x);ddu=-2.79*np.cos(3*x)-2.25*np.sin(5*x)
  v=1.02+.031*np.cos(3*x)+(.09/26)*np.sin(5*x);dv=-.093*np.sin(3*x)+(.45/26)*np.cos(5*x)
  h,hp,hpp=[float(z[0]) for z in hparts(np.array([s]))];H=s*hp-h;R=s*(s-1)*hp
  phi=np.exp(.04*np.cos(x));dp=-.04*np.sin(x)*phi;ddp=(-.04*np.cos(x)+.0016*np.sin(x)**2)*phi
  ut=ddu-.78*lam*(du*dv+s*(v-s))+lam*s*(1-s)
  lhs=phi*hp*ut;rhs=-phi*hpp*du*du-lam*phi*R+.78*lam*phi*H*(s-v)+ddp*h+.78*lam*h*dp*dv
  return lhs if side==0 else rhs
 vals=[]
 for side in [0,1]:
  vals.append(sum(quad(lambda x:integrand(x,side),l,r,epsabs=2e-11,epsrel=2e-11,limit=150)[0] for l,r in zip(points,points[1:]))/(2*np.pi))
 err=abs(vals[0]-vals[1])/max(1,abs(vals[0]),abs(vals[1]));print('lambda',lam,'relative error',err,'pieces',len(points)-1)
 assert err<2e-10
print('PIECEWISE JOIN CHECK PASSED')
