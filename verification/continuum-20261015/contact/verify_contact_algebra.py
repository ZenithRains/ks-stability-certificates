#!/usr/bin/env python3
"""Exact symbolic identities and exact one-sided equilibrium checks.
Run with the additional research dependency SymPy 1.14.0.
All identities below hold symbolically; accepted witness diagnostics use exact
rational arithmetic.
"""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import argparse
import json
import sympy as S

OUT=Path(__file__).resolve().parent
ROOT=Path(__file__).resolve().parents[3]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,default=OUT/'contact-algebra-receipt.json')
args=parser.parse_args()
note=ROOT/'theory/continuum-contact-equations.md'
s,r,a,c,delta=S.symbols('s r alpha c delta')
h=S.Function('h')(s);G=S.Function('G')(r)
hp=S.diff(h,s);k=S.diff(h,s,2)
q,z,d=s-1,r-1,s-r;beta=1-a;D=beta*q+a*z;T=(2*s-1)*r-s*s
H=s*hp-h
P=s*q*hp-(a*H+G)*d+c*s*q*z-delta*(q*q+z*z)
Ps=s*D*k+(2*s-1)*hp-a*H-G+c*(2*s-1)*z-2*delta*q
Pr=a*H+G-d*S.diff(G,r)+c*s*q-2*delta*z
checks={}
def check(name,expr):
    expr=S.factor(S.cancel(expr))
    assert expr==0,(name,expr)
    checks[name]='exact symbolic zero'
check('density_derivative',S.diff(P,s)-Ps)
check('signal_derivative',S.diff(P,r)-Pr)
E1=q*q-2*q*z-z*z;E2=q*q+2*q*z-z*z
check('density_contact_elimination',d*Ps-P-(s*D*d*k-T*(hp+c*z)-delta*E1))
check('signal_contact_elimination',d*Pr+P-(s*q*(hp+c*q)-d*d*S.diff(G,r)-delta*E2))
Pss=2*hp+((4*s-2)-a*(3*s-r))*k+s*D*S.diff(h,s,3)+2*c*z-2*delta
Psr=a*s*k-S.diff(G,r)+c*(2*s-1)
Prr=2*S.diff(G,r)-d*S.diff(G,r,2)-2*delta
for name,actual,expected in [('ss',S.diff(P,s,2),Pss),('sr',S.diff(P,s,r),Psr),('rr',S.diff(P,r,2),Prr)]:
    check('hessian_'+name,actual-expected)
# Degenerate-line identities are assertions before any division by D.
rD=1-beta*q/a
check('D_line',D.subs(r,rD))
check('D_line_T',T.subs(r,rD)+q*(beta+(2-a)*q)/a)
check('D_line_E1',E1.subs(r,rD)-q*q*(1-2*beta*beta)/(a*a))
# Active m=0 branch, c>0, delta=0. p=h'/c, K=h''/c.
p=a*r*d*d/(s*q)-q
K=T*(a*r*d/(s*q)-1)/(s*D)
rprime=(a*r-2*s+1-a*s*K)/(a*(3*r-s))
check('active_m_zero_branch_ODE',(K-S.diff(p,s))/S.diff(p,r)-rprime)
# Cubic factorization including the G integration constant C0.
C0,rho,hh,pp=S.symbols('C0 rho hh pp')
J=s*q*pp-(a*(s*pp-hh)+a*(r*r-1)/2+C0)*d+s*q*z
pc=a*rho*(s-rho)**2/(s*q)-q
hc=s*pp+(C0-a/2)/a+s*q/a-s*rho+S.Rational(3,2)*rho*rho
factor=a*S.Rational(1,2)*(r-rho)**2*(r-s+2*rho)
check('cubic_double_contact_factorization',(J-factor).subs(hh,hc).subs(pp,pc))
# The zero-curvature density branch has an exact quadratic factorization.
A,B,mu=S.symbols('A B mu')
sigma=S.symbols('sigma')
Gaff=(2*sigma-1)*A+c*(sigma-1)**2+a*B
Jaff=s*q*A-(-a*B+Gaff)*(s-r)+c*s*q*(r-1)
check('zero_curvature_square_factorization',(Jaff-(A+c*(r-1))*(s-sigma)**2).subs(r,sigma**2/(2*sigma-1)))
check('lower_signal_linear_tail',
      (s*q*A-(-a*B+a*B)*(s-r)+c*s*q*(r-1)).subs(A,c*(1-r)))
