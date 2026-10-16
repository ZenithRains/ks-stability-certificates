#!/usr/bin/env python3
"""Uniform alpha signs and nearby transverse-boundary information."""
from initial_derivatives import audit,I,F,report
from pathlib import Path
import json

def interval(rec,key):return I(rec[key]['lower'],rec[key]['upper'])
a0=F(457,500);a1=F(1);am=(a0+a1)/2;da=a1-a0
r0,rm,r1=[audit(str(alpha)) for alpha in [a0,am,a1]]
p0,pm,p1=[interval(r,'R_tau_inviscid') for r in [r0,rm,r1]]
b0=p0;b1=2*pm-(p0+p1)/2;b2=p1
assert all(b.hi<F(-19886,10**7) for b in [b0,b1,b2])
curvature=2*(p1+p0-2*pm)/da**2
slope=(p1-p0)/da-curvature*da
assert slope.hi<0 and (slope+2*curvature*da).hi<0
diffusion0=interval(r0,'R_tau_diffusion_coefficient');diffusion1=interval(r1,'R_tau_diffusion_coefficient')
assert max(diffusion0.hi,diffusion1.hi)<F(218,1000)
assert max(b.hi for b in [b0,b1,b2])+F(218,1000)/3000000 <F(-19885,10**7)
a=F(r0['a']);V=F(r0['V']);R=interval(r0,'gap_R');Q=V-R
linear=a*((2-a0)+a0*(interval(r0,'Bv_at_origin')-a)/(V-a))
C=(Q-a*a-linear*(V-a))/(V-a)**2
assert C.lo>0
RV=1-linear-2*C*(V-a)
assert RV.hi<F(-9,10)
def Rshift(delta):return R+RV*delta-C*delta**2
assert Rshift(F(1,10**7)).hi<0
assert Rshift(F(9,10**8)).lo>0
for delta in [F(9,10**8),F(1,10**7)]:
    direct=interval(audit(str(a0),peak_interval=(V+delta,V+delta)),'gap_R')
    predicted=Rshift(delta)
    assert max(direct.lo,predicted.lo)<=min(direct.hi,predicted.hi)
    assert direct.lo>0 if delta==F(9,10**8) else direct.hi<0
boundary_jet=audit(str(a0),peak_interval=(V+F(9,10**8),V+F(1,10**7)))
assert interval(boundary_jet,'R_tau_inviscid').hi<F(-198,100000)
assert interval(boundary_jet,'R_tau_inviscid').hi+interval(boundary_jet,'R_tau_diffusion_coefficient').hi/F(3000000)<F(-198,100000)
out={
  'status':'PASS',
  'alpha_interval':[str(a0),str(a1)],
  'R_tau_quadratic_bernstein_coefficients':[report(b) for b in [b0,b1,b2]],
  'R_tau_inviscid_shifted_polynomial':{'constant':report(p0),'coefficient_alpha_minus_0914':report(slope),'coefficient_alpha_minus_0914_squared':report(curvature)},
  'uniform_full_diffusion_bound_for_lambda_ge_3000000':'R_tau < -19885/10000000',
  'R_derivative_wrt_peak_V_with_fixed_floor_shape':report(RV),
  'Q_linear_coefficient_in_V_minus_a':report(linear),
  'Q_quadratic_coefficient_in_V_minus_a':report(C),
  'unique_nearby_static_gap_zero_V_interval':[str(V+F(9,10**8)),str(V+F(1,10**7))],
  'jet_exit_scale_tau':report(R/(-p0)),
  'initial_signal_speed_for_lambda_3000000':report(R+interval(r0,'v_tau_diffusion_coefficient')/3000000),
  'boundary_interval_first_jet':boundary_jet,
  'scope':'Uniform first-jet signs for the continuous polygon and their smooth approximation limits. First-jet time scale is an estimate, not a validated hitting time.'
}
Path(__file__).with_name('exact-interval-signs.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
