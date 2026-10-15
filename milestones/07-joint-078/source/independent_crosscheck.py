"""Independent Fourier/chain-rule checks of the new entropy identities.
This floating-point diagnostic is separate from the exact acceptance proof.
"""
from pathlib import Path
import json,numpy as np
from numpy.polynomial.legendre import legval,legder
P=Path(__file__).resolve().parent
D=json.loads((P/'joint_coefficients.json').read_text());a=.183;V=1.231;M=4.6;alpha=.78
cl=np.array(D['lo'],float)/D['denominator'];ch=np.array(D['hi'],float)/D['denominator'];cg=np.array(D['G'],float)/D['denominator']
def hparts(s):
 q=s-1;h=np.zeros_like(s);hp=h.copy();hpp=h.copy()
 for ix,c,sg,L in [(s<1,cl,-1,1-a),(s>=1,ch,1,M-1)]:
  qq=q[ix];z=2*sg*qq/L-1;A=legval(z,c);Ad=2*sg/L*legval(z,legder(c));Add=4/L**2*legval(z,legder(c,2))
  h[ix]=qq*qq*A;hp[ix]=2*qq*A+qq*qq*Ad;hpp[ix]=2*A+4*qq*Ad+qq*qq*Add
 return h,hp,hpp

def crosscheck(dim,N,above):
 xx=[np.arange(N)*2*np.pi/N for _ in range(dim)];X=np.meshgrid(*xx,indexing='ij')
 u=(1.10 if above else .8)+.045*np.cos(3*X[0])+.025*np.sin(5*X[0])
 if dim==2:u=u+.015*np.cos(2*X[1])+.007*np.cos(3*X[0]+4*X[1])
 kk=[np.fft.fftfreq(N,1/N) for _ in range(dim)];K=np.meshgrid(*kk,indexing='ij');k2=sum(z*z for z in K)
 U=np.fft.fftn(u);vv=U/(1+k2);v=np.fft.ifftn(vv).real
 gu=[np.fft.ifftn(1j*k*U).real for k in K];gv=[np.fft.ifftn(1j*k*vv).real for k in K];lap=np.fft.ifftn(-k2*U).real
 h,hp,hpp=hparts(u);H=u*hp-h;R=u*(u-1)*hp
 t=2*(v-a)/(V-a)-1;G=(v-1)*legval(t,cg);Gp=legval(t,cg)+(v-1)*legval(t,legder(cg))*2/(V-a)
 gu2=sum(z*z for z in gu);gv2=sum(z*z for z in gv);dot=sum(s*t for s,t in zip(gu,gv))
 # A smooth periodic weight makes all local signs independently testable.
 f=.04*np.cos(X[0]);df=[-.04*np.sin(X[0])]+[np.zeros_like(u) for _ in range(dim-1)];lapf=-.04*np.cos(X[0]);phi=np.exp(f);dphi=[phi*z for z in df];lapphi=phi*(lapf+sum(z*z for z in df));dpv=sum(s*t for s,t in zip(dphi,gv))
 errE=abs(np.mean(phi*G*(u-v))-np.mean(phi*Gp*gv2+G*dpv))
 assert errE<2e-10,(dim,N,errE)
 assert u.min()>a and u.max()<M and v.min()>a and v.max()<V
 normalized=(R-(alpha*H+G)*(u-v))/((u-1)**2+(v-1)**2)
 print(f'd={dim}, N={N}, above={above}: elliptic identity error={errE:.3e}; sampled joint minimum={normalized.min():.6g}')
 for lam in [1.,37.,10000.]:
  ut=lap-alpha*lam*(dot+u*(v-u))+lam*u*(1-u)
  lhs=np.mean(phi*hp*ut)
  rhs=np.mean(-phi*hpp*gu2-lam*phi*R+alpha*lam*phi*H*(u-v)+lapphi*h+alpha*lam*h*dpv)
  err=abs(lhs-rhs)/max(1.,abs(lhs),abs(rhs));print(f' lambda={lam:g}: weighted entropy relative error={err:.3e}; derivative={lhs:.8g}')
  assert err<3e-7,(dim,N,lam,err)
if __name__=='__main__':
 crosscheck(1,512,False);crosscheck(1,512,True);crosscheck(2,256,False);crosscheck(2,256,True)
 print('ALL INDEPENDENT IDENTITY CHECKS PASSED')