check('tail_ratio_derivative',S.diff(s*q/(s-r),s)-((s-r)**2+r*(1-r))/(s-r)**2)
# Ordinary and Puiseux contact expansions. These retain the exact ODE residual.
x,t,u,v,w=S.symbols('x t u v w')
rs=1+t*x+u*x*x+v*x**3+w*x**4
E=S.diff(p.subs({s:1+x,r:rs}),x)*(s*D).subs({s:1+x,r:rs})-(T*(a*r*d/(s*q)-1)).subs({s:1+x,r:rs})
ordinary=S.series(E,x,0,3).removeO().expand()
check('ordinary_tangent_coefficient',ordinary.coeff(x,1)-(t-1)*(a*t-a+1)**2)
check('ordinary_second_order_obstruction',ordinary.coeff(x,2).subs(t,-beta/a)+beta/a**2)
puiseux={}
for side in [-1,1]:
    ss=1+side*x*x;rr=1-beta/a*side*x*x+u*x**3+v*x**4
    pp0=p.subs({s:ss,r:rr})
    EE=S.diff(pp0,x)/S.diff(ss,x)*(s*D).subs({s:ss,r:rr})-(T*(a*r*d/(s*q)-1)).subs({s:ss,r:rr})
    series=S.series(EE,x,0,6).removeO().expand()
    e4=S.factor(series.coeff(x,4));e5=S.factor(series.coeff(x,5))
    expected4=(2*a**3*u*u-beta)/a**2 if side==-1 else -(2*a**3*u*u+beta)/a**2
    check('Puiseux_side_'+str(side)+'_leading',e4-expected4)
    puiseux[str(side)]={'coefficient_x4':str(e4),'coefficient_x5':str(e5)}
    if side==-1:
        check('Puiseux_second_coefficient',e5.subs(u*u,beta/(2*a**3)).subs(v,-S.Rational(2,5)/a))
# Exact desingularized rational vector field x*y'=F(x,y).
y=S.symbols('y');ss=1-x*x;rr=1+beta/a*x*x+x**3*y
E0=((S.diff(p,s)+S.diff(p,r)*S.diff(rr,x)/S.diff(ss,x))*s*D-T*(a*r*d/(s*q)-1)).subs({s:ss,r:rr})
Eyp=(S.diff(p,r)*x**3/S.diff(ss,x)*s*D).subs({s:ss,r:rr})
F=S.factor(-x*E0/Eyp)
F0=S.factor(S.limit(F,x,0));Fx0=S.factor(S.limit(S.diff(F,x),x,0))
check('Briot_Bouquet_F0',F0-(beta/(a**3*y)-2*y))
check('Briot_Bouquet_Fx0',Fx0+2/a)
check('Briot_Bouquet_linearization',S.diff(F0,y).subs(y*y,beta/(2*a**3))+4)
# The m=0 plateau below r=1 cannot satisfy the complete local criterion:
# its forced one-sided curvature gives a negative cubic along D=0, q>0.
qq,ll=S.symbols('q ell');ss=1+qq;rr=1-beta/a*qq
hh0=c*beta/(2*a)*qq**2+ll*qq**3
hhp=S.diff(hh0,qq)
Jline=(ss*qq*hhp-(a*(ss*hhp-hh0)+c*a*(rr*rr-1)/2)*(ss-rr)+c*ss*qq*(rr-1))
check('m_zero_left_plateau_cubic_obstruction',S.expand(Jline).coeff(qq,3)+c*beta/(2*a*a))
# Positive constant modified derivative mu opens the local curvature interval.
eta,kk=S.symbols('eta kk')
localdisc=(a*kk+beta-eta)**2-4*beta*kk*(a+eta)
center=(a*beta+(2-a)*eta)/a**2
radius2=4*beta*eta*(a+eta)/a**4
check('positive_m_curvature_interval',localdisc-a*a*((kk-center)**2-radius2))
gg=S.symbols('g')
check('equilibrium_D_zero_trace_bound',beta*kk*a*a-(a*kk-gg+c)*a*beta+gg*beta*beta-beta*(gg-c*a))

