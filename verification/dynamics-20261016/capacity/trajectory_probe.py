#!/usr/bin/env python3
"""Exploratory periodic pseudospectral evolution of a mollified capacity trial.

All outputs are numerical evidence. No statement on all initial data is made.
Exact Fourier coefficients of the periodic polygon avoid grid-knot aliasing.
"""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp

def run(alpha=.99,N=4096,heat=1e-4,lam=3e6,T=3.,period=40.):
    L=431/250;ymid=2307/5000;a=226519301767/430000000000;V=10445253169/1e10
    m0=-2693/8620;j1=193/4310;j2=2307/8620
    k=2*np.pi*np.fft.rfftfreq(N,d=period/N);k2=k*k;res=1/(1+k2)
    cf=np.empty_like(k);cf[0]=L*(1+2*ymid)/period
    cf[1:]=-2*(m0+j1*np.cos(k[1:]*L)+j2*np.cos(2*k[1:]*L))/(period*k2[1:])
    cf*=np.exp(-heat*k2)
    shape=np.fft.irfft(N*cf,n=N);Fshape=np.fft.irfft(N*cf*res,n=N)
    amp=(V-a)/Fshape[0];u0=a+amp*shape
    cutoff=np.arange(len(k))<=N//3
    def fields(u):
        uh=np.fft.rfft(u);vh=uh*res
        return uh,np.fft.irfft(vh,n=N),np.fft.irfft(1j*k*vh,n=N)
    def pieces(u):
        uh,v,vx=fields(u)
        nonlin=u*(1-u)-alpha*np.fft.irfft(1j*k*(np.fft.rfft(u*vx)*cutoff),n=N)
        R=np.fft.irfft(np.fft.rfft(nonlin)*res,n=N)
        return uh,v,vx,nonlin,R
    def rhs(t,u):
        uh,v,vx=fields(u)
        return np.fft.irfft(-k2*uh/lam-alpha*1j*k*(np.fft.rfft(u*vx)*cutoff),n=N)+u*(1-u)
    def r_event(t,u):return pieces(u)[4][0]
    r_event.direction=-1;r_event.terminal=False
    def g_event(t,u):
        uh,v,vx,nl,R=pieces(u);return R[0]+(v[0]-u[0])/lam
    g_event.direction=-1;g_event.terminal=False
    sol=solve_ivp(rhs,(0,T),u0,method='DOP853',rtol=2e-10,atol=2e-11,dense_output=True,events=[r_event,g_event],max_step=.01)
    assert sol.success,sol.message
    rows=[]
    times=sorted(set([0.,.01,.05,.1,.25,.5,1.,2.,T]+[float(t) for events in sol.t_events for t in events]))
    for tt in times:
        if tt>T:continue
        u=sol.sol(tt);uh,v,vx,nl,R=pieces(u)
        rows.append({'tau':tt,'u_min':float(u.min()),'u_max':float(u.max()),'v_peak':float(v.max()),'v_at_origin':float(v[0]),'R_at_origin':float(R[0]),'v_tau_at_origin':float(R[0]+(v[0]-u[0])/lam),'signal_max_index':int(np.argmax(v))})
    return {'status':'NUMERICAL_EXPLORATION','alpha':alpha,'N':N,'heat_time':heat,'lambda':lam,'period':period,'T':T,'nfev':sol.nfev,'R_exit_events_tau':sol.t_events[0].tolist(),'actual_peak_exit_events_tau':sol.t_events[1].tolist(),'rows':rows,'scope':'Periodic PDE with heat-smoothed polygon and normalized signal peak. This is not a validated enclosure for the whole-line initial profile.'}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--N',type=int,default=4096);ap.add_argument('--alpha',type=float,default=.99);ap.add_argument('--heat',type=float,default=1e-4);ap.add_argument('--lambda-value',type=float,default=3e6);ap.add_argument('--T',type=float,default=3.);ap.add_argument('--period',type=float,default=40.);args=ap.parse_args()
    r=run(alpha=args.alpha,N=args.N,heat=args.heat,lam=args.lambda_value,T=args.T,period=args.period)
    name=f'numerical-trajectory-a{args.alpha:g}-N{args.N}-h{args.heat:g}-L{args.lambda_value:g}-P{args.period:g}.json'
    Path(__file__).with_name(name).write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({k:v for k,v in r.items() if k!='rows'},indent=2));print(json.dumps([r['rows'][0],r['rows'][-1]],indent=2))
