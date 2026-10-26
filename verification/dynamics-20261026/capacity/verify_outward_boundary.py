"""Exact peak-parameter Bernstein certificate for outward crossing of H=0.

The shared first-jet evaluator remains unchanged. P is cubic in the peak
parameter, while R and D are quadratic. Four/three exact point enclosures
therefore certify their whole intervals without sampling-based acceptance.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from verify_accelerating_peak import audit,interval,report

alpha=F(457,500)
lo=F(1001,1000)
hi=F(2003,2000)
width=hi-lo
cache={}
def row(s):
    if s not in cache:
        w=lo+width*s
        cache[s]=audit(str(alpha),peak_interval=(w,w))
    return cache[s]
def val(s,key):return interval(row(s),key)

def quadratic(key):
    v0=val(F(0),key);vm=val(F(1,2),key);v1=val(F(1),key)
    return [v0,2*vm-(v0+v1)/2,v1]

def cubic(key):
    v0=val(F(0),key);v13=val(F(1,3),key)
    v23=val(F(2,3),key);v1=val(F(1),key)
    aa=27*v13-8*v0-v1
    bb=27*v23-v0-8*v1
    return [v0,(2*aa-bb)/18,(2*bb-aa)/18,v1]

p=cubic('R_tau_inviscid')
r=quadratic('gap_R')
d=quadratic('R_tau_diffusion_coefficient')
rw=[2*(r[1]-r[0])/width,2*(r[2]-r[1])/width]
assert all(x.lo>F(1,25) for x in p)
assert all(x.lo>F(11,2) for x in d)
assert all(x.lo>F(-1,1000) for x in r)
assert all(x.hi<-1 for x in rw)
assert r[0].lo>F(46,100000)
assert r[-1].hi<F(-9,100000)
assert val(F(1),'density_peak').hi<F(1903,1000)
assert F(1,25)-F(1,3000**2)>F(39,1000)
result={
    'status':'PASS','alpha':str(alpha),'polygon_peak_interval':[str(lo),str(hi)],
    'P_cubic_Bernstein':[report(x) for x in p],
    'R_quadratic_Bernstein':[report(x) for x in r],
    'D_quadratic_Bernstein':[report(x) for x in d],
    'R_peak_derivative_linear_Bernstein':[report(x) for x in rw],
    'uniform_bounds':{'P':'>1/25','D':'>11/2','R':'>-1/1000',
                      'R_peak_derivative':'<-1','density_peak':'<1903/1000'},
    'smoothed_statement':{
        'lambda':'>=3000',
        'boundary':'A unique nearby peak parameter has actual H=0.',
        'acceleration_on_boundary':'>39/1000',
        'scope':'Uniform sufficiently small heat smoothing; the threshold is analytic, not numerically specified.'},
    'point_jets':[{'parameter_fraction':str(s),'record':cache[s]} for s in sorted(cache)],
}
Path(__file__).with_name('outward-boundary-certificate.json').write_text(
    json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','P_Bernstein':[float(x.lo) for x in p],
    'R_endpoints':[float(r[0].lo),float(r[-1].hi)],
    'R_W':[float(x.hi) for x in rw],
    'D_Bernstein':[float(x.lo) for x in d]},indent=2))