# Exact one-sided curvature and G' of the fixed accepted witness, no integrations.
source=ROOT/'certificates-piecewise-1d/one-d-09125/coefficients.json'
data=json.loads(source.read_text()); den=data['denominator']; aa=Q(data['alpha']);cc=Q(data['potential_coefficient']);dd=Q(data['delta'])
hn=[Q(v) for v in data['h_knots']];gn=[Q(v) for v in data['signal_knots']]
hi=hn.index(Q(1));gi=gn.index(Q(1))
def legendre_endpoint(row,sign): return sum((Q(value,den)*(sign**j) for j,value in enumerate(row)),Q(0))
curves={'-':legendre_endpoint(data['h_curvatures'][hi-1],1),'+':legendre_endpoint(data['h_curvatures'][hi],-1)}
slopes={'-':legendre_endpoint(data['modified_G_derivatives'][gi-1],1)+cc*aa,'+':legendre_endpoint(data['modified_G_derivatives'][gi],-1)+cc*aa}
assert curves['-']+curves['+']==2
local=[]
for hs,kkq in curves.items():
    for gs,gg in slopes.items():
        A=(1-aa)*kkq-dd; B=aa*kkq-gg+cc; C=gg-dd
        effectiveB=B if hs==gs else -B
        det=A*C-B*B/4
        passed=A>0 and C>0 and (effectiveB>=0 or det>0)
        assert passed
        local.append({'quadrant':hs+gs,'curvature':str(kkq),'Gprime':str(gg),'Pdelta_A':str(A),'Pdelta_B':str(B),'Pdelta_C':str(C),'determinant':str(det),'exact_quadrant_positive':passed})
# Exact integrated slope/intercept at density 3 and signal lower boundary.
j=hn.index(Q(3)); tail_A=tail_B=Q(0)
for left,right,row in zip(hn[hi:j],hn[hi+1:j+1],data['h_curvatures'][hi:j]):
    width=right-left;mid=(left+right)/2
    tail_A+=width*Q(row[0],den)
    tail_B-=width*(mid*Q(row[0],den)+width*Q(row[1] if len(row)>1 else 0,6*den))
lower=Q(data['a'])
Ga=cc*aa*(lower*lower-1)/2-sum(((right-left)*Q(row[0],den) for left,right,row in zip(gn[:gi],gn[1:gi+1],data['modified_G_derivatives'][:gi])),Q(0))
tail={'hprime_3':str(tail_A),'linear_intercept_at_3':str(tail_B),'c_times_1_minus_a':str(cc*(1-lower)),'G_a_over_alpha':str(Ga/aa),'slope_difference':str(tail_A-cc*(1-lower)),'intercept_difference':str(tail_B-Ga/aa)}
report={'status':'PASS exact symbolic identities and one-sided local conditions','sympy_version':S.__version__,'checks':checks,'source':str(source.relative_to(ROOT)),'source_sha256':sha256(source.read_bytes()).hexdigest(),'near_equilibrium_exact':local,'linear_tail_exact':tail,'Puiseux':puiseux,'desingularized_F_numerator':str(S.collect(S.expand(S.numer(F)),x)),'desingularized_F_denominator':str(S.factor(S.denom(F))),'F0':str(F0),'Fx0':str(Fx0)}
report['verification_source']={'path':str(Path(__file__).resolve().relative_to(ROOT)),
    'sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
report['theory_note']={'path':str(note.relative_to(ROOT)),
    'sha256':sha256(note.read_bytes()).hexdigest()}
args.output.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':report['status'],'symbolic_check_count':len(checks),'source_sha256':report['source_sha256'],'F0':str(F0),'Fx0':str(Fx0),'exact_local_quadrants':len(local)},indent=2))
