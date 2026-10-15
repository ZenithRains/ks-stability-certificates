#!/usr/bin/env python3
"""Separate Fraction reconstruction of the positive 1D potential criterion."""
import argparse,hashlib,json,sys
from fractions import Fraction as F
from pathlib import Path

def review(repo,candidate,report_path):
    sys.path.insert(0,str(repo/'verification/one-dimensional-20261015'))
    from independent_receipt_review import reconstruct,validate_cover_and_bounds,addterm
    raw=(candidate/'coefficients.json').read_bytes();c=json.loads(raw);report_raw=report_path.read_bytes();r=json.loads(report_raw)
    potential_key='nonlocal_c' if 'nonlocal_c' in c else 'potential_coefficient'
    A,a,V,M,S,P,delta,potential=[F(c[k]) for k in ('alpha','a','V','M','square_S','square_P','delta',potential_key)]
    assert 0<A<1 and 0<a<1<V and M>1 and delta>0 and potential>0
    assert F(c['h_convexity'])>0 and F(c['G_derivative'])>0
    kappa=1-A/2+P*(1+S);c1=2-A/2-(S*S+S-2*P);c0=A/2-P*(P+S+1)
    assert S>0 and P>0 and c1>=0 and c0>=0 and A<kappa<1
    margins={'kappa':kappa,'gradient_remainder':c1,'signal_remainder':c0,'signal_comparison_margin':kappa-1/V,'lower_density_comparison_margin':kappa-A/(1-(1-A)*a),'upper_density_margin':M-(1-A*a)/(1-A)}
    assert all(margins[k]>0 for k in ('signal_comparison_margin','lower_density_comparison_margin','upper_density_margin'))
    checks=reconstruct(c)
    # Add c(1+q)qz to the eight transformed old-joint polynomials.
    for density,Q,sgn in [('low',1-a,-1),('high',M-1,1)]:
        for signal,Z,zsgn in [('low',1-a,-1),('high',V-1,1)]:
            for triangle in (0,1):
                p=checks[f'P_{density}_{signal}_triangle{triangle}']
                addterm(p,0,1,potential*sgn*Q*zsgn*Z)
                addterm(p,1,1 if triangle==0 else 2,potential*Q*Q*zsgn*Z)
    # The signal condition is G'(r)-c alpha r >=g0, r=a+(V-a)x.
    addterm(checks['G_increasing'],0,0,-potential*A*a)
    addterm(checks['G_increasing'],1,0,-potential*A*(V-a))
    if 'certificates' in r:
        assert r['status']=='algebra-certified' and not r['failures'];rows=[x for x in r['certificates'] if x['coefficients_sha256']==hashlib.sha256(raw).hexdigest()];assert len(rows)==1;receipt=rows[0]
        assert receipt['parameters']==c and receipt['pde_reviewed'] is False
        assert receipt['contract_id']=='ks-joint-entropy-potential-1d-v1'
        def source_hashes(paths):
            h=hashlib.sha256();each={}
            for path in sorted(paths):
                name=str(path.relative_to(repo));content=path.read_bytes();h.update(name.encode());h.update(b'\0');h.update(content);each[name]=hashlib.sha256(content).hexdigest()
            return h.hexdigest(),each
        own,own_files=source_hashes((repo/'checker_potential_1d').glob('*.py'))
        shared,shared_files=source_hashes([repo/'checker'/n for n in ('__init__.py','inputs.py','bernstein.py')])
        assert receipt['checker_sha256']==own and receipt['checker_sources_sha256']==own_files
        assert receipt['shared_checker_sha256']==shared and receipt['shared_sources_sha256']==shared_files
        assert receipt['contract_sha256']==hashlib.sha256((repo/'docs/contract-potential-1d.md').read_bytes()).hexdigest()
    else:
        assert r['status']=='proposal-arithmetic-passed' and r['parameters']==c;receipt=r
    if potential_key=='nonlocal_c':
        checks['G_potential_gradient']=checks.pop('G_increasing')
    assert set(checks)=={x['name'] for x in receipt['checks']}
    results=[]
    for row in receipt['checks']:
        result=validate_cover_and_bounds(checks[row['name']],row);results.append(result);print(row['name'],result['leaves'],'PASS',flush=True)
    assert len(results)==11
    return {'reviewer':'Codex AI subagent; separately derived analytic closure, shared source; independent Fraction reconstruction with explicit potential correction','status':'positive potential exact joint receipt review completed','external_PDE_review':'pending','alpha':str(A),'potential_coefficient':str(potential),'coefficients_SHA256':hashlib.sha256(raw).hexdigest(),'report_SHA256':hashlib.sha256(report_raw).hexdigest(),'comparisons':{k:str(v) for k,v in margins.items()},'checks':results,'total_leaves':sum(x['leaves'] for x in results),'maximum_depth':max(x['depth'] for x in results),'smaller_alpha_scaling':'both c and G scale by theta; positive derivative margin scales by at least theta'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('candidate',type=Path);p.add_argument('--repo',type=Path,required=True);p.add_argument('--report',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();r=review(a.repo,a.candidate,a.report);a.output.write_text(json.dumps(r,indent=2)+'\n');print('PASS',a.output)
