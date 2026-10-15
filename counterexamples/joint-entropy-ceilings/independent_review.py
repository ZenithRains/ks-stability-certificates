#!/usr/bin/env python3
"""Independent necessary-constraint and exact-dual review, without LP libraries."""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import hashlib
import json


def insist(condition,message):
    if not condition:
        raise ValueError(message)


def review(path):
    raw=path.read_bytes();data=json.loads(raw)
    clean_schema=data.get('schema')=='joint-entropy-convex-obstruction-v1'
    alpha=Q(data['alpha']);eta=Q(str(data['eta']))
    insist(0<alpha<1 and eta in (Q(0),Q(1,4)),'parameter range')
    nodes_u=list(map(Q,data['s']));nodes_v=list(map(Q,data['r']))
    insist(all(x<y for x,y in zip(nodes_u,nodes_u[1:])),'density node ordering')
    insist(all(x<y for x,y in zip(nodes_v,nodes_v[1:])),'signal node ordering')
    insist(nodes_u.count(Q(1))==nodes_v.count(Q(1))==1,'equilibrium nodes')
    a,M=nodes_u[0],nodes_u[-1];av,V=nodes_v[0],nodes_v[-1]
    insist(a==av and 0<a<1<V and M>1,'inner rectangle')
    rad=(1+alpha*eta)**2-alpha**2
    gaps={}
    for label,target in [('signal',1/V),('density',alpha/(1-(1-alpha)*a))]:
        root=2*target-1+alpha*eta
        insist(root>0 and rad<root*root,'inner rectangle comparison containment')
        gaps[label]={'root_requirement':str(root),'required_square_minus_radicand':str(root*root-rad)}
    upper=(1-alpha*a)/(1-alpha)-M
    insist(upper>0,'inner upper density containment')
    total={};original_rhs=Q(0);convex_rhs_zero=Q(0);joint_mass=Q(0)
    counts={};positive_terms=0
    weights=list(map(Q,data['weights']));labels=data['labels']
    insist(len(weights)==len(labels)>0 and all(y>=0 for y in weights),'dual nonnegativity')
    for label,weight in zip(labels,weights):
        kind=label[0];i=label[1];counts[kind]=counts.get(kind,0)+1
        if weight:
            positive_terms+=1
        row={}
        def put(key,value):
            if key[1]==Q(1):
                return # h(1)=h'(1)=G(1)=0
            row[key]=row.get(key,Q(0))+value
            if not row[key]:
                del row[key]
        if kind=='joint':
            j=label[2]
            insist(0<=i<len(nodes_u) and 0<=j<len(nodes_v),'joint indices')
            s,r=nodes_u[i],nodes_v[j];d=s-r
            # Negative of R(s)-[alpha H(s)+G(r)](s-r).
            put(('h',s),-alpha*d)
            put(('p',s),-s*((s-1)-alpha*d))
            put(('G',r),d)
            rhs=-((s-1)**2+(r-1)**2)
            relaxed_rhs=rhs
        elif kind in ('convex_low','convex_up','derivative'):
            insist(0<=i<len(nodes_u)-1,'convexity indices')
            x,y=nodes_u[i:i+2];d=y-x
            if kind=='convex_low':
                put(('h',x),Q(1));put(('h',y),Q(-1));put(('p',x),d)
                rhs=-d*d/2;relaxed_rhs=Q(0)
            elif kind=='convex_up':
                put(('h',x),Q(-1));put(('h',y),Q(1));put(('p',y),-d)
                rhs=-d*d/2;relaxed_rhs=Q(0)
            else:
                put(('p',x),Q(1));put(('p',y),Q(-1))
                rhs=-d;relaxed_rhs=Q(0)
        elif kind=='G':
            insist(0<=i<len(nodes_v)-1,'signal indices')
            x,y=nodes_v[i:i+2];put(('G',x),Q(1));put(('G',y),Q(-1))
            rhs=-(y-x);relaxed_rhs=Q(0)
        else:
            raise ValueError('unknown row kind '+str(kind))
        normalizer=max(map(abs,row.values()),default=Q(1))
        for key,value in row.items():
            total[key]=total.get(key,Q(0))+weight*value/normalizer
        original_rhs+=weight*rhs/normalizer
        convex_rhs_zero+=weight*relaxed_rhs/normalizer
        if kind=='joint':
            joint_mass-=weight*rhs/normalizer
    insist(all(value==0 for value in total.values()),'exact dual cancellation')
    insist(original_rhs<0,'strict dual contradiction')
    insist(set(counts)<= {'joint','convex_up','convex_low','derivative'},
           'arbitrary G requires no G monotonicity rows')
    insist(convex_rhs_zero==-joint_mass<0,'convex C1 relaxed contradiction')
    if clean_schema:
        insist(set(counts)<= {'joint','convex_up'} and convex_rhs_zero==-1,
               'clean convex-function certificate normalization')
    return {'artifact':path.name,'artifact_sha256':hashlib.sha256(raw).hexdigest(),
            'alpha':str(alpha),'eta':str(eta),
            'inner_rectangle':{'a':str(a),'V':str(V),'M':str(M)},
            'containment_comparisons':gaps,'inner_upper_density_margin':str(upper),
            'density_nodes':len(nodes_u),'signal_nodes':len(nodes_v),
            'dual_terms':len(weights),'positive_dual_terms':positive_terms,'constraint_kinds':counts,
            'dual_cancellation':'exactly zero',
            'unit_curvature_b_dot_y':str(original_rhs),'convex_C1_b_dot_y':str(convex_rhs_zero),
            'joint_positive_mass':str(joint_mass),
            'scope':'convex C1 h with h(1)=h\'(1)=0, arbitrary G with G(1)=0, and positive quadratic joint margin',
            'status':'AI exact-dual and analytic-scope review passed','external_PDE_review':'pending'}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('artifacts',nargs='+',type=Path)
    p.add_argument('--output',required=True,type=Path);args=p.parse_args()
    results=[review(path) for path in args.artifacts]
    args.output.write_text(json.dumps(results,indent=2)+'\n')
    for result in results:
        print(result['artifact'],result['status'],'rows',result['dual_terms'],
              'types',result['constraint_kinds'],flush=True)
