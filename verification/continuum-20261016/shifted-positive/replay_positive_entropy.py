#!/usr/bin/env python3
"""Fixed normalized research witness, exact Fraction full-rectangle replay.

The independent archived Fraction polynomial/Bernstein primitives are reused;
no search or canonical acceptance module is imported. This research verifier
does not alter a repository contract or assert optimality.
"""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import argparse,hashlib,json,sys,time

HERE=Path(__file__).resolve().parent
def repository_root():
    for parent in [HERE,*HERE.parents]:
        for candidate in [parent,parent/'history-reconstruction']:
            if (candidate/'verification/one-dimensional-20261015/independent_receipt_review.py').is_file():
                return candidate
    raise RuntimeError('repository Fraction primitives were not found')
REPO=repository_root()
sys.path.insert(0,str(REPO/'verification/one-dimensional-20261015'))
from independent_receipt_review import add,scale,mul,diff,affine,uni,addterm,bernstein,halves

def evaluate(p,x):return sum((v*x**j for j,v in enumerate(p)),F(0))
def integral(p):return [F(0)]+[v/F(j+1) for j,v in enumerate(p)]
def anchored(p,x,value):
    z=integral(p);z[0]+=value-evaluate(z,x);return z
def bernstein_power(row):
    n=len(row)-1;out=[F(0)]*(n+1)
    for i,b in enumerate(row):
        for j in range(n-i+1):out[i+j]+=b*comb(n,i)*comb(n-i,j)*(-1)**j
    return out

def fix(report,output,delta):
    r=json.loads(report.read_text());box=r['box'];hk=list(map(F,r['h_knots']));gk=list(map(F,r['signal_knots']));n=r['degree']+1;nh=(len(hk)-1)*n;ng=(len(gk)-1)*n;D=10**14
    x=[F(round(v*D),D) for v in r['solution'][:-1]]
    if min(x[:-1])<=0:raise ValueError('rounded nonpositive shape coefficient')
    N=sum(((U-L)*sum(x[j*n:(j+1)*n])/n for j,(L,U) in enumerate(zip(hk,hk[1:]))),F(0))+sum(((U-L)*sum(x[nh+j*n:nh+(j+1)*n])/n for j,(L,U) in enumerate(zip(gk,gk[1:]))),F(0))+x[-1]
    x=[v/N for v in x]
    data={'scope':'research entropy only, fixed exact rectangle; no optimum claim','alpha':box['alpha'],'a':box['a'],'V':box['V'],'M':box['M'],'normalization':'integral k + integral m + c =1','degree':r['degree'],'h_knots':r['h_knots'],'signal_knots':r['signal_knots'],'h_Bernstein_curvatures':[[str(v) for v in x[j*n:(j+1)*n]] for j in range(len(hk)-1)],'m_Bernstein_coefficients':[[str(v) for v in x[nh+j*n:nh+(j+1)*n]] for j in range(len(gk)-1)],'potential_coefficient':str(x[-1]),'delta':str(delta),'numerical_report_sha256':hashlib.sha256(report.read_bytes()).hexdigest()}
    output.write_text(json.dumps(data,indent=2)+'\n');return data

def structural_guards(data):
    """Reject malformed domains before constructing polynomial cells."""
    def rational(value):
        if not isinstance(value,str):raise ValueError('rational values must be exact strings')
        return F(value)
    alpha,a,V,M=map(rational,(data['alpha'],data['a'],data['V'],data['M']))
    if not (0<alpha<1 and 0<a<1<V<=M):raise ValueError('parameter/domain ordering')
    degree=data['degree']
    if type(degree) is not int or degree<0 or degree>64:raise ValueError('degree bounds')
    for key,rows_key,lo,hi in [('h_knots','h_Bernstein_curvatures',a,M),('signal_knots','m_Bernstein_coefficients',a,V)]:
        knots=data[key];rows=data[rows_key]
        if not isinstance(knots,list) or not isinstance(rows,list) or len(knots)<3:raise ValueError('knots/rows schema')
        knots=list(map(rational,knots))
        if knots[0]!=lo or knots[-1]!=hi:raise ValueError('full declared domain endpoints')
        if sum(x==1 for x in knots)!=1 or any(x>=y for x,y in zip(knots,knots[1:])):raise ValueError('strict knots and unique anchor')
        if len(rows)!=len(knots)-1:raise ValueError('all segments must have coefficient rows')
        if any(not isinstance(row,list) or len(row)!=degree+1 for row in rows):raise ValueError('row degree mismatch')
        for row in rows:
            if any(rational(v)<=0 for v in row):raise ValueError('strict positive shape controls')
    if rational(data['potential_coefficient'])<0 or rational(data['delta'])<=0:raise ValueError('potential/margin sign')
    return True

