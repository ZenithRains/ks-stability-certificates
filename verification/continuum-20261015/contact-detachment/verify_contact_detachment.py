#!/usr/bin/env python3
"""Exact identities for contact detachment and negative-power bridge blocks.
The propositions' interval inequalities are proved in
theory/continuum-contact-detachment.md.
This script replays algebra for the weak strip and junction propositions.
"""
from pathlib import Path
import argparse
import json
from hashlib import sha256
import sympy as S
OUT=Path(__file__).resolve().parent
ROOT=Path(__file__).resolve().parents[3]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,default=OUT/'contact-detachment-receipt.json')
args=parser.parse_args()
note=ROOT/'theory/continuum-contact-detachment.md'
s,a,P,b,gamma,eta,A=S.symbols('s alpha P b gamma eta A',positive=True)
q=s-1;r=s*s/(2*s-1);rp=S.diff(r,s)
pcontact=q*(a*s**3/(2*s-1)**3-1)
gp=(P+q)*(2*s-1)**2/(s*q)
checks={}
def check(name,expr):
    val=S.factor(S.cancel(S.powdenest(expr,force=True)))
    assert val==0,(name,val)
    checks[name]='exact symbolic zero'
mp=((2*s-1)**4-a*s*s*(2*s*s-4*s+3))/(2*s*s*q*q)
check('k0_m0_junction_modified_slope',S.diff(gp,s).subs(P,pcontact)/rp-a-mp)
Ac=(2*s-1)**4/(s*s*(2*s*s-4*s+3));As=(2*s-1)**2/(s*s)
check('switch_cut_stronger_than_square',As-Ac-2*(1-s)*(s+1)*(2*s-1)**2/(s*s*(2*s*s-4*s+3)))
# h=0 exact upper-signal envelope parameterized by its contact sigma=s.
genv=(r-1)*(2*s-1)
genvprime=S.diff(genv,s)/rp
check('flat_entropy_envelope_value',genv-(s-1)**2)
check('flat_entropy_envelope_signal_derivative',genvprime-(2*s-1)**2/s)
check('flat_envelope_modified_slope',genvprime-a*r-((2*s-1)**3-a*s**3)/(s*(2*s-1)))
# h=0 double-contact square factor, generalized density variable t.
t=S.symbols('t')
J=genv*(r-t)+t*(t-1)*(r-1)
check('flat_entropy_full_density_square',J-(r-1)*(t-s)**2)
# The turn is described without radicals by alpha=(2*s-1)^3/s^3.
check('flat_envelope_turn_modified_slope',(genvprime-a*r).subs(a,(2*s-1)**3/s**3))
theta=S.symbols('theta',positive=True)
st=1/(2-theta);rt=1/(theta*(2-theta))
check('detached_quadratic_offset',(genv-a*(r*r-1)/2).subs({s:st,a:theta**3})
      -(1-theta)**3*(1+theta)/(2*(2-theta)))
# Lower-signal side of the complete flat bridge.
R=S.symbols('r',positive=True)
gminus=(a+eta)*(R-1)
Jminus=gminus*(R-t)+t*(t-1)*(R-1)
F=a+eta
check('linear_lower_modified_derivative',S.diff(gminus,R)-a*R-(a*(1-R)+eta))
check('flat_bridge_lower_signal_factor',Jminus-(R-1)*(F*(R-t)+t*(t-1)))
phi=t*(1-t)/(R-t)
check('flat_bridge_lower_density_monotonicity',S.diff(phi,t)-((t-R)**2+R*(1-R))/(R-t)**2)
# Rational negative-power hinge, before assigning zero on the other side of b.
h=A*((b/s)**gamma-1+gamma*(s/b-1));hp=S.diff(h,s)
axis=(1-a)*s*hp+a*h
expected=A*((a-(1-a)*gamma)*(b/s)**gamma+gamma*s/b-a*(gamma+1))
check('negative_power_hinge_axis',axis-expected)
check('negative_power_hinge_value_at_b',h.subs(s,b))
check('negative_power_hinge_slope_at_b',hp.subs(s,b))
check('negative_power_hinge_curvature',S.diff(h,s,2)-A*gamma*(gamma+1)*b**gamma/s**(gamma+2))
report={'status':'PASS exact algebra for conditional bridge and switch results','checks':checks,'sympy_version':S.__version__,'script_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),'scope':'delta=0 local/strip constructions; full comparison-rectangle candidate is separate'}
report['verification_source']={'path':str(Path(__file__).resolve().relative_to(ROOT)),
    'sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
report['theory_note']={'path':str(note.relative_to(ROOT)),
    'sha256':sha256(note.read_bytes()).hexdigest()}
args.output.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':report['status'],'exact_identity_count':len(checks)},indent=2))
