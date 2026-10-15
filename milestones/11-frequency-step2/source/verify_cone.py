"""Rigorous dyadic enclosure for failure of U >= a K U cone invariance.
Pure standard library. All quantities used to certify signs are rational.
Domain R/(2*pi Z).  h=(3/50 + 53/1000*cos x)*(1-cos(x/2)^(2*N))^2.
V=(3/50-d_xx)^(-1)h, U=h+(47/50)V.  h(0)=h'(0)=h''(0)=0.
"""
from fractions import Fraction as F
from math import comb
from collections import defaultdict
from pathlib import Path
import json

def add(x,y):
 z=defaultdict(F);z.update(x)
 for k,v in y.items():z[k]+=v
 return dict(z)
def conv(x,y):
 z=defaultdict(F)
 for k,v in x.items():
  for l,w in y.items():z[k+l]+=v*w
 return dict(z)
def scale(x,s):return {k:s*v for k,v in x.items()}
def intconv(x,y):
 out=[0]*(len(x)+len(y)-1)
 for i,a in enumerate(x):
  if a:
   for j,b in enumerate(y):
    if b:out[i+j]+=a*b
 return out

def run(N=80,bits=80):
 alpha=F(9,10);beta=1-alpha;a=F(47,50);c=1-a
 def P(n):return {k:F(comb(2*n,n+k),4**n) for k in range(-n,n+1)}
 z=add({0:F(1)},add(scale(P(N),-2),P(2*N)))
 hb={0:F(3,50),1:F(53,2000),-1:F(53,2000)}
 h=conv(hb,z);d=max(h)
 v={k:val/(c+k*k) for k,val in h.items()};u=add(h,scale(v,a))
 assert sum(h.values())==0 and sum(k*k*val for k,val in h.items())==0
 assert all(h[k]==h[-k] for k in h)
 D=2**bits
 def floor_scaled(x):return (x.numerator*D)//x.denominator
 ui=[floor_scaled(u.get(k,F(0))) for k in range(-d,d+1)]
 vi=[floor_scaled(v.get(k,F(0))) for k in range(-d,d+1)]
 ug=[k*z for k,z in zip(range(-d,d+1),ui)]
 vg=[k*z for k,z in zip(range(-d,d+1),vi)]
 u2=intconv(ui,ui);uv=intconv(ui,vi);gg=intconv(ug,vg)
 q0=sum((F(val,1+k*k) for k,val in zip(range(-2*d,2*d+1),u2)),F(0))/D**2
 q1=sum((F(val-g,1+k*k) for k,val,g in zip(range(-2*d,2*d+1),uv,gg)),F(0))/D**2
 v0=F(sum(vi),D)
 ccoef=beta*a+alpha
 S=beta*q0+alpha*q1-ccoef*v0*v0
 # Each rounded coefficient differs from the exact coefficient by <1/D.
 e=F(2*d+1,D);eg=F(d*(d+1),D)
 U1=F(sum(map(abs,ui)),D);V1=F(sum(map(abs,vi)),D)
 Ug=F(sum(map(abs,ug)),D);Vg=F(sum(map(abs,vg)),D)
 err0=e*(2*U1+e)
 err1=e*V1+e*U1+e*e+eg*Vg+eg*Ug+eg*eg
 errv=e*(2*abs(v0)+e)
 err=beta*err0+alpha*err1+ccoef*errv
 lo=S-err;hi=S+err
 assert hi<0
 dec=10**12
 lodec=(lo.numerator*dec)//lo.denominator
 hidec=-((-hi.numerator*dec)//hi.denominator)
 results={'N':N,'fourier_degree':d,'alpha':str(alpha),'a':str(a),
          'dyadic_bits':bits,'S_interval_rational':[str(F(lodec,dec)),str(F(hidec,dec))],
          'S_interval_decimal':[lodec/dec,hidec/dec],
          'internal_enclosure_radius_upper_bound':float(err),
          'V_at_contact_approx':float(v0),
          'cone_derivative_divided_by_lambda_approx':float(a*S),
          'ratio_derivative_divided_by_lambda_approx':float(a*S/v0),
          'diffusion_contact_contribution_exact':0,
          'description':'S = K[beta*U^2+alpha*(U*V+U_x*V_x)](0) - (beta*a+alpha)*V(0)^2. Certified S<0. Thus (U-aV)_t(0)=lambda*a*S<0 for any lambda>0.'}
 print(json.dumps(results,indent=2))
 Path(__file__).with_name('cone_certificate.json').write_text(json.dumps(results,indent=2))
 return results
if __name__=='__main__':run()