def polynomials(data):
    structural_guards(data)
    alpha,c,delta=map(F,(data['alpha'],data['potential_coefficient'],data['delta']));hk=list(map(F,data['h_knots']));gk=list(map(F,data['signal_knots']))
    hr=[list(map(F,row)) for row in data['h_Bernstein_curvatures']];mr=[list(map(F,row)) for row in data['m_Bernstein_coefficients']]
    N=sum(((U-L)*sum(row)/len(row) for L,U,row in zip(hk,hk[1:],hr)),F(0))+sum(((U-L)*sum(row)/len(row) for L,U,row in zip(gk,gk[1:],mr)),F(0))+c
    if N!=1 or min(v for row in hr+mr for v in row)<=0 or c<0 or delta<=0:raise ValueError('normalization or strict positivity')
    cv=[affine(bernstein_power(row),-(L-1)/(U-L),1/(U-L)) for L,U,row in zip(hk,hk[1:],hr)];mm=[affine(bernstein_power(row),-(L-1)/(U-L),1/(U-L)) for L,U,row in zip(gk,gk[1:],mr)]
    def parts(knots,curvature):
        P=[None]*len(curvature);H=[None]*len(curvature);k=knots.index(F(1))
        for direction,inds in [(1,range(k,len(P))),(-1,range(k-1,-1,-1))]:
            pv=hv=F(0)
            for j in inds:
                anchor=knots[j if direction==1 else j+1]-1;end=knots[j+1 if direction==1 else j]-1
                P[j]=anchored(curvature[j],anchor,pv);H[j]=anchored(P[j],anchor,hv);pv=evaluate(P[j],end);hv=evaluate(H[j],end)
        return P,H
    hp,h=parts(hk,cv);G,_=parts(gk,[add(m,[c*alpha,c*alpha]) for m in mm])
    for knots,P,H in [(hk,hp,h)]:
        for j in range(len(P)-1):
            x=knots[j+1]-1;assert evaluate(P[j],x)==evaluate(P[j+1],x) and evaluate(H[j],x)==evaluate(H[j+1],x)
    for j in range(len(G)-1):assert evaluate(G[j],gk[j+1]-1)==evaluate(G[j+1],gk[j+1]-1)
    checks={}
    def rectangle(P,L,Q,l,Z):
        out={}
        for (i,j),v in P.items():
            for k in range(i+1):
                for n in range(j+1):addterm(out,k,n,v*comb(i,k)*L**(i-k)*Q**k*comb(j,n)*l**(j-n)*Z**n)
        return out
    for i,(L,U,hh,pp) in enumerate(zip(hk,hk[1:],h,hp)):
        H=add(mul([F(1),F(1)],pp),scale(hh,-1));R=mul([F(0),F(1),F(1)],pp)
        for j,(l,u,gg) in enumerate(zip(gk,gk[1:],G)):
            P=uni(R)
            for k,v in enumerate(H):addterm(P,k+1,0,-alpha*v);addterm(P,k,1,alpha*v)
            for k,v in enumerate(gg):addterm(P,1,k,-v);addterm(P,0,k+1,v)
            addterm(P,1,1,c);addterm(P,2,1,c);addterm(P,2,0,-delta);addterm(P,0,2,-delta)
            if 1 in (L,U) and 1 in (l,u):
                assert all(k+n>=2 for k,n in P);Q=L-1 if U==1 else U-1;Z=l-1 if u==1 else u-1
                for tri in [0,1]:
                    out={}
                    for (k,n),v in P.items():addterm(out,k+n-2,n if tri==0 else k,v*Q**k*Z**n)
                    checks[f'joint_{i}_{j}_triangle{tri}']=out
            else:checks[f'joint_{i}_{j}_rectangle']=rectangle(P,L-1,U-L,l-1,u-l)
    return checks,{'normalization':str(N),'minimum_k_control':str(min(v for row in hr for v in row)),'minimum_m_control':str(min(v for row in mr for v in row)),'h_segments':len(hr),'signal_segments':len(mr)}

