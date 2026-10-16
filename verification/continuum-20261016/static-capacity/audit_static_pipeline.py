#!/usr/bin/env python3
"""Rational endpoint and support checks for the static-comparison ceiling."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import argparse

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--certificate',type=Path,default=Path(__file__).resolve().parent.parent/'shifted-contact'/'dual.json')
args=parser.parse_args()
certificate=json.loads(args.certificate.read_text())
alpha=F(183,200)
a=F(88322936933,170000000000)
V=F(10446322749,10**10)
pmin=F(207,1000)
K=1-pmin*pmin
smax=F(185903287963,160000000000)
rmin=F(38395789091,40000000000)
states=certificate['states']
assert len(states)==197 and F(certificate['alpha'])==alpha and F(certificate['delta_upper'])==0
assert all(F(row['D_weight'])>0 for row in states)
assert sum((F(row['D_weight']) for row in states),F(0))==1
assert min(F(row['s']) for row in states)==a
assert max(F(row['s']) for row in states)==smax
assert min(F(row['r']) for row in states)==rmin
assert max(F(row['r']) for row in states)==V
raw=(K-alpha)/(K*(1-alpha))
M=(1-alpha*a)/(1-alpha)
checks={
    'P_contradiction_gap':alpha/2-(pmin*pmin+2*pmin),
    'raw_floor_to_support_gap':a-raw,
    'raw_signal_to_support_gap':1/K-V,
    'lower_signal_support_gap':rmin-a,
    'density_ceiling_support_gap':M-smax,
    'equilibrium_density_left_gap':1-a,
    'equilibrium_density_right_gap':smax-1,
    'equilibrium_signal_left_gap':1-rmin,
    'equilibrium_signal_right_gap':V-1,
    'large_growth_outward_margin':V-F(63,50)+F(9000,40000),
    'weak_contact_incompatibility_gap':F(-1,128)-F(-1,96),
}
assert K==F(957151,10**6)
assert raw==F(138200,266747)
assert checks['P_contradiction_gap']==F(651,10**6)
assert checks['raw_floor_to_support_gap']==F(3875203415703,2667470000000000)
assert checks['raw_signal_to_support_gap']==F(1291734471901,9571510000000000)
assert M==F(17836902541261,2890000000000)
assert a==(1-alpha*V)/(1-alpha)
assert all(value>0 for value in checks.values())
assert checks['large_growth_outward_margin']==F(96322749,10**10)
assert a<F(3,4)<1<F(9,8)<smax
assert rmin<F(99,100)<1<V
# For flat h, J >= 0 gives G/c >= -1/128 and G/c <= -1/96.
sminus=F(3,4);splus=F(9,8);r=F(99,100)
assert sminus*(sminus-1)*(r-1)/(sminus-r)==F(-1,128)
assert splus*(splus-1)*(r-1)/(splus-r)==F(-1,96)
# Monotonicity identities after multiplying by their positive denominators.
# d_K raw = alpha/(K^2(1-alpha)); d_alpha raw = (K-1)/(K(1-alpha)^2).
assert alpha>0 and K-1<0
# d_V D = -alpha/(1-alpha), d_alpha D = (1-V)/(1-alpha)^2.
assert -alpha<0 and 1-V<0
# d_a U = -alpha/(1-alpha), d_alpha U = (1-a)/(1-alpha)^2.
assert 1-a>0
out={
    'status':'PASS','alpha0':str(alpha),'a_star':str(a),'V_star':str(V),
    'P_lower':str(pmin),'kappa_upper':str(K),'raw_floor_upper':str(raw),
    'density_ceiling_lower':str(M),'strict_gaps':{key:str(value) for key,value in checks.items()},
    'identities':['a_star = D_alpha0(V_star)','raw-floor rational upper bound',
        'monotonicity signs','dual coordinate support containment'],
    'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'certificate_name':args.certificate.name,
    'certificate_sha256':hashlib.sha256(args.certificate.read_bytes()).hexdigest(),
    'certificate_states':len(states),
}
Path(__file__).with_name('static-pipeline-audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
