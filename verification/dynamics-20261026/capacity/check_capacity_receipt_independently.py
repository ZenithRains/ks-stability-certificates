"""Independent rational comparisons for the accelerating signal-peak receipt.

Place this program beside the capacity source files and run it without
arguments. Optional paths support review before repository integration.
The profile integrations remain the author's separate interval replay.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,hashlib,json

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source-directory',type=Path,default=Path(__file__).resolve().parent)
parser.add_argument('--output',type=Path)
args=parser.parse_args()
root=args.source_directory
output=args.output or root/'independent-capacity-receipt.json'

def interval(record,key):
    z=record[key]; return (F(z['lower']),F(z['upper']))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def scale(a,c):
    c=F(c)
    return (a[0]*c,a[1]*c) if c>=0 else (a[1]*c,a[0]*c)
def sub(a,b):return add(a,scale(b,-1))

cert=json.loads((root/'accelerating-peak-certificate.json').read_text())
rows={F(x['alpha']):x for x in cert['sample_jets']}
a0,a1,a2=F(457,500),F(19,20),F(1)
p0,p1,p2=[interval(rows[a],'R_tau_inviscid') for a in (a0,a1,a2)]
s01=scale(sub(p1,p0),1/(a1-a0))
s02=scale(sub(p2,p0),1/(a2-a0))
c2=scale(sub(s02,s01),1/(a2-a1))
c1=sub(s01,scale(c2,a1-a0))
derivative0=c1
derivative1=add(c1,scale(c2,2*(a2-a0)))
assert derivative0[1]<0 and derivative1[1]<0
assert p2[0]>F(1,50)
for a in (a0,a2):
    assert interval(rows[a],'gap_R')[0]>F(46,100000)
    assert interval(rows[a],'R_tau_diffusion_coefficient')[0]>F(28,5)
    assert interval(rows[a],'density_peak')[1]<F(1901,1000)
assert F(46,100000)-F(1,3000)>F(1,10000)
assert F(1,50)-F(1,3000**2)>F(19,1000)

paths=['accelerating-signal-peak.md','verify_accelerating_peak.py',
       'interval_arithmetic.py','accelerating-peak-certificate.json']
out={
 'status':'PASS',
 'quadratic_derivative_endpoint_upper_bounds':
     [str(derivative0[1]),str(derivative1[1])],
 'interpolation_nodes':[str(a0),str(a1),str(a2)],
 'scope':'Independent final rational comparisons; analytic review and author integral replay recorded separately.',
 'source_sha256':{p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths},
 'independent_checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
output.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'source_files':len(paths)},indent=2))
