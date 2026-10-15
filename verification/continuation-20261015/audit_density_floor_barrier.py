from fractions import Fraction as F
from pathlib import Path
import json, math, re, hashlib

def add(*ps):
    q={}
    for p in ps:
        for m,c in p.items():q[m]=q.get(m,F(0))+c
    return {m:c for m,c in q.items() if c}
def scale(p,c):return {m:c*v for m,v in p.items() if c*v}
def mul(p,q):
    r={}
    for m,a in p.items():
        for n,b in q.items():
            k=tuple(x+y for x,y in zip(m,n));r[k]=r.get(k,F(0))+a*b
    return {m:c for m,c in r.items() if c}
def power(p,n):
    q={(0,0,0,0):F(1)}
    for _ in range(n):q=mul(q,p)
    return q
one={(0,0,0,0):F(1)}
xs=[{tuple(int(i==j) for i in range(4)):F(1)} for j in range(4)]
al,a,W,k=xs
trial=add(mul(k,power(W,2)),mul(add(one,scale(k,-1)),power(a,2)),scale(W,-1))
gap=add(mul(mul(add(one,scale(al,-1)),a),add(a,scale(W,-1))),mul(add(k,scale(al,-1)),add(power(W,2),scale(power(a,2),-1))))
residual=mul(W,add(mul(al,W),mul(add(one,scale(al,-1)),a),scale(one,-1)))
assert add(trial,scale(gap,-1))==residual

t=xs[0]
num=add(one,scale(t,-2),scale(power(t,2),-3))
cleared=add(power(num,2),scale(mul(t,num),2),scale(power(t,3),-8),scale(power(t,2),-6),scale(power(t,4),-2))
cubic=add(scale(power(t,3),7),scale(power(t,2),-9),scale(t,-3),one)
assert cleared==mul(add(t,one),cubic)
derivative=add(scale(power(t,2),21),scale(t,-18),scale(one,-3))
assert derivative==scale(mul(add(t,scale(one,-1)),add(scale(t,7),one)),3)

S,P=F(49,50),F(7,30)
assert S*S+S+P*P+S*P-P-2==F(-221,22500)
assert S*S-4*P==F(203,7500)
assert 2*P*(P+S+1)==F(1162,1125)

def c(x):return 7*x**3-9*x*x-3*x+1
lo,hi=F(1,5),F(1,4)
assert c(lo)==F(12,125) and c(hi)==F(-13,64)
for _ in range(100):
    mid=(lo+hi)/2
    if c(mid)>0:lo=mid
    else:hi=mid
alo,ahi=1-hi*hi,1-lo*lo
assert alo<ahi

repo=Path(__file__).resolve().parents[2]
files=['docs/floor-piecewise-literature.md','theory/density-floor-capacity-barrier.md']
links=[]
for f in files:
    p=repo/f;s=p.read_text()
    assert s.count('$$')%2==0
    assert not re.search(r'turn\d+(?:view|search)\d+|/workspace/|scratch/',s)
    prose=re.sub(r'\$\$.*?\$\$','',s,flags=re.S)
    prose=re.sub(r'\$[^$\n]*\$','',prose)
    for target in re.findall(r'\]\(([^)]+)\)',prose):
        if target.startswith('https://'):continue
        q=(p.parent/target.split('#')[0]).resolve()
        assert q.exists(),(f,target)
        links.append({'from':f,'target':target})
report={'status':'passed','exact_polynomial_checks':['trial gap modulo alpha W+(1-alpha)a=1','cleared sharp crossing polynomial','cubic derivative factorization'],'exact_rational_checks':{'branch_test':'-221/22500','discriminant_lower':'203/7500','alpha_at_endpoint_lower':'1162/1125','cubic_left':'12/125','cubic_right':'-13/64'},'root_isolation_iterations':100,'alpha_lower':str(alo),'alpha_upper':str(ahi),'alpha_decimal':format(float((alo+ahi)/2),'.16f'),'relative_links_checked':len(links),'smooth_approximation':'manually reviewed using positive heat mollification and anchored normalization','scope':'static pointwise signal-capacity to scalar density-floor feedback only'}
report.update({'reviewer':'Codex AI independent Fraction audit and analytic trial/smoothing review; shared sources','external_PDE_review':'pending','files_SHA256':{f:hashlib.sha256((repo/f).read_bytes()).hexdigest() for f in files+['verification/continuation-20261015/audit_density_floor_barrier.py']}})
p=Path(__file__).with_name('density-floor-barrier-audit.json');p.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in {'alpha_lower','alpha_upper'}},indent=2))
