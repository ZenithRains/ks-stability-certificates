#!/usr/bin/env python3
"""Independent contact closure: direct-J hinge events and polynomial identity."""
from fractions import Fraction as Q
from pathlib import Path
import argparse, json, hashlib
from verify_dual_by_hinges import read,joint,require


def add(p,q):
    z=[Q(0)]*max(len(p),len(q))
    for i,x in enumerate(p):z[i]+=x
    for i,x in enumerate(q):z[i]+=x
    return z


def scale(p,c):return [c*x for x in p]


def mul(p,q):
    z=[Q(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):z[i+j]+=x*y
    return z


def power(p,n):
    z=[Q(1)]
    for _ in range(n):z=mul(z,p)
    return z


def run(path):
    data=json.loads(path.read_text());alpha,a,V,M,terms=read(data)
    lo=min(s for s,r,y in terms);hi=max(s for s,r,y in terms)
    events={}
    for s,r,y in terms:
        hp=Q(1 if s>1 else -1 if s<1 else 0)
        # On its active cell a unit hinge has h=hp*(s-t).
        A0=y*joint(alpha,s,r,hp*s,hp,Q(0),Q(0))
        A1=y*joint(alpha,s,r,hp*(s-1),hp,Q(0),Q(0))
        for knot,sgn in ((min(s,Q(1)),1),(max(s,Q(1)),-1)):
            old=events.get(knot,(Q(0),Q(0)))
            events[knot]=(old[0]+sgn*A0,old[1]+sgn*(A1-A0))
    knots=sorted(events);c0=c1=Q(0);strict=0
    for left,right in zip(knots,knots[1:]):
        x,y=events[left];c0+=x;c1+=y
        require(c0+c1*left<=0 and c0+c1*right<=0,'nonpositive traces')
        require(c0+c1*(left+right)/2<0,'strict midpoint')
        strict+=1
    s1,s2,r0=Q(3,4),Q(9,8),Q(99,100)
    require(lo<s1<1<s2<hi and a<r0<V,'two-state support')
    low_c=joint(alpha,s1,r0,0,0,0,1);low_G=joint(alpha,s1,r0,0,0,1,0)
    hi_c=joint(alpha,s2,r0,0,0,0,1);hi_G=joint(alpha,s2,r0,0,0,1,0)
    require(-low_c/low_G==-Q(1,128) and -hi_c/hi_G==-Q(1,96),'G bounds')
    beta=1-alpha;t=(1-alpha*V)/beta;width=t-a
    require(width>0 and t<1,'optimizer support')
    u=[t,Q(-1)];s=[Q(0),Q(1)];p=11
    hp=scale(power(u,p-1),-1);h=scale(power(u,p),Q(1,p))
    H=add(mul(s,hp),scale(h,-1))
    J=add(mul(mul(s,[-1,1]),hp),scale(mul(H,[-V,1]),-alpha))
    factor=mul(scale(power(u,p),Q(1,p)),[-alpha*V,p*beta+alpha])
    require(all(v==0 for v in add(J,scale(factor,-1))),'optimizer polynomial identity')
    lower=(p*beta+alpha)*a-alpha*V
    require(lower>0,'optimizer positivity')
    return {'status':'independent contact-closure proof arithmetic passed',
      'dual_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
      'strict_density_cells':strict,'forced_flat_interval':[str(lo),str(hi)],
      'two_state_G_lower':'-1/128','two_state_G_upper':'-1/96',
      'nonnegative_c_forced_zero':True,'optimizer_factor_identity_exact':True,
      'optimizer_power':p,'optimizer_width':str(width),'optimizer_mass':'1',
      'optimizer_factor_minimum':str(lower),
      'proof_scope':'C1 convex h implies non-atomic curvature; no weak positive-c extension; regular zero attained'}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('dual',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    report=run(a.dual)
    report['review_source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report['hinge_source_sha256']=hashlib.sha256(Path(__file__).with_name('verify_dual_by_hinges.py').read_bytes()).hexdigest()
    a.output.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
