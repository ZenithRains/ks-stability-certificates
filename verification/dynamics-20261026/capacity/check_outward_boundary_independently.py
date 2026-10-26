"""Independent exact Bernstein reconstruction of the peak-parameter supplement.

The first-jet enclosures are supplied by the separately reviewed spatial
verifier. This script does not import that evaluator or the supplement's
Bernstein routine. It takes exact rational linear combinations of the
stored point enclosures and checks every whole-interval acceptance bound.
"""
from fractions import Fraction as Q
from pathlib import Path
import json

here=Path(__file__).resolve().parent
path=here/'outward-boundary-certificate.json'
if not path.exists():path=here.parent/'capacity'/'outward-boundary-certificate.json'
receipt=json.loads(path.read_text())
points={Q(r['parameter_fraction']):r['record'] for r in receipt['point_jets']}

def value(s,key):
    z=points[Q(s)][key]
    return Q(z['lower']),Q(z['upper'])

def combination(key,weights):
    lower=upper=Q(0)
    for s,w in weights.items():
        low,high=value(s,key)
        lower+=w*(low if w>=0 else high)
        upper+=w*(high if w>=0 else low)
    return lower,upper

quadratic_weights=[{Q(0):Q(1)},
    {Q(0):-Q(1,2),Q(1,2):Q(2),Q(1):-Q(1,2)},
    {Q(1):Q(1)}]
cubic_weights=[{Q(0):Q(1)},
    {Q(0):-Q(5,6),Q(1,3):Q(3),Q(2,3):-Q(3,2),Q(1):Q(1,3)},
    {Q(0):Q(1,3),Q(1,3):-Q(3,2),Q(2,3):Q(3),Q(1):-Q(5,6)},
    {Q(1):Q(1)}]
p=[combination('R_tau_inviscid',w) for w in cubic_weights]
r=[combination('gap_R',w) for w in quadratic_weights]
d=[combination('R_tau_diffusion_coefficient',w) for w in quadratic_weights]
width=Q(receipt['polygon_peak_interval'][1])-Q(receipt['polygon_peak_interval'][0])
rw=[(2*(r[i+1][0]-r[i][1])/width,2*(r[i+1][1]-r[i][0])/width) for i in range(2)]
assert all(lo>Q(1,25) for lo,hi in p)
assert all(lo>Q(11,2) for lo,hi in d)
assert all(lo>-Q(1,1000) for lo,hi in r)
assert all(hi<-1 for lo,hi in rw)
assert r[0][0]>Q(46,100000)
assert r[-1][1]<-Q(9,100000)
assert value(1,'density_peak')[1]<Q(1903,1000)
assert Q(46,100000)-Q(1,3000)>Q(1,10000)
assert Q(1,25)-Q(1,3000**2)>Q(39,1000)

for ours,key in [(p,'P_cubic_Bernstein'),(r,'R_quadratic_Bernstein'),
                 (d,'D_quadratic_Bernstein'),(rw,'R_peak_derivative_linear_Bernstein')]:
    for (lo,hi),record in zip(ours,receipt[key]):
        # Distinct interval expressions can have different dependency
        # overestimates. Both must overlap and satisfy the strict bounds.
        assert max(lo,Q(record['lower']))<=min(hi,Q(record['upper']))

out={'status':'PASS','method':'exact independent interpolation weights from stored first-jet enclosures',
     'P_lower_bounds':[str(lo) for lo,hi in p],
     'D_lower_bounds':[str(lo) for lo,hi in d],
     'R_W_upper_bounds':[str(hi) for lo,hi in rw],
     'H_low_margin':str(Q(46,100000)-Q(1,3000)),
     'H_tau_lower_bound':str(Q(1,25)-Q(1,3000**2)),
     'scope':'supplement arithmetic; base first-jet evaluator has a separate audit'}
Path(__file__).with_name('independent-outward-boundary.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'H_low_margin':out['H_low_margin'],
                  'H_tau_lower_bound':out['H_tau_lower_bound'],
                  'P_lower_displays':[float(lo) for lo,hi in p],
                  'R_W_upper_displays':[float(hi) for lo,hi in rw]},indent=2))
