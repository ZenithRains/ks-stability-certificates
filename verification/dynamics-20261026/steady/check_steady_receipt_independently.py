"""Independent rational comparisons for the stationary curvature receipt.

Place this program beside the steady source files and run it without
arguments. Optional paths support review before repository integration.
The analytic stationary theorems have a separate proof review.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,hashlib,json

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source-directory',type=Path,default=Path(__file__).resolve().parent)
parser.add_argument('--output',type=Path)
args=parser.parse_args()
root=args.source_directory
output=args.output or root/'independent-steady-receipt.json'

steady=json.loads((root/'steady-algebra-receipt.json').read_text())
for row in steady['parameter_checks']:
    alpha,lam,g=map(F,(row['alpha'],row['lambda'],row['spectral_gap']))
    beta=1-alpha
    assert F(row['relative_laplacian_lower_bound'])==lam*beta*g/alpha
    assert F(row['coarse_lower_bound'])==lam*beta*beta/alpha
    assert g>=beta>0

paths=['steady-rigidity-and-curvature.md','verify_steady_algebra.py',
       'steady-algebra-receipt.json']
out={
 'status':'PASS',
 'rational_parameter_rows':len(steady['parameter_checks']),
 'scope':'Independent final curvature comparisons; analytic stationary proofs reviewed separately.',
 'source_sha256':{p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths},
 'independent_checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
output.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'source_files':len(paths)},indent=2))
