#!/usr/bin/env python3
"""Independent Fraction cover and bound review of an odd-dimensional kernel receipt."""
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

def review(repo,candidate,report_path):
    sys.path.insert(0,str(repo/'verification/one-dimensional-20261015'))
    from independent_receipt_review import reconstruct,validate_cover_and_bounds
    raw=(candidate/'coefficients.json').read_bytes();c=json.loads(raw);rr=report_path.read_bytes();r=json.loads(rr)
    assert r['contract_id']=='ks-joint-entropy-odd-v1' and r['pde_reviewed'] is False and not r['failures']
    assert r['status']=='algebra-certified';sha=hashlib.sha256(raw).hexdigest()
    rows=[x for x in r['certificates'] if x['coefficients_sha256']==sha];assert len(rows)==1;cert=rows[0]
    assert cert['parameters']==c and cert['pde_reviewed'] is False and cert['contract_id']==r['contract_id']
    own,of=hashes((repo/'checker_odd').glob('*.py'),repo)
    shared,sf=hashes([repo/'checker'/n for n in ('__init__.py','inputs.py','bernstein.py')],repo)
    assert cert['checker_sha256']==own and cert['checker_sources_sha256']==of
    assert cert['shared_checker_sha256']==shared and cert['shared_sources_sha256']==sf
    contract_hash=hashlib.sha256((repo/'docs/contract-odd.md').read_bytes()).hexdigest();assert cert['contract_sha256']==contract_hash
    A,a,V,M,K=[F(c[x]) for x in ('alpha','a','V','M','signal_K')]
    assert 0<A<K<1 and 0<a<1<V and M>1
    cal=c['radial_calibration'];beta=F(cal['beta']);gamma=2*beta-1;assert gamma>0
    cc=cert['comparisons']
    maps={'5':([1,1],3),'7':([3,3,1],15),'9':([15,15,6,1],105)}
    assert c['dimension_bound'] in maps and cal['kind']=='odd-polynomial'
    pv,cd=maps[c['dimension_bound']];P=poly(pv);P0=P[0];W=shift(P,1);dim=int(c['dimension_bound']);m=dim-1
    H=add(W,scale(P,dim-2),scale(shift(derivative(P),1),-1))
    assert add(product(derivative(H),W),scale(product(H,derivative(W)),-1),scale(product(H,H),-1),scale(product(H,P),m),product(W,W))=={}
    assert moments(P,F(1))==cd
    Dp=add(scale(shift(P,2),2-A/2),scale(P,m),scale(H,(1-A)*m));assert all(v>0 for v in Dp.values())
    b=poly(cal['b']);ss=product(Dp,b);q=poly(cc['q_coefficients']);T=product(W,ss)
    N=add(derivative(T),scale(T,-beta),scale(derivative(derivative(W)),-1),scale(derivative(W),2*beta),scale(W,-beta*beta))
    assert add(N,scale(product(W,q),-1))=={}
    bracket=add({0:F(1)},product(product(shift(P,2),Dp),product(b,b)),scale(product(q,q),2/A))
    J=F(cd,P0*P0)*moments(product(P,bracket),gamma)
    assert F(cc['dual_norm_squared'])==J and poly(cc['gradient_polynomial'])==Dp
    assert poly(cc['kernel_P'])==P and cc['kernel_c']==cd and F(cc['kernel_normalization'])==F(cd,P0*P0)
    provenance={'kind':'separate odd-kernel normalization and exact-moment Fraction reconstruction','J':str(J),'point_evaluation_coefficient':'1','kernel_mass':'1','calibration_polynomial_residual':'0'}
    capacity=1-A/2+1/J
    margins={'kappa':K,'certified_capacity_lower':capacity,'capacity_margin':capacity-K,'kappa_minus_alpha':K-A,'signal_comparison_margin':K-1/V,'lower_density_comparison_margin':K-A/(1-(1-A)*a),'upper_density_margin':M-(1-A*a)/(1-A)}
    assert all(x>0 for x in margins.values())
    assert all(F(cc[k])==x for k,x in margins.items())
    polynomials=reconstruct(c);assert set(polynomials)=={x['name'] for x in cert['checks']};checks=[]
    for row in cert['checks']:
        check=validate_cover_and_bounds(polynomials[row['name']],row);checks.append(check);print(row['name'],check['leaves'],'PASS',flush=True)
    assert len(checks)==cert['continuous_domain_checks']==11 and sum(x['leaves'] for x in checks)==cert['subrectangles'] and max(x['depth'] for x in checks)==cert['maximum_depth']
    archive_raw=(candidate/'subdivision.json').read_bytes();archive=json.loads(archive_raw)
    assert archive=={'parameters':c,'checks':cert['checks']}
    assert cert['archived_subdivision']=={'present':True,'used_for_acceptance':False,'sha256':hashlib.sha256(archive_raw).hexdigest(),'matches_recomputed':True}
    fixed_names={'5':'d5-calibration-0825-compact.json','7':'d7-calibration-081-compact.json','9':'d9-calibration-0806-compact.json'}
    fixed_name=fixed_names[c['dimension_bound']];fixed_raw=(report_path.parent/fixed_name).read_bytes();fixed=json.loads(fixed_raw)
    assert fixed['dimension_bound']==c['dimension_bound'] and F(fixed['alpha'])==A and F(fixed['beta'])==beta
    assert poly(fixed['b'])==b and poly(fixed['q'])==q and F(fixed['J'])==J and F(fixed['K'])==capacity and F(fixed['claimed_K'])==K
    return {'reviewer':'Codex AI subagent; independently rederived analytic radial closure, separate Fraction polynomial/cover and calibration replay','status':'odd-dimensional exact receipt and AI analytic review completed','external_PDE_review':'pending','alpha':str(A),'dimension_bound':c['dimension_bound'],'hashes':{'coefficients_SHA256':sha,'checker_SHA256':own,'shared_checker_SHA256':shared,'contract_SHA256':contract_hash,'report_SHA256':hashlib.sha256(rr).hexdigest()},'calibration_review':provenance,'comparisons':{k:str(x) for k,x in margins.items()},'checks':checks,'total_leaves':sum(x['leaves'] for x in checks),'maximum_depth':max(x['depth'] for x in checks),'candidate':str(candidate.relative_to(repo)),'archived_subdivision':cert['archived_subdivision'],'fixed_calibration_artifact':fixed_name,'fixed_calibration_SHA256':hashlib.sha256(fixed_raw).hexdigest()}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('candidate',type=Path);p.add_argument('--repo',type=Path,required=True);p.add_argument('--report',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();r=review(a.repo,a.candidate,a.report);a.output.write_text(json.dumps(r,indent=2)+'\n');print('PASS',a.output)
