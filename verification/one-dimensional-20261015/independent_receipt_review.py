#!/usr/bin/env python3
"""Independent rational reconstruction and validation of a reported Bernstein cover.

Uses Python's Fraction and the Legendre recurrence; imports no project checker
or symbolic algebra library. The report proposes boxes, while this script checks
their coverage, polynomial bounds, and all reported hash bindings.
"""
import argparse
import hashlib
import json
from fractions import Fraction as F
from functools import lru_cache
from math import comb
from pathlib import Path

if not __debug__:
    raise RuntimeError('Run this independent review without Python optimization.')


def add(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else F(0)) +
            (q[i] if i < len(q) else F(0)) for i in range(n)]


def scale(p, a):
    return [a * b for b in p]


def mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def diff(p):
    return [i * p[i] for i in range(1, len(p))] or [F(0)]


def affine(p, a, b):
    """p(a+b*x), by Horner's rule."""
    r = [F(0)]
    for c in reversed(p):
        r = add(mul(r, [a, b]), [c])
    return r


def legendre_sum(nums, den, a, b):
    L0 = [F(1)]
    out = scale(L0, F(nums[0], den))
    if len(nums) == 1:
        return out
    L1 = [a, b]
    out = add(out, scale(L1, F(nums[1], den)))
    for j in range(1, len(nums) - 1):
        L2 = scale(add(scale(mul([a, b], L1), 2*j+1),
                       scale(L0, -j)), F(1, j+1))
        out = add(out, scale(L2, F(nums[j+1], den)))
        L0, L1 = L1, L2
    return out


def uni(p):
    return {(i, 0): a for i, a in enumerate(p) if a}


def addterm(poly, i, j, a):
    poly[i, j] = poly.get((i, j), F(0)) + a
    if not poly[i, j]:
        del poly[i, j]


def reconstruct(c):
    A,a,V,M,delta,hc,gc = [F(c[k]) for k in
        ('alpha','a','V','M','delta','h_convexity','G_derivative')]
    D=c['denominator']
    hm=[F(0), F(0)]+legendre_sum(c['lo'],D,-1,-2/(1-a))
    hp=[F(0), F(0)]+legendre_sum(c['hi'],D,-1,2/(M-1))
    G=[F(0)]+legendre_sum(c['G'],D,2*(1-a)/(V-a)-1,2/(V-a))
    checks={}
    for name,h,Q,sgn in [('low',hm,1-a,-1),('high',hp,M-1,1)]:
        assert h[0] == h[1] == 0 and 2*h[2] == 1
        convex=affine(diff(diff(h)),0,sgn*Q)
        convex[0]-=hc
        checks['convex_'+name]=uni(convex)
        H=add(mul([F(1),F(1)],diff(h)),scale(h,-1))
        R=mul([F(0),F(1),F(1)],diff(h))
        P=uni(R)
        for i,x in enumerate(H):
            addterm(P,i+1,0,-A*x)
            addterm(P,i,1,A*x)
        for j,x in enumerate(G):
            addterm(P,1,j,-x)
            addterm(P,0,j+1,x)
        addterm(P,2,0,-delta)
        addterm(P,0,2,-delta)
        assert all(i+j >= 2 for i,j in P)
        for signal,Z,ssgn in [('low',1-a,-1),('high',V-1,1)]:
            for t in range(2):
                p={}
                for (i,j),x in P.items():
                    addterm(p,i+j-2,j if t==0 else i,x*(sgn*Q)**i*(ssgn*Z)**j)
                checks[f'P_{name}_{signal}_triangle{t}']=p
    gp=affine(diff(G),a-1,V-a)
    gp[0]-=gc
    checks['G_increasing']=uni(gp)
    return checks


def bernstein(poly):
    nx=max(i for i,j in poly);ny=max(j for i,j in poly)
    power=[[poly.get((i,j),F(0)) for j in range(ny+1)] for i in range(nx+1)]
    # Basis conversion in each coordinate, independently derived from
    # x^k=sum_{i>=k} C(i,k)/C(n,k) * B_i^n(x).
    intermediate=[[sum((power[k][j]*F(comb(i,k),comb(nx,k)) for k in range(i+1)),F(0))
                   for j in range(ny+1)] for i in range(nx+1)]
    return tuple(tuple(sum((intermediate[i][k]*F(comb(j,k),comb(ny,k))
                            for k in range(j+1)),F(0))
                       for j in range(ny+1)) for i in range(nx+1))


def curve_halves(v):
    level=list(v); L=[level[0]];R=[level[-1]]
    while len(level)>1:
        level=[(level[i]+level[i+1])/2 for i in range(len(level)-1)]
        L.append(level[0]);R.append(level[-1])
    return tuple(L),tuple(reversed(R))


def halves(matrix,axis):
    if axis==1:
        rows=[curve_halves(v) for v in matrix]
        return tuple(v[0] for v in rows),tuple(v[1] for v in rows)
    transposed=tuple(zip(*matrix))
    a,b=halves(transposed,1)
    return tuple(zip(*a)),tuple(zip(*b))


