#!/usr/bin/env python3
"""Exact support, strict kernel, and scalar-chain checks at alpha=457/500."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


def verify(path):
    d=json.loads(path.read_text())
    assert d['schema']=='continuous-entropy-mass-dual-v1' and F(d['delta_upper'])==0
    al,a,V,M=[F(d[k]) for k in ('alpha','a','V','M')]
    assert al==F(457,500) and V==F(10445253169,10**10)
    assert a==(1-al*V)/(1-al) and 0<a<1<V<M
    states=[tuple(F(row[k]) for k in ('s','r','D_weight')) for row in d['states']]
    assert states and all(a<=s<=M and a<=r<=V and w>0 and (s-1)**2+(r-1)**2>0 for s,r,w in states)
    assert sum((w for s,r,w in states),F(0))==1
    points=[(s,r,w/((s-1)**2+(r-1)**2)) for s,r,w in states]
    events={}; signal={}; C=F(0)
    def put(table,node,x,y=F(0)):
        c,m=table.get(node,(F(0),F(0)));table[node]=(c+x,m+y)
    for s,r,y in points:
        if s!=1:
            sign=1 if s>1 else -1;c=y*sign*s*(s-1);m=-y*sign*al*(s-r)
            left,right=sorted((s,F(1)));put(events,left,c,m);put(events,right,-c,-m)
        if r!=1:
            sign=1 if r>1 else -1;z=-y*(s-r)*sign
            left,right=sorted((r,F(1)));put(signal,left,z);put(signal,right,-z)
        C+=y*(s*(s-1)*(r-1)-al*(r*r-1)*(s-r)/2)
    smin=min(s for s,r,y in points);smax=max(s for s,r,y in points)
    rmin=min(r for s,r,y in points);rmax=max(r for s,r,y in points)
    assert smin==a and rmax==V and smax==F(299,256) and rmin==F(6157,6400)
    nodes=sorted({a,F(1),M}|set(events));c=m=F(0);internal=negative=zeroends=0
    for left,right in zip(nodes,nodes[1:]):
        dc,dm=events.get(left,(F(0),F(0)));c+=dc;m+=dm
        vals=[c+m*left,c+m*right];assert all(v<=0 for v in vals)
        if smin<=left and right<=smax:
            internal+=1;assert sum(vals,F(0))<0;negative+=1;zeroends+=sum(v==0 for v in vals)
    nodes_r=sorted({a,F(1),V}|set(signal));c=F(0)
    for left,right in zip(nodes_r,nodes_r[1:]):
        c+=signal.get(left,(F(0),F(0)))[0];assert c<=0
    assert C==0
    Pbar=F(207,1000);Kbar=1-Pbar*Pbar
    assert Pbar*Pbar+2*Pbar<al/2
    raw=(Kbar-al)/(Kbar*(1-al));U=(1-al*a)/(1-al)
    assert raw<a and 1/Kbar>V and U>smax and rmin>a
    sm,sp,r=F(3,4),F(9,8),F(99,100)
    assert smin<sm<1<sp<smax and a<r<V
    low=sp*(sp-1)*(r-1)/(sp-r)
    high=-sm*(sm-1)*(r-1)/(r-sm)
    assert low==F(-1,96) and high==F(-1,128)
    # J(sm,r)>=0 forces G/c>=high; J(sp,r)>=0 forces G/c<=low.
    assert high>low
    return {'status':'PASS','certificate_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
        'alpha':str(al),'a_star':str(a),'V_star':str(V),'states':len(states),
        'density_internal_intervals':internal,'strict_density_midpoints':negative,
        'density_zero_endpoints_internal':zeroends,'potential_kernel':'0','joint_mass':'1',
        'support_s':[str(smin),str(smax)],'support_r':[str(rmin),str(rmax)],
        'raw_P_lower':str(Pbar),'Kbar':str(Kbar),'raw_floor_upper':str(raw),
        'a_minus_raw_floor_upper':str(a-raw),'raw_ceiling_lower_minus_V':str(1/Kbar-V),
        'density_ceiling_lower_minus_support_max':str(U-smax),
        'signal_support_min_minus_a':str(rmin-a),
        'flat_density_tests':[str(sm),str(sp)],'flat_signal_test':str(r),
        'forced_G_over_c_lower':str(high),'forced_G_over_c_upper':str(low),
        'scope':'exact kernel and scalar comparison checks for the stated static-comparison entropy mechanism'}

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('certificate',type=Path);parser.add_argument('--output',type=Path)
    args=parser.parse_args();result=verify(args.certificate);text=json.dumps(result,indent=2)+'\n'
    if args.output:args.output.write_text(text)
    print(text,end='')
