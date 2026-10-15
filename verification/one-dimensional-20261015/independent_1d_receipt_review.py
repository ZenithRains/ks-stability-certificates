#!/usr/bin/env python3
"""Independent arithmetic and receipt review for ks-joint-entropy-1d-v1."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
from independent_receipt_review import reconstruct, validate_cover_and_bounds

if not __debug__:
    raise RuntimeError('Run this independent review without Python optimization.')


def files_hash(paths,base):
    digest=hashlib.sha256();individual={}
    for path in sorted(paths):
        name=str(path.relative_to(base));raw=path.read_bytes()
        digest.update(name.encode());digest.update(b'\0');digest.update(raw)
        individual[name]=hashlib.sha256(raw).hexdigest()
    return digest.hexdigest(),individual


def review(stage,repo,candidate,report_path):
    raw=(candidate/'coefficients.json').read_bytes();c=json.loads(raw)
    report_raw=report_path.read_bytes();report=json.loads(report_raw)
    assert report['contract_id']=='ks-joint-entropy-1d-v1' and not report['failures']
    assert report['status']=='algebra-certified' and report['pde_reviewed'] is False
    coefficient_hash=hashlib.sha256(raw).hexdigest()
    matching=[cert for cert in report['certificates']
              if cert['coefficients_sha256']==coefficient_hash]
    assert len(matching)==1
    cert=matching[0]
    assert cert['contract_id']=='ks-joint-entropy-1d-v1'
    assert cert['parameters']==c and cert['alpha_max']==c['alpha']
    assert cert['dimension_bound']==c['dimension_bound']=='1'
    assert cert['status']=='algebra-certified' and cert['pde_reviewed'] is False
    own,own_files=files_hash((stage/'checker_1d').glob('*.py'),stage)
    shared,shared_files=files_hash([repo/'checker'/n for n in
        ('__init__.py','inputs.py','bernstein.py')],repo)
    hashes={'coefficients_sha256':hashlib.sha256(raw).hexdigest(),
            'checker_sha256':own,'shared_checker_sha256':shared,
            'contract_sha256':hashlib.sha256((stage/'docs/contract-1d.md').read_bytes()).hexdigest()}
    assert all(cert[k]==v for k,v in hashes.items())
    assert own_files==cert['checker_sources_sha256']
    assert shared_files==cert['shared_sources_sha256']
    A,a,V,M,S,P=[F(c[k]) for k in ('alpha','a','V','M','square_S','square_P')]
    assert 0<A<1 and 0<a<1 and V>1 and M>1 and S>0 and P>0
    K=1-A/2+P*(1+S);r=2-A/2-(S*S+S-2*P);t=A/2-P*(P+S+1)
    assert r>=0 and t>=0 and A<K<1
    comparisons={'square_S':S,'square_P':P,'kappa':K,'gradient_remainder':r,
                 'signal_remainder':t,'kappa_minus_alpha':K-A,
                 'signal_comparison_margin':K-1/V,
                 'lower_density_comparison_margin':K-A/(1-(1-A)*a),
                 'upper_density_margin':M-(1-A*a)/(1-A)}
    assert all(comparisons[k]>0 for k in
        ('signal_comparison_margin','lower_density_comparison_margin','upper_density_margin'))
    assert all(F(cert['comparisons'][k])==v for k,v in comparisons.items())
    # Q has no parameter-dependent lambda in the comparison constant, while
    # the scalar differential equation retains its positive lambda factor.
    polynomials=reconstruct(c)
    assert set(polynomials)=={z['name'] for z in cert['checks']}
    checks=[]
    for z in cert['checks']:
        check=validate_cover_and_bounds(polynomials[z['name']],z)
        checks.append(check);print(z['name'],check['leaves'],'PASS',flush=True)
    assert len(checks)==cert['continuous_domain_checks']==11
    assert sum(z['leaves'] for z in checks)==cert['subrectangles']
    assert max(z['depth'] for z in checks)==cert['maximum_depth']
    return {'candidate':str(candidate),
            'reviewer':'Codex AI subagent; shared source, separate Fraction implementation',
            'status':'AI analytic and rational receipt review completed',
            'external_pde_review':'pending','contract_id':'ks-joint-entropy-1d-v1',
            'hashes':hashes,'report_sha256':hashlib.sha256(report_raw).hexdigest(),
            'alpha':str(A),'comparison_rectangle':{k:c[k] for k in ('a','V','M')},
            'comparisons':{k:str(v) for k,v in comparisons.items()},'checks':checks}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('candidate',type=Path)
    p.add_argument('--stage',type=Path,required=True)
    p.add_argument('--repo',type=Path,required=True)
    p.add_argument('--report',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);args=p.parse_args()
    result=review(args.stage,args.repo,args.candidate,args.report)
    args.out.write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',args.out,flush=True)