def validate_cover_and_bounds(poly,check):
    root=bernstein(poly)
    assert check['degrees']==[len(root)-1,len(root[0])-1]
    boxes=[tuple(F(v) for v in leaf['box']) for leaf in check['leaves']]
    area=F(0)
    for a,b,c,d in boxes:
        assert 0<=a<b<=1 and 0<=c<d<=1
        area+=(b-a)*(d-c)
    assert area==1
    for i,(a,b,c,d) in enumerate(boxes):
        for e,f,g,h in boxes[i+1:]:
            assert min(b,f)<=max(a,e) or min(d,h)<=max(c,g)
    # Closed subrectangles, contained in [0,1]^2, disjoint interiors, total
    # area one: a finite union covers the whole square, including boundaries.
    cache={(F(0),F(1),F(0),F(1)):(root,0)}
    def on_box(target):
        box=(F(0),F(1),F(0),F(1)); matrix=root;depth=0
        while box!=target:
            a,b,c,d=box; e,f,g,h=target
            axis=0 if (e,f)!=(a,b) else 1
            mid=(a+b)/2 if axis==0 else (c+d)/2
            if axis==0:
                assert f<=mid or e>=mid
                child=(a,mid,c,d) if f<=mid else (mid,b,c,d)
                side=0 if f<=mid else 1
            else:
                assert h<=mid or g>=mid
                child=(a,b,c,mid) if h<=mid else (a,b,mid,d)
                side=0 if h<=mid else 1
            if child not in cache:
                pair=halves(matrix,axis)
                cache[child]=(pair[side],depth+1)
            matrix,depth=cache[child];box=child
        return matrix,depth
    bound=[]
    for box,leaf in zip(boxes,check['leaves']):
        matrix,depth=on_box(box)
        minimum=min(map(min,matrix))
        assert minimum>=0 and minimum==F(leaf['minimum'])
        assert depth==leaf['depth']
        bound.append(minimum)
    return {'name':check['name'],'leaves':len(boxes),'minimum':str(min(bound)),
            'depth':max(leaf['depth'] for leaf in check['leaves'])}


def review(repo,candidate,report_path=None):
    raw=(candidate/'coefficients.json').read_bytes();c=json.loads(raw)
    report_raw=(report_path or candidate/'report.json').read_bytes();report=json.loads(report_raw)
    assert report['contract_id']=='ks-joint-entropy-v1' and not report['failures']
    assert report['status']=='algebra-certified' and report['pde_reviewed'] is False
    coefficient_hash=hashlib.sha256(raw).hexdigest()
    matching=[cert for cert in report['certificates']
              if cert['coefficients_sha256']==coefficient_hash]
    assert len(matching)==1, 'expected exactly one matching certificate hash in report'
    cert=matching[0]
    assert cert['contract_id']=='ks-joint-entropy-v1'
    assert cert['certificate']==candidate.name
    assert cert['parameters']==c and cert['alpha_max']==c['alpha']
    assert cert['dimension_bound']==c['dimension_bound']
    assert cert['status']=='algebra-certified' and cert['pde_reviewed'] is False
    digest=hashlib.sha256()
    for p in sorted((repo/'checker').glob('*.py')):
        digest.update(p.name.encode());digest.update(b'\0');digest.update(p.read_bytes())
    hashes={'coefficients_sha256':coefficient_hash,
            'checker_sha256':digest.hexdigest(),
            'contract_sha256':hashlib.sha256((repo/'docs/contract.md').read_bytes()).hexdigest()}
    assert all(cert[k]==v for k,v in hashes.items())
    A,a,V,M=[F(c[k]) for k in ('alpha','a','V','M')]
    eta=F(0) if c['dimension_bound']=='all' else F(1,4)
    b=1-A+A*eta;S=(1+A*eta)**2-A*A
    assert 0<A<1 and 0<a<1 and V>1 and M>1 and b>0 and S>0
    assert S==b*(b+2*A) # square root in either formula for r agrees
    # Rational signs prove 0<kappa<1 without floating-point sqrt.
    assert 1-A*eta>0 and S<(1+A*eta)**2
    targets={'signal':1/V,'density_lower':A/(1-(1-A)*a)}
    margins={}
    for name,k in targets.items():
        required=2*k-1+A*eta
        assert required<0 or S>required*required
        margins[name]={'required_sqrt':str(required),'radicand_minus_square':str(S-required*required)}
    upper=M-(1-A*a)/(1-A);assert upper>0
    polynomials=reconstruct(c)
    assert set(polynomials)=={z['name'] for z in cert['checks']}
    checks=[]
    for z in cert['checks']:
        check=validate_cover_and_bounds(polynomials[z['name']],z)
        checks.append(check)
        print(z['name'],check['leaves'],'PASS',flush=True)
    assert len(checks)==cert['continuous_domain_checks']==11
    assert sum(z['leaves'] for z in checks)==cert['subrectangles']
    assert max(z['depth'] for z in checks)==cert['maximum_depth']
    try:
        candidate_label=str(candidate.resolve().relative_to(repo.resolve()))
    except ValueError:
        candidate_label=str(candidate)
    return {'candidate':candidate_label,'reviewer':'Codex AI subagent; shared source, separate Fraction implementation',
            'status':'AI analytic and rational receipt review completed',
            'external_pde_review':'pending','hashes':hashes,
            'report_sha256':hashlib.sha256(report_raw).hexdigest(),
            'alpha':str(A),'eta':str(eta),'b':str(b),'S':str(S),
            'comparisons':margins,'upper_density_margin':str(upper),'checks':checks}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('candidate',type=Path)
    p.add_argument('--repo',type=Path,required=True,help='repository root used to verify source and contract hashes')
    p.add_argument('--report',type=Path)
    p.add_argument('--out',type=Path,required=True);args=p.parse_args()
    result=review(args.repo,args.candidate,args.report)
    args.out.write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',args.out,flush=True)
