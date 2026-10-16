#!/usr/bin/env python3
"""Direct symbolic J reconstruction and independent leaf-cover verification.

Uses archived, source-bound Fraction Bernstein arithmetic, not primal search
or the proposal's polynomial builder. The rectangle recipe is reconstructed
by generic polynomial products from the displayed definition of J.
"""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse,hashlib,json,sys
sys.set_int_max_str_digits(0)
BASE=next(candidate for parent in Path(__file__).resolve().parents for candidate in (parent,parent/'history-reconstruction') if (candidate/'verification/one-dimensional-20261015/independent_receipt_review.py').is_file())
PRIMITIVE=BASE/'verification/one-dimensional-20261015/independent_receipt_review.py'
sys.path.insert(0,str(PRIMITIVE.parent))
from independent_receipt_review import add,scale,mul,affine,validate_cover_and_bounds


def pow1(p,n):
    result=[F(1)]
    for _ in range(n):result=mul(result,p)
    return result


def controls_to_power(row,L,U):
    n=len(row)-1;t=[(1-L)/(U-L),1/(U-L)];one_minus=[1-t[0],-t[1]]
    out=[F(0)]
    for i,value in enumerate(row):out=add(out,scale(mul(pow1(t,i),pow1(one_minus,n-i)),value*comb(n,i)))
    return out


def at(p,x):return sum(v*x**i for i,v in enumerate(p))


def primitive(p,anchor,value):
    ans=[F(0)]+[v/F(i+1) for i,v in enumerate(p)]
    ans[0]=value-at(ans,anchor)
    return ans


def integrate_pieces(knots,rows):
    out=[None]*len(rows);center=knots.index(F(1))
    for indices,left_to_right in ((range(center,len(rows)),True),(range(center-1,-1,-1),False)):
        value=F(0)
        for j in indices:
            left,right=(knots[j]-1,knots[j+1]-1) if left_to_right else (knots[j+1]-1,knots[j]-1)
            out[j]=primitive(rows[j],left,value);value=at(out[j],right)
    for j in range(len(rows)-1):assert at(out[j],knots[j+1]-1)==at(out[j+1],knots[j+1]-1)
    return out


def lift(p,axis):return {(i,0) if axis==0 else (0,i):v for i,v in enumerate(p) if v}
def plus(*args):
    out={}
    for p in args:
        for key,value in p.items():out[key]=out.get(key,F(0))+value
    return {k:v for k,v in out.items() if v}
def times(p,q):
    out={}
    for (i,j),v in p.items():
        for (k,l),w in q.items():out[i+k,j+l]=out.get((i+k,j+l),F(0))+v*w
    return {k:v for k,v in out.items() if v}
def scalar(p,a):return {k:a*v for k,v in p.items() if a*v}


