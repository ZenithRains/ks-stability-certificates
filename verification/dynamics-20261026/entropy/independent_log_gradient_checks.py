"""Independent exact jet algebra and constants for the log-gradient review.

Only standard-library rational arithmetic is used. The analytic spatial
construction and high-frequency estimates are reviewed separately.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
import json

VARS=('u','w','wp','wpp','alpha','v')
ZERO=(0,)*len(VARS)

def constant(x):return {ZERO:F(x)} if x else {}
def variable(name):
    e=list(ZERO);e[VARS.index(name)]=1
    return {tuple(e):F(1)}
def add(*polys):
    out={}
    for p in polys:
        for e,c in p.items():out[e]=out.get(e,F(0))+c
    return {e:c for e,c in out.items() if c}
def scale(p,c):return {e:c*v for e,v in p.items() if c*v}
def mul(*polys):
    out=constant(1)
    for p in polys:
        nxt={}
        for e,a in out.items():
            for f,b in p.items():
                g=tuple(i+j for i,j in zip(e,f))
                nxt[g]=nxt.get(g,F(0))+a*b
        out={e:c for e,c in nxt.items() if c}
    return out
def derivative(p,name):
    k=VARS.index(name);out={}
    for e,c in p.items():
        if e[k]:
            f=list(e);f[k]-=1
            out[tuple(f)]=c*e[k]
    return out
def du(p):
    return add(derivative(p,'u'),mul(variable('wp'),derivative(p,'w')),
               mul(variable('wpp'),derivative(p,'wp')))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--source-dir',type=Path,
                        default=Path(__file__).resolve().parent)
    args=parser.parse_args()
    u,w,wp,wpp,alpha,v=(variable(x) for x in VARS)
    one=constant(1)
    beta=add(one,scale(alpha,-1))
    R=add(one,scale(mul(beta,u),-1),scale(mul(alpha,v),-1))

    # Direct differentiation of G_w followed by the single z z_xx IBP
    # leaves (2w-u w'/2) z^2 z_x and (u w'/2) z^4.
    z2zx=add(scale(w,2),scale(mul(u,wp),-F(1,2)))
    z4=add(scale(mul(u,wp),F(1,2)),scale(mul(u,du(z2zx)),-F(1,3)))
    assert add(z4,scale(mul(u,u,wpp),-F(1,6)))=={}

    # The taxis IBP adds alpha*w*(v-u)/2 to the z^2 coefficient.
    raw=add(scale(mul(u,wp,R),F(1,2)),
            mul(w,add(mul(add(scale(alpha,2),scale(one,-1)),u),scale(mul(alpha,v),-1))),
            scale(mul(alpha,w,add(v,scale(u,-1))),F(1,2)))
    claimed=scale(add(mul(u,wp,R),
                       mul(w,add(mul(add(scale(alpha,3),scale(one,-2)),u),
                                 scale(mul(alpha,v),-1)))),F(1,2))
    assert add(raw,scale(claimed,-1))=={}

    # On reaction balance alpha*v=1-beta*u, the w' factor vanishes.
    balanced=mul(w,add(mul(add(scale(alpha,3),scale(one,-2)),u),
                        scale(one,-1),mul(beta,u)))
    expected=mul(w,add(mul(add(scale(alpha,2),scale(one,-1)),u),scale(one,-1)))
    assert add(balanced,scale(expected,-1))=={}

    a=F(53,100);M=F(9,4);signal=F(24,25);amin=F(9,10)
    lower_h=F(7,4);coef=(1-3*amin/2)*lower_h+amin*signal/2
    assert coef==-F(361,2000)
    assert a+(M-a)*F(1,4)==signal
    oscillatory_gradient=(F(1,4)/M)**2
    assert oscillatory_gradient==F(1,81)
    # Symmetric interval length 1/16: integral sin^2 >= length/2-1/(2N).
    raw_integral_lower=F(1,32)-F(1,64)
    normalized_without_pi=raw_integral_lower/2
    assert normalized_without_pi==F(1,128)
    production=-coef*oscillatory_gradient*normalized_without_pi
    assert production==F(361,20736000)
    kappamin=(F(8,9)-a)/(2-a)
    kappamax=(1-a)/(2-a)
    assert kappamin==F(323,1323)>F(1,8)
    assert kappamax==F(47,147)<1
    assert 4*amin-3==F(3,5)

    names=['log-gradient-compensation.md','check_log_gradient_constants.py',
           'log-gradient-constants.json']
    sources={name:hashlib.sha256((args.source_dir/name).read_bytes()).hexdigest()
             for name in names}
    author=json.loads((args.source_dir/'log-gradient-constants.json').read_text())
    assert F(author['gradient_coefficient_upper'])==coef
    assert F(author['production_lower_N2_over_pi'])==production
    out={'reviewed_source_sha256':sources,
         'formal_identities':{
             'weighted_diffusion_quartic_coefficient':'u^2*w_second/6',
             'weighted_reaction_transport_coefficient':'PASS: all jet polynomial coefficients vanish',
             'balanced_coefficient':'w(u)*[(2*alpha-1)*u-1]'},
         'independent_constants':{'coefficient_upper':str(coef),
                                  'production_N2_over_pi':str(production),
                                  'kappa_interval':[str(kappamin),str(kappamax)]},
         'status':'PASS: independent exact jet algebra and displayed constants'}
    Path(__file__).with_name('independent-log-gradient-receipt.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
