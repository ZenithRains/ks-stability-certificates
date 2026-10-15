#!/usr/bin/env python3
"""Independent Fraction cover and bound review of a radial-kernel receipt."""
from fractions import Fraction as F
from pathlib import Path
import argparse,hashlib,json,sys
from math import factorial

def poly(seq):return {i:F(x) for i,x in enumerate(seq) if F(x)}
def add(*polys):
    out={}
    for p in polys:
        for i,x in p.items():out[i]=out.get(i,F(0))+x
    return {i:x for i,x in out.items() if x}
def scale(p,x):return {i:v*x for i,v in p.items() if v*x}
def product(p,q):
    out={}
    for i,x in p.items():
        for j,y in q.items():out[i+j]=out.get(i+j,F(0))+x*y
    return {i:x for i,x in out.items() if x}
def shift(p,j):return {i+j:x for i,x in p.items()}
def derivative(p):return {i-1:i*x for i,x in p.items() if i}
def moments(p,gamma):return sum((x*F(factorial(i+1))/gamma**(i+2) for i,x in p.items()),F(0))
def hashes(paths,base):
    h=hashlib.sha256();each={}
    for p in sorted(paths):
        name=str(p.relative_to(base));raw=p.read_bytes();h.update(name.encode());h.update(b'\0');h.update(raw);each[name]=hashlib.sha256(raw).hexdigest()
    return h.hexdigest(),each

def review(repo,candidate,report_path,d4_artifact=None,d4_review=None):
    sys.path.insert(0,str(repo/'verification/one-dimensional-20261015'))
    from independent_receipt_review import reconstruct,validate_cover_and_bounds
    raw=(candidate/'coefficients.json').read_bytes();c=json.loads(raw);rr=report_path.read_bytes();r=json.loads(rr)
    assert r['contract_id']=='ks-joint-entropy-radial-v1' and r['pde_reviewed'] is False and not r['failures']
    assert r['status']=='algebra-certified';sha=hashlib.sha256(raw).hexdigest()
    rows=[x for x in r['certificates'] if x['coefficients_sha256']==sha];assert len(rows)==1;cert=rows[0]
    assert cert['parameters']==c and cert['pde_reviewed'] is False and cert['contract_id']==r['contract_id']
    own,of=hashes((repo/'checker_radial').glob('*.py'),repo)
    shared,sf=hashes([repo/'checker'/n for n in ('__init__.py','inputs.py','bernstein.py')],repo)
    assert cert['checker_sha256']==own and cert['checker_sources_sha256']==of
    assert cert['shared_checker_sha256']==shared and cert['shared_sources_sha256']==sf
    contract_hash=hashlib.sha256((repo/'docs/contract-radial.md').read_bytes()).hexdigest();assert cert['contract_sha256']==contract_hash
    A,a,V,M,K=[F(c[x]) for x in ('alpha','a','V','M','signal_K')]
    assert 0<A<K<1 and 0<a<1<V and M>1
    cal=c['radial_calibration'];beta=F(cal['beta']);gamma=2*beta-1;assert gamma>0
    cc=cert['comparisons']
    if c['dimension_bound']=='3':
        assert cal['kind']=='d3-polynomial';b=poly(cal['b']);e=4-2*A;dd={0:e,1:2*(1-A),2:2-A/2};s=product(dd,b)
        assert s.get(0,F(0))==-2*beta
        div=shift(add(s,{0:2*beta}),-1);assert all(i>=0 for i in div)
        q=add(derivative(s),div,scale(s,-beta),{0:-beta*beta})
        D=lambda p:add(derivative(p),scale(p,-beta))
        assert add(D(D({1:F(1)})),scale(D(shift(s,1)),-1),shift(q,1))=={}
        J=1/(gamma*gamma)+moments(add(product(shift(dd,2),product(b,b)),scale(product(q,q),2/A)),gamma)
        assert F(cc['dual_norm_squared'])==J
        assert q==poly(cc['q_coefficients'])
        provenance={'kind':'exact-moment independent replay','J':str(J)}
    else:
        assert c['dimension_bound']=='4' and cal['kind']=='d4-quadratic'
        assert d4_artifact and d4_review
        dr=d4_artifact.read_bytes();d=json.loads(dr);aud=json.loads(d4_review.read_text())
        assert aud['artifact_SHA256']==hashlib.sha256(dr).hexdigest() and aud['status']=='exact outward integral replay passed'
        assert F(d['alpha'])==A and 1+F(d['t'])==beta and F(d['b'])==F(cal['b']) and F(d['c'])==F(cal['c'])
        assert F(d['step'])==1/F(cal['steps_per_unit']) and d['tail_start']==cal['tail_start']
        J=F(d['integral_upper']);assert F(cc['dual_norm_squared_upper'])==J
        provenance={'kind':'hash-bound separately replayed outward quadrature','artifact_SHA256':hashlib.sha256(dr).hexdigest(),'J_upper':str(J)}
    capacity=1-A/2+1/J
    margins={'kappa':K,'certified_capacity_lower':capacity,'capacity_margin':capacity-K,'kappa_minus_alpha':K-A,'signal_comparison_margin':K-1/V,'lower_density_comparison_margin':K-A/(1-(1-A)*a),'upper_density_margin':M-(1-A*a)/(1-A)}
    assert all(x>0 for x in margins.values())
    assert all(F(cc[k])==x for k,x in margins.items())
    polynomials=reconstruct(c);assert set(polynomials)=={x['name'] for x in cert['checks']};checks=[]
    for row in cert['checks']:
        check=validate_cover_and_bounds(polynomials[row['name']],row);checks.append(check);print(row['name'],check['leaves'],'PASS',flush=True)
    assert len(checks)==cert['continuous_domain_checks']==11 and sum(x['leaves'] for x in checks)==cert['subrectangles'] and max(x['depth'] for x in checks)==cert['maximum_depth']
    return {'reviewer':'Codex AI subagent; independently rederived analytic radial closure, separate Fraction polynomial/cover and calibration replay','status':'radial exact receipt and AI analytic review completed','external_PDE_review':'pending','alpha':str(A),'dimension_bound':c['dimension_bound'],'hashes':{'coefficients_SHA256':sha,'checker_SHA256':own,'shared_checker_SHA256':shared,'contract_SHA256':contract_hash,'report_SHA256':hashlib.sha256(rr).hexdigest()},'calibration_review':provenance,'comparisons':{k:str(x) for k,x in margins.items()},'checks':checks,'total_leaves':sum(x['leaves'] for x in checks),'maximum_depth':max(x['depth'] for x in checks)}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('candidate',type=Path);p.add_argument('--repo',type=Path,required=True);p.add_argument('--report',type=Path,required=True);p.add_argument('--d4-artifact',type=Path);p.add_argument('--d4-review',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();r=review(a.repo,a.candidate,a.report,a.d4_artifact,a.d4_review);a.output.write_text(json.dumps(r,indent=2)+'\n');print('PASS',a.output)
