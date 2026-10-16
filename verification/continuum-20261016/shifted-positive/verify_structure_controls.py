from pathlib import Path
import argparse,copy,hashlib,json
from replay_positive_entropy import structural_guards
P=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('candidate',type=Path);parser.add_argument('--output',type=Path);args=parser.parse_args();candidate=args.candidate
d=json.loads(candidate.read_text());assert structural_guards(d)
controls=[]
def reject(name,change):
 z=copy.deepcopy(d);change(z)
 try:structural_guards(z)
 except (ValueError,KeyError,TypeError):controls.append({'control':name,'status':'rejected'});return
 raise AssertionError(name)
reject('density coverage endpoint',lambda z:z['h_knots'].__setitem__(0,'1/2'))
reject('signal coverage endpoint',lambda z:z['signal_knots'].__setitem__(-1,'21/20'))
reject('missing final density segment',lambda z:z['h_Bernstein_curvatures'].pop())
reject('extra signal segment',lambda z:z['m_Bernstein_coefficients'].append(z['m_Bernstein_coefficients'][-1]))
reject('duplicate anchor',lambda z:z['h_knots'].__setitem__(2,'1'))
reject('decreasing knot',lambda z:z['signal_knots'].__setitem__(2,'1/3'))
reject('row degree mismatch',lambda z:z['m_Bernstein_coefficients'][0].pop())
reject('nonfinite rational',lambda z:z['h_Bernstein_curvatures'][0].__setitem__(0,'nan'))
reject('invalid alpha',lambda z:z.__setitem__('alpha','1'))
reject('zero margin',lambda z:z.__setitem__('delta','0'))
reject('negative curvature',lambda z:z['h_Bernstein_curvatures'][0].__setitem__(0,'-1'))
reject('invalid ceiling order',lambda z:z.__setitem__('M','1'))
result={'status':'passed','candidate_sha256':hashlib.sha256(candidate.read_bytes()).hexdigest(),'replay_sha256':hashlib.sha256((P/'replay_positive_entropy.py').read_bytes()).hexdigest(),'controls':controls}
if args.output:args.output.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
