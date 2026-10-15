#!/usr/bin/env python3
"""AI review of the 1D ceiling, using keyed variables and exact rationals."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,hashlib
if not __debug__:
    raise RuntimeError('Run this exact review without Python optimization.')
parser=argparse.ArgumentParser();parser.add_argument('artifact',type=Path);parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
p=args.artifact;raw=p.read_bytes();d=json.loads(raw)
assert d['schema']=='joint-entropy-1d-convex-obstruction-v1'
a=F(d['alpha']);K,P,S=[F(d[k]) for k in ('square_K_upper','square_P_upper','square_S_upper')]
assert a==F(91,100) and K==F(957,1000) and 0<K<1
square_gaps={'Pbar_squared_gap':P*P-(1-K),'Sbar_comparison_gap':S*S+S-2*P-(2-a/2),'Kbar_comparison_gap':K-(1-a/2+P*(1+S))}
assert all(x>0 for x in square_gaps.values())
u=list(map(F,d['s']));v=list(map(F,d['r']))
assert all(x<y for x,y in zip(u,u[1:])) and all(x<y for x,y in zip(v,v[1:]))
assert u.count(F(1))==v.count(F(1))==1
assert 0<u[0]==v[0]<1<u[-1] and v[-1]>1
acap=(1-a/K)/(1-a)
containment={'a_inner_minus_largest_capacity':u[0]-acap,'smallest_signal_capacity_minus_V_inner':1/K-v[-1],'smallest_density_capacity_minus_M_inner':(1-a*acap)/(1-a)-u[-1]}
assert all(x>0 for x in containment.values())
total={};rhs=F(0);counts={};weights=list(map(F,d['weights']));labels=d['labels']
assert len(weights)==len(labels) and all(w>=0 for w in weights)
for label,w in zip(labels,weights):
    kind,i=label[:2];counts[kind]=counts.get(kind,0)+1;row={}
    def add(field,node,value):
        if node!=1 and value:row[field,node]=row.get((field,node),F(0))+value
    if kind=='joint':
        j=label[2];assert 0<=i<len(u) and 0<=j<len(v)
        s,r=u[i],v[j];gap=s-r
        add('h',s,-a*gap);add('hp',s,-s*((s-1)-a*gap));add('G',r,gap)
        b=-((s-1)**2+(r-1)**2)
    else:
        assert kind=='convex_up' and 0<=i<len(u)-1
        s,t=u[i:i+2];add('h',s,-1);add('h',t,1);add('hp',t,s-t);b=F(0)
    row={k:z for k,z in row.items() if z};norm=max(map(abs,row.values()),default=F(1))
    for k,z in row.items():total[k]=total.get(k,F(0))+w*z/norm
    rhs+=w*b/norm
assert all(z==0 for z in total.values()) and rhs==-1
out={'reviewer':'Codex AI subagent, shared sources; separate keyed-variable Fraction replay','status':'exact dual and comparison-scope review passed','alpha':str(a),'coefficient_SHA256':hashlib.sha256(raw).hexdigest(),'square_gaps':{k:str(z) for k,z in square_gaps.items()},'forced_rectangle_gaps':{k:str(z) for k,z in containment.items()},'dual_terms':len(weights),'constraint_types':counts,'dual_cancellation':'0','b_dot_y':str(rhs),'scope':'Every convex C1 density entropy and arbitrary anchored G under the ks-joint-entropy-1d-v1 comparison recipe, all alpha >=91/100 and <1','external_PDE_review':'pending'}
args.output.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