def certify(poly,name,maxdepth=28):
    root=bernstein(poly);stack=[(root,(F(0),F(1),F(0),F(1)),0)];leaves=[]
    while stack:
        matrix,box,depth=stack.pop();low=min(map(min,matrix));high=max(map(max,matrix))
        if low>=0:leaves.append({'box':list(map(str,box)),'minimum':str(low),'depth':depth});continue
        corners=[(matrix[0][0],box[0],box[2]),(matrix[-1][0],box[1],box[2]),(matrix[0][-1],box[0],box[3]),(matrix[-1][-1],box[1],box[3])]
        negative=min(corners)
        if negative[0]<0:raise ValueError(json.dumps({'check':name,'status':'exact_negative_point','point':[str(negative[1]),str(negative[2])],'value':str(negative[0]),'box':list(map(str,box))}))
        if high<0:raise ValueError(f'{name}: exact-negative box {box}')
        if depth>=maxdepth:raise ValueError(f'{name}: unresolved box {box} depth {depth}')
        axis=depth%2;a,b,c,d=box
        pair=halves(matrix,axis)
        if axis==0:mid=(a+b)/2;boxes=[(a,mid,c,d),(mid,b,c,d)]
        else:mid=(c+d)/2;boxes=[(a,b,c,mid),(a,b,mid,d)]
        for child,subbox in zip(pair,boxes):stack.append((child,subbox,depth+1))
        if len(stack)+len(leaves)>100000:raise ValueError('proof leaf budget')
    return {'name':name,'degrees':[len(root)-1,len(root[0])-1],'leaves':leaves}

def replay(candidate,output):
    started=time.time();raw=candidate.read_bytes();data=json.loads(raw);polys,summary=polynomials(data);checks=[]
    for i,(name,poly) in enumerate(polys.items()):
        try:checks.append(certify(poly,name))
        except ValueError as error:
            try:failure=json.loads(str(error))
            except json.JSONDecodeError:failure={'status':'unresolved','message':str(error),'check':name}
            output.write_text(json.dumps({'status':'research fixed entropy replay failed','candidate_sha256':hashlib.sha256(raw).hexdigest(),'failure':failure},indent=2)+'\n');print(json.dumps(failure),flush=True);raise
        if i%60==0:print(i+1,'/',len(polys),name,'PASS',flush=True)
    result={'status':'research fixed entropy exact full-cover passed','candidate_sha256':hashlib.sha256(raw).hexdigest(),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'fraction_primitives_sha256':hashlib.sha256((REPO/'verification/one-dimensional-20261015/independent_receipt_review.py').read_bytes()).hexdigest(),'alpha':data['alpha'],'delta':data['delta'],**summary,'joint_checks':len(checks),'leaf_count':sum(len(x['leaves']) for x in checks),'maximum_depth':max(l['depth'] for x in checks for l in x['leaves']),'elapsed_seconds':time.time()-started,'checks':checks}
    output.write_text(json.dumps(result,indent=2)+'\n');print('EXACT PASS',result['delta'],result['leaf_count'],result['maximum_depth'],flush=True);return result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fix',type=Path);p.add_argument('--delta',type=F);p.add_argument('--candidate',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    if a.fix:fix(a.fix,a.candidate,a.delta)
    replay(a.candidate,a.output)
