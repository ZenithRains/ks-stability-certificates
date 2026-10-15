#!/usr/bin/env python3
"""Separate Fraction reconstruction of globally normalized research witnesses.

No optimizer, author primal module, or acceptance checker is imported.  Only the
older separately implemented tensor Bernstein cover primitives are shared.
"""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse,hashlib,json,sys

if not __debug__:
    raise RuntimeError("Run without Python optimization.")


def review(repo,candidate,receipt):
    sys.path.insert(0,str(repo/'verification/one-dimensional-20261015'))
    from independent_receipt_review import add,scale,mul,affine,uni,addterm,validate_cover_and_bounds
    raw=candidate.read_bytes();data=json.loads(raw);rr=receipt.read_bytes();report=json.loads(rr)
    assert report['status']=='research fixed entropy exact full-cover passed'
    assert report['candidate_sha256']==hashlib.sha256(raw).hexdigest()
    alpha,a,V,M,c,delta=(F(data[k]) for k in ('alpha','a','V','M','potential_coefficient','delta'))
    assert 0<alpha<1 and 0<a<1<V<=M and c>=0 and delta>0
    hk=list(map(F,data['h_knots']));gk=list(map(F,data['signal_knots']))
    assert hk[0]==gk[0]==a and hk[-1]==M and gk[-1]==V
    assert hk.count(F(1))==gk.count(F(1))==1
    assert all(x<y for x,y in zip(hk,hk[1:])) and all(x<y for x,y in zip(gk,gk[1:]))
    hr=[list(map(F,row)) for row in data['h_Bernstein_curvatures']]
    mr=[list(map(F,row)) for row in data['m_Bernstein_coefficients']]
    assert len(hr)==len(hk)-1 and len(mr)==len(gk)-1
    assert all(len(row)==data['degree']+1 for row in hr+mr)
    assert min(v for row in hr+mr for v in row)>0
    mass=c+sum(((R-L)*sum(row)/len(row) for nodes,rows in [(hk,hr),(gk,mr)]
                for L,R,row in zip(nodes,nodes[1:],rows)),F(0))
    assert mass==1 and F(report['normalization'])==1
    assert F(report['minimum_k_control'])==min(v for row in hr for v in row)
    assert F(report['minimum_m_control'])==min(v for row in mr for v in row)
    def bernstein_power(row):
        n=len(row)-1
        return [sum((row[i]*comb(n,i)*comb(n-i,k-i)*(-1)**(k-i)
                     for i in range(k+1)),F(0)) for k in range(n+1)]
    def physical(nodes,rows):
        return [affine(bernstein_power(row),-(L-1)/(R-L),1/(R-L))
                for L,R,row in zip(nodes,nodes[1:],rows)]
    cv=physical(hk,hr);mm=physical(gk,mr)
    def evaluate(p,x):return sum((v*x**j for j,v in enumerate(p)),F(0))
    def anchored(p,x,value):
        out=[F(0)]+[v/F(j+1) for j,v in enumerate(p)]
        out[0]=value-evaluate(out,x)
        return out
    def integrate(nodes,rows):
        result=[None]*len(rows);middle=nodes.index(F(1))
        for indices,side in [(range(middle,len(rows)),0),(range(middle-1,-1,-1),1)]:
            value=F(0)
            for j in indices:
                result[j]=anchored(rows[j],nodes[j+side]-1,value)
                value=evaluate(result[j],nodes[j+1-side]-1)
        for j in range(len(result)-1):
            point=nodes[j+1]-1
            assert evaluate(result[j],point)==evaluate(result[j+1],point)
        assert evaluate(result[middle-1],F(0))==evaluate(result[middle],F(0))==0
        return result
    hp=integrate(hk,cv);h=integrate(hk,hp)
    G=integrate(gk,[add(m,[c*alpha,c*alpha]) for m in mm])
    def rectangle(poly,L,R,l,u):
        out={}
        for (i,j),v in poly.items():
            for k in range(i+1):
                for n in range(j+1):
                    addterm(out,k,n,v*comb(i,k)*(L-1)**(i-k)*(R-L)**k
                            *comb(j,n)*(l-1)**(j-n)*(u-l)**n)
        return out
    polys={}
    for i,(L,R,hh,pp) in enumerate(zip(hk,hk[1:],h,hp)):
        H=add(mul([F(1),F(1)],pp),scale(hh,-1))
        reaction=mul([F(0),F(1),F(1)],pp)
        for j,(l,u,gg) in enumerate(zip(gk,gk[1:],G)):
            joint=uni(reaction)
            for k,v in enumerate(H):
                addterm(joint,k+1,0,-alpha*v);addterm(joint,k,1,alpha*v)
            for k,v in enumerate(gg):
                addterm(joint,1,k,-v);addterm(joint,0,k+1,v)
            addterm(joint,1,1,c);addterm(joint,2,1,c)
            addterm(joint,2,0,-delta);addterm(joint,0,2,-delta)
            if F(1) in (L,R) and F(1) in (l,u):
                assert all(k+n>=2 for k,n in joint)
                Q=L-1 if R==1 else R-1;Z=l-1 if u==1 else u-1
                for triangle in (0,1):
                    poly={}
                    for (k,n),v in joint.items():
                        addterm(poly,k+n-2,n if triangle==0 else k,v*Q**k*Z**n)
                    polys[f'joint_{i}_{j}_triangle{triangle}']=poly
            else:polys[f'joint_{i}_{j}_rectangle']=rectangle(joint,L,R,l,u)
    checks=report['checks']
    assert [x['name'] for x in checks]==list(polys)
    summary=[]
    for j,row in enumerate(checks):
        summary.append(validate_cover_and_bounds(polys[row['name']],row))
        if j%300==0:print(j+1,'/',len(checks),'PASS',flush=True)
    assert len(summary)==report['joint_checks']==len(hr)*len(mr)+4
    assert sum(x['leaves'] for x in summary)==report['leaf_count']
    assert max(x['depth'] for x in summary)==report['maximum_depth']
    established=json.loads((repo/'certificates-piecewise-1d/one-d-09125/coefficients.json').read_text())
    samebox=all(data[k]==established[k] for k in ('alpha','a','V','M'))
    return {'reviewer':'Codex AI subagent; separate physical Bernstein-power construction, anchor integration and complete Fraction cover replay',
            'status':'independent exact globally normalized primal lower bound passed',
            'external_PDE_review':'pending','candidate_SHA256':hashlib.sha256(raw).hexdigest(),
            'report_SHA256':hashlib.sha256(rr).hexdigest(),'alpha':str(alpha),
            'global_mass':str(mass),'normalized_delta':str(delta),
            'h_segments':len(hr),'signal_segments':len(mr),'curvature_degree':data['degree'],
            'all_curvature_Bernstein_controls_positive':True,
            'all_modified_multiplier_Bernstein_controls_positive':True,
            'anchored_primitive_continuity':'exact h,hprime,G at every knot',
            'closed_equilibrium_triangles':'all eight directional triangles divided exactly by rho squared',
            'joint_checks':len(summary),'cover_leaves':sum(x['leaves'] for x in summary),
            'maximum_depth':max(x['depth'] for x in summary),
            'same_box_as_previously_certified_09125':samebox,
            'current_frozen_contract_acceptance_claim':False,
            'scope':'Research lower bound on this fixed continuous optimization problem; no new alpha endpoint',
            'checks':summary}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('candidate',type=Path);p.add_argument('--receipt',type=Path,required=True)
    p.add_argument('--repo',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    args=p.parse_args();result=review(args.repo,args.candidate,args.receipt)
    args.output.write_text(json.dumps(result,indent=2)+'\n');print('PASS',args.output)