def recipe(data):
    alpha,a,V,M,c,delta=(F(data[k]) for k in ('alpha','a','V','M','potential_coefficient','delta'))
    assert 0<alpha<1 and 0<a<1<V<=M and c>=0 and delta>0
    n=data['degree'];assert isinstance(n,int) and 0<=n<=64
    hk=[F(v) for v in data['h_knots']];gk=[F(v) for v in data['signal_knots']]
    hr=[[F(v) for v in row] for row in data['h_Bernstein_curvatures']]
    mr=[[F(v) for v in row] for row in data['m_Bernstein_coefficients']]
    for knots,rows,upper in ((hk,hr,M),(gk,mr,V)):
        assert knots[0]==a and knots[-1]==upper and knots.count(F(1))==1
        assert all(x<y for x,y in zip(knots,knots[1:])) and len(rows)==len(knots)-1
        assert all(len(row)==n+1 and min(row)>0 for row in rows)
    N=c+sum((U-L)*sum(row)/F(len(row)) for knots,rows in ((hk,hr),(gk,mr)) for L,U,row in zip(knots,knots[1:],rows))
    assert N==1
    k=[controls_to_power(row,L,U) for L,U,row in zip(hk,hk[1:],hr)]
    m=[controls_to_power(row,L,U) for L,U,row in zip(gk,gk[1:],mr)]
    hp=integrate_pieces(hk,k);h=integrate_pieces(hk,hp)
    G=integrate_pieces(gk,[add(poly,[c*alpha,c*alpha]) for poly in m])
    one={(0,0):F(1)};q={(1,0):F(1)};z={(0,1):F(1)};s=plus(one,q);difference=plus(q,scalar(z,-1))
    checks={}
    for i,(L,U) in enumerate(zip(hk,hk[1:])):
        P=lift(hp[i],0);H=lift(h[i],0)
        for j,(l,u) in enumerate(zip(gk,gk[1:])):
            A=plus(times(times(s,q),P),
              scalar(times(plus(scalar(plus(times(s,P),scalar(H,-1)),alpha),lift(G[j],1)),difference),-1),
              scalar(times(times(s,q),z),c),scalar(plus(times(q,q),times(z,z)),-delta))
            if 1 in (L,U) and 1 in (l,u):
                assert all(i+j>=2 for i,j in A)
                Q=L-1 if U==1 else U-1;Z=l-1 if u==1 else u-1
                for tri in (0,1):
                    out={}
                    for (k,n),v in A.items():
                        key=(k+n-2,n if tri==0 else k);out[key]=out.get(key,F(0))+v*Q**k*Z**n
                    checks[f'joint_{i}_{j}_triangle{tri}']={key:v for key,v in out.items() if v}
            else:
                out={}
                for (k,n),v in A.items():
                    xx=affine([F(0)]*k+[F(1)],L-1,U-L);yy=affine([F(0)]*n+[F(1)],l-1,u-l)
                    out=plus(out,scalar(times(lift(xx,0),lift(yy,1)),v))
                checks[f'joint_{i}_{j}_rectangle']=out
    return checks,{'mass':'1','minimum_k_control':str(min(map(min,hr))),'minimum_m_control':str(min(map(min,mr))),
                   'h_segments':len(hr),'m_segments':len(mr),'degree':data['degree']}


def main():
    p=argparse.ArgumentParser();p.add_argument('candidate',type=Path);p.add_argument('receipt',type=Path);p.add_argument('--descriptor',type=Path,required=True);p.add_argument('--output',type=Path,required=True);args=p.parse_args()
    data=json.loads(args.candidate.read_text());report=json.loads(args.receipt.read_text());descriptor=json.loads(args.descriptor.read_text())
    assert F(data['alpha'])==F(descriptor['alpha']) and all(F(data[k])==F(descriptor['target'][k]) for k in ('a','V','M'))
    assert report['candidate_sha256']==hashlib.sha256(args.candidate.read_bytes()).hexdigest()
    polys,summary=recipe(data);leaf_checks={x['name']:x for x in report['checks']};assert set(polys)==set(leaf_checks)
    assert len(leaf_checks)==len(report['checks'])
    replay=[]
    for i,(name,poly) in enumerate(polys.items()):
        replay.append(validate_cover_and_bounds(poly,leaf_checks[name]))
        if i%60==0:print(i+1,'/',len(polys),'independent covers PASS',flush=True)
    result={'status':'independent direct-J full-cover research entropy passed','alpha':data['alpha'],'delta':data['delta'],**summary,
       'joint_checks':len(replay),'leaf_count':sum(x['leaves'] for x in replay),'maximum_depth':max(x['depth'] for x in replay),
       'candidate_sha256':hashlib.sha256(args.candidate.read_bytes()).hexdigest(),
       'review_source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
       'fraction_primitive_sha256':hashlib.sha256(PRIMITIVE.read_bytes()).hexdigest(),
       'descriptor_sha256':hashlib.sha256(args.descriptor.read_bytes()).hexdigest(),
       'receipt_sha256':hashlib.sha256(args.receipt.read_bytes()).hexdigest(),
       'scope':'fixed comparison rectangle continuous entropy feasibility; research replay; no frozen PDE coefficient promotion'}
    args.output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))


if __name__=='__main__':main()
