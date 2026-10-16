"""Exploratory spectral trajectory, not a validated time integration."""
import argparse,json,time
import numpy as np
from scipy.integrate import solve_ivp
p=argparse.ArgumentParser();p.add_argument('--n',type=int,default=128);p.add_argument('--mean',type=float,default=1.0);p.add_argument('--lam',type=float,default=400.0);p.add_argument('--end',type=float,default=2.0);p.add_argument('--out',default='trajectory.json');args=p.parse_args()
n=args.n; y=2*np.pi*np.arange(n)/n
alpha=.95;s=17/7; k=np.sqrt(s);eps=1/args.lam
freq=np.fft.fftfreq(n,1/n);kx=k*freq
low=np.abs(freq)<=n//3
bmult=1/(1+kx*kx)
def filt(f):return np.fft.fft(f)*low
def dx(f):return np.fft.ifft(1j*kx*np.fft.fft(f)).real
def B(f):return np.fft.ifft(bmult*np.fft.fft(f)).real
def rhs(t,u):
 uh=np.fft.fft(u); vdx=np.fft.ifft(1j*kx*bmult*uh).real
 return np.fft.ifft(-eps*kx*kx*uh-alpha*1j*kx*filt(u*vdx)+filt(u-u*u)).real
u0=args.mean*(1+.96*np.cos(y))
times=np.linspace(0,args.end,1001)
begin=time.time();sol=solve_ivp(rhs,(0,args.end),u0,t_eval=times,method='DOP853',rtol=2e-10,atol=2e-12*args.mean)
rows=[]
for t,u in zip(sol.t,sol.y.T):
 v=B(u);ut=rhs(t,u);vt=B(ut)
 rows.append([float(t),float(np.mean(np.log(v)-np.log(u))),float(np.mean(vt/v-ut/u)),float(u.min()),float(u.max()),float(u.mean()),float(np.max(abs(np.fft.fft(u)[~low]))/n)])
rows=np.array(rows);pos=rows[:,2]>0
signchanges=[]
for i in range(len(pos)-1):
 if pos[i]!=pos[i+1]: signchanges.append([float(rows[i,0]),float(rows[i+1,0])])
result={'status':'numerical exploration, no rigorous time enclosure','n':n,'alpha':alpha,'lambda':args.lam,'mean0':args.mean,'end_tau':args.end,'solver_success':sol.success,'rhs_evaluations':sol.nfev,'seconds':time.time()-begin,'J0':float(rows[0,1]),'max_J':float(rows[:,1].max()),'tau_max_J_grid':float(rows[rows[:,1].argmax(),0]),'min_u':float(rows[:,3].min()),'sign_change_intervals_tau':signchanges,'max_discarded_mode':float(rows[:,-1].max()),'columns':['tau','J','J_tau','min_u','max_u','mean_u','discarded_fourier_norm'],'rows':rows[::10].tolist()}
open(args.out,'w').write(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='rows'},indent=2))
