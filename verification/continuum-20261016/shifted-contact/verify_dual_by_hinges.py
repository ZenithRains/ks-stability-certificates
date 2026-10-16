#!/usr/bin/env python3
"""Reconstruct the weak dual by inserting anchored hinge functions into J.

No project checker, optimizer, or precomputed kernel expression is imported.
Both traces at every knot are tested; intervals use their affine structure.
"""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.set_int_max_str_digits(0)


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def joint(alpha, s, r, h, hp, G, c):
    return s*(s-1)*hp-(alpha*(s*hp-h)+G)*(s-r)+c*s*(s-1)*(r-1)


def read(data):
    require(set(data)=={'schema','alpha','a','V','M','states','delta_upper'}, 'fields')
    require(data['schema']=='continuous-entropy-mass-dual-v1','schema')
    alpha,a,V,M=(Q(data[k]) for k in ('alpha','a','V','M'))
    require(0<alpha<1 and 0<a<1<V<=M,'box')
    require(Q(data['delta_upper'])==0, 'zero claim')
    terms=[]
    for row in data['states']:
        require(set(row)=={'s','r','D_weight'},'state fields')
        s,r,w=(Q(row[k]) for k in ('s','r','D_weight'))
        require(a<=s<=M and a<=r<=V and w>0,'support and positivity')
        W=(s-1)**2+(r-1)**2
        require(W>0, 'positive W')
        terms.append((s,r,w/W))
    require(sum(y*((s-1)**2+(r-1)**2) for s,r,y in terms)==1,'normalization')
    return alpha,a,V,M,terms


def inspect(data):
    alpha,a,V,M,terms=read(data)
    traces=[]
    for kind,end,index in [('density',M,0),('signal',V,1)]:
        nodes=sorted({a,Q(1),end,*[row[index] for row in terms]})
        for lo,hi in zip(nodes,nodes[1:]):
            mid=(lo+hi)/2
            for t,side in ((lo,'right'),(hi,'left')):
                total=Q(0)
                for s,r,y in terms:
                    if kind=='density':
                        # The midpoint chooses the active affine piece at a trace.
                        hp=Q(int(s>mid)-int(1>mid))
                        h=hp*(s-t)
                        total+=y*joint(alpha,s,r,h,hp,Q(0),Q(0))
                    else:
                        G=Q(int(r>mid)-int(1>mid))
                        total+=y*joint(alpha,s,r,Q(0),Q(0),G,Q(0))
                traces.append((kind,t,side,total))
    C=sum(y*joint(alpha,s,r,Q(0),Q(0),alpha*(r*r-1)/2,Q(1)) for s,r,y in terms)
    bad=[(kind,str(t),side,str(value)) for kind,t,side,value in traces if value>0]
    require(not bad, 'positive hinge trace: '+str(bad[:1]))
    require(C==0,'potential kernel must vanish exactly')
    return {'states':len(terms),'density_traces':sum(x[0]=='density' for x in traces),
            'signal_traces':sum(x[0]=='signal' for x in traces),
            'positive_traces':0,'exact_zero_traces':sum(x[3]==0 for x in traces),
            'potential_kernel':'0','dual_W_mass':'1',
            'support':{'s_min':str(min(t[0] for t in terms)), 's_max':str(max(t[0] for t in terms)),
                       'r_min':str(min(t[1] for t in terms)), 'r_max':str(max(t[1] for t in terms))},
            'characteristic_gap':str((1-alpha*V)/(1-alpha)-a)}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('artifact',type=Path)
    parser.add_argument('--descriptor',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();data=json.loads(args.artifact.read_text())
    desc=json.loads(args.descriptor.read_text())
    require(data['alpha']==desc['alpha'], 'descriptor alpha')
    require(all(Q(data[k])==Q(desc['target'][k]) for k in ('a','V','M')), 'descriptor box')
    report=inspect(data)
    controls=[]
    # These malformed controls fail before kernel arithmetic.
    for name,field,value in [('negative mass','D_weight','-1'),('outside support','s','0'),
                             ('wrong normalization','D_weight','1')]:
        modified=json.loads(json.dumps(data));modified['states'][0][field]=value
        try: read(modified)
        except ValueError as exc: controls.append({'name':name,'status':'rejected','reason':str(exc)})
        else: raise RuntimeError('control accepted: '+name)
    modified=json.loads(json.dumps(data));modified['states'][0]['s']=data['a']
    # Exactly exhibit the now-positive first density-kernel right trace.
    alpha,a,V,M,terms=read(modified)
    next_s=min(s for s,r,y in terms if s>a)
    midpoint=(a+next_s)/2
    first_trace=sum(y*joint(alpha,s,r,Q(int(s>midpoint)-int(1>midpoint))*(s-a),
                           Q(int(s>midpoint)-int(1>midpoint)),Q(0),Q(0)) for s,r,y in terms)
    require(first_trace>0, 'a-boundary mutation must have positive first trace')
    controls.append({'name':'move characteristic support to density boundary',
                     'status':'rejected','reason':'strictly positive first density trace',
                     'positive_trace_decimal_diagnostic':float(first_trace)})
    report.update({'status':'independently accepted exact fixed-rectangle zero dual',
                   'method':'substitute anchored density hinges and signal steps directly into J',
                   'all_interval_one_sided_traces_nonpositive':True,
                   'comparison_descriptor_matches':True,'controls':controls,
                   'artifact_sha256':sha256(args.artifact.read_bytes()).hexdigest(),
                   'descriptor_sha256':sha256(args.descriptor.read_bytes()).hexdigest(),
                   'review_source_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
                   'scope':'fixed rectangle convex anchored entropy class; external PDE review pending'})
    args.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
