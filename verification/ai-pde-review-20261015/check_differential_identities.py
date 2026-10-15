"""Additional local differential identities for the 2026-10-15 AI PDE audit.

Run from the repository root with the pinned dependencies:
  python verification/ai-pde-review-20261015/check_differential_identities.py

No checker or archived proof-checking module is imported. These symbolic
identities supplement the analytic review; they do not prove comparison,
regularity, or decay. The same SymPy dependency is shared with the checker.
"""
import hashlib
import json
from pathlib import Path
import sympy as s


def require_zero(expression, name):
    if s.simplify(s.expand(expression)) != 0:
        raise ArithmeticError(name)
    return name


def local_identities(d):
    xs=s.symbols('x:'+str(d))
    u=s.Function('u')(*xs);v=s.Function('v')(*xs)
    phi=s.Function('phi')(*xs)
    Hfun=s.Function('h');Gfun=s.Function('G')
    a,lam=s.symbols('alpha lambda')
    grad=lambda f:[s.diff(f,x) for x in xs]
    dot=lambda f,g:sum(x*y for x,y in zip(f,g))
    div=lambda F:sum(s.diff(f,x) for f,x in zip(F,xs))
    lap=lambda f:sum(s.diff(f,x,2) for x in xs)
    gu,gv,gphi=grad(u),grad(v),grad(phi)
    h=Hfun(u);hp=s.diff(Hfun(s.Symbol('w')),s.Symbol('w')).subs(s.Symbol('w'),u)
    hpp=s.diff(Hfun(s.Symbol('w')),s.Symbol('w'),2).subs(s.Symbol('w'),u)
    H=u*hp-h;R=u*(u-1)*hp
    ut=lap(u)-a*lam*div([u*g for g in gv])+lam*u*(1-u)
    flux=[phi*hp*gu[i]-h*gphi[i]-a*lam*phi*h*gv[i] for i in range(d)]
    balance=(-phi*hpp*dot(gu,gu)-lam*phi*R+a*lam*phi*H*(u-v)
             +h*lap(phi)+a*lam*h*dot(gphi,gv)+div(flux))
    # Keep the elliptic residual explicit rather than imposing it by sampling.
    elliptic_residual=lap(v)+u-v
    names=[require_zero(phi*hp*ut-balance+a*lam*phi*H*elliptic_residual,
                        f'{d}D general weighted-entropy local balance')]
    G=Gfun(v)
    Gp=s.diff(Gfun(s.Symbol('w')),s.Symbol('w')).subs(s.Symbol('w'),v)
    balance2=phi*Gp*dot(gv,gv)+G*dot(gphi,gv)-div([phi*G*g for g in gv])
    names.append(require_zero(phi*G*(u-v)-balance2-phi*G*elliptic_residual,
                              f'{d}D elliptic multiplier local balance'))
    # Apply I-Delta to the proposed Q, eliminating every occurrence of B.
    U=v-lap(v);g2=dot(gv,gv)
    hess2=sum(s.diff(v,x,y)**2 for x in xs for y in xs)
    AQ=((1-a)*U**2+a*(2*v**2-lap(v**2)+g2-lap(g2))/2
        +3*a*g2/2+a*hess2)
    names.append(require_zero(AQ-U**2-a*div([U*g for g in gv]),
                              f'{d}D signal equation after applying I-Delta'))
    names.append(require_zero((v**2-lap(v**2))-(2*U*v-v**2-2*g2),
                              f'{d}D elliptic product identity'))
    return names


def negative_power():
    x=s.Symbol('x');u=s.Function('u')(x);v=s.Function('v')(x)
    p,lam=s.symbols('p lambda',positive=True);alpha=p/(p+1)
    h=u-1+(u**(-p)-1)/p
    w=s.Symbol('w',positive=True)
    hp=s.diff(w-1+(w**(-p)-1)/p,w).subs(w,u)
    H=u*hp-h;R=u*(u-1)*hp
    names=[require_zero(R-alpha*H*(u-v)-(u-1)**2-(1-u**(-p))*(v-1),
                        'negative-power reaction/cross-pairing identity')]
    ux=s.diff(u,x);vx=s.diff(v,x)
    ut=s.diff(u,x,2)-alpha*lam*(ux*vx+u*(v-u))+lam*u*(1-u)
    W=u**(-p)
    stated=(s.diff(W,x,2)-alpha*lam*(s.diff(W,x)*vx+W*(v-u))
            +p*lam*W*(v-1)-(p+1)*s.diff(W,x)**2/(p*W))
    names.append(require_zero(-p*u**(-p-1)*ut-stated,
                              'inverse-power conservative PDE transformation'))
    return names


def constants_and_phase():
    x=s.symbols('x',nonnegative=True)
    # Positive denominator and 0<=x<=1/4 establish the weighted resolvent
    # square-root estimate used in PRs 6 and 7.
    gap=s.factor((s.Rational(1,2)+x)**2-s.Rational(1,4)-x/(2*(1-x/2)**2))
    target=x*(1-x)*(2+2*x-x*x)/(x-2)**2
    names=[require_zero(gap-target,'weighted resolvent square-root factorization')]
    # On 0<=x<=1/4 every displayed factor in the numerator is nonnegative.
    t,kappa,alpha,alpha0,R,H,G,z=s.symbols('theta kappa alpha alpha0 R H G z')
    names.append(require_zero(R-(t*alpha0*H+t*G)*z
                              -((1-t)*R+t*(R-(alpha0*H+G)*z)),
                              'smaller-alpha entropy decomposition'))
    A,Ab,B,Bb,ell1,ell2,g,hh=s.symbols('a abar b bbar ell1 ell2 g h',real=True)
    adot=ell1*A-hh*Ab*B;abdot=ell1*Ab-hh*A*Bb
    bdot=ell2*B+g*A**2;bbdot=ell2*Bb+g*Ab**2
    C=(A*A*Bb+Ab*Ab*B)/2
    dC=sum(s.diff(C,y)*dy for y,dy in [(A,adot),(Ab,abdot),(B,bdot),(Bb,bbdot)])
    names.append(require_zero(dC-(2*ell1+ell2)*C-g*(A*Ab)**2+2*hh*A*Ab*B*Bb,
                              'second-harmonic phase identity without remainders'))
    return names


if __name__=='__main__':
    checks=local_identities(1)+local_identities(2)+negative_power()+constants_and_phase()
    data={'status':'pass','scope':'Additional symbolic differential identities only',
          'checker_imported':False,'shared_dependency':'SymPy '+s.__version__,
          'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'checks':checks,'count':len(checks),'pde_reviewed_by_this_script':False}
    print(json.dumps(data,indent=2))
    Path(__file__).with_name('differential-identities.json').write_text(json.dumps(data,indent=2)+'\n')
