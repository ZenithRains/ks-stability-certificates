#!/usr/bin/env python3
"""Exact replay for continuum-upper-signal-envelope.md.

All computations use the Python standard library. Frozen rational brackets
are checked with Fraction signs, concavity and exact interval bounds. The
proof supplies the cone classification and global candidate completeness.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse, hashlib, json


class Polynomial:
    """Small exact multivariate polynomial ring, with named monomials."""
    def __init__(self, terms=None):
        self.terms = {m: F(c) for m, c in (terms or {}).items() if c}

    @staticmethod
    def cast(value):
        return value if isinstance(value, Polynomial) else Polynomial({(): F(value)})

    def __add__(self, other):
        terms = dict(self.terms)
        for monomial, coeff in self.cast(other).terms.items():
            terms[monomial] = terms.get(monomial, F(0)) + coeff
        return Polynomial(terms)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({m: -c for m, c in self.terms.items()})

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) + -self

    def __mul__(self, other):
        terms = {}
        for left, a in self.terms.items():
            for right, b in self.cast(other).terms.items():
                monomial = tuple(sorted(left + right))
                terms[monomial] = terms.get(monomial, F(0)) + a*b
        return Polynomial(terms)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        result = Polynomial.cast(1)
        for _ in range(exponent):
            result = result*self
        return result

    def __truediv__(self, denominator):
        return self*F(1, denominator)




def H_u(u,alpha,r,c,delta):
    gamma=alpha/(1-alpha);m,n=gamma.numerator,gamma.denominator
    s=u**n
    return c*(s*s-2*r*s+r)+delta*(u**(-m-n)*((gamma+1)*s-gamma*r)+r-2)


def P(u,alpha,r,c,delta):
    gamma=alpha/(1-alpha);m,n=gamma.numerator,gamma.denominator
    return n*c*u**(m+n)*(u**(2*n)-2*r*u**n+r)+delta*((m+n)*u**n-m*r+n*(r-2)*u**(m+n))


def power_root(value,degree,grid=10**14):
    assert 0<value<=1
    lo,hi=0,grid
    while hi-lo>1:
        mid=(lo+hi)//2
        if F(mid,grid)**degree<value:lo=mid
        else:hi=mid
    lower,upper=F(lo,grid),F(hi,grid)
    assert lower**degree<value<=upper**degree
    return lower,upper


def negative_power_lower(a,power,grid=10**10):
    p,q=power.numerator,power.denominator
    value=a**p
    hi=2
    while F(hi)**q*value<1:hi*=2
    lo,hi=grid,hi*grid
    while hi-lo>1:
        mid=(lo+hi)//2
        if F(mid,grid)**q*value<1:lo=mid
        else:hi=mid
    lower,upper=F(lo,grid),F(hi,grid)
    assert lower**q*value<1<=upper**q*value
    return lower,upper


def improved_margin_bounds():
    data=json.loads(Path(__file__).with_name('boxes.json').read_text())
    assert data['schema']=='continuum-global-obstacle-boxes-v1'
    records=[]
    for box in data['boxes']:
        alpha,a,r,M=[F(box[k]) for k in ('alpha','a','V','M')]
        beta=1-alpha;gamma=alpha/beta;z=r-1
        assert F(1,2)<alpha<1 and 0<a<1<r<=M
        assert (1-alpha*a)/beta<=M
        l=max(a,(1-alpha*r)/beta)
        leftL,leftU=negative_power_lower(a,1/beta)
        signalL,signalU=negative_power_lower(l,gamma)
        Kdelta=z*(signalL+r-2)/(r-l)
        Kc=z*l*(1-l)/(r-l)
        baseline=alpha*(r*r-1)/2
        B=1+alpha*(1-a)**2/2
        assert B+Kc-baseline>0
        oldden=leftL-1+(M-1)/(M-alpha)+F(4,5)*(1-a)
        newden=oldden+Kdelta
        assert newden>oldden>0
        records.append({'tag':box['tag'],'alpha':str(alpha),'a':str(a),'V':str(r),'M':str(M),
                        'left_density':str(l),'axis_derivative_power_lower':str(leftL),
                        'axis_derivative_power_upper':str(leftU),
                        'upper_signal_power_lower':str(signalL),'upper_signal_power_upper':str(signalU),
                        'extra_delta_mass_lower':str(Kdelta),
                        'remaining_c_coefficient':str(B+Kc-baseline),
                        'improved_margin_upper':str(1/newden),
                        'improved_margin_upper_decimal_up':upward_decimal(1/newden),
                        'old_margin_upper_decimal_up':upward_decimal(1/oldden),
                        'status':'EXACT FRACTION PASS'})
    return records


def rational_interval(uL,uU,alpha,r,c,delta):
    gamma=alpha/(1-alpha);m,n=gamma.numerator,gamma.denominator
    sL,sU=uL**n,uU**n
    assert 0<sL<=sU<=1<r
    vals=[sL*(1-sL),sU*(1-sU)]
    qL=min(vals);qU=max(vals+[F(1,4)] if sL<=F(1,2)<=sU else vals)
    xL,xU=uU**(-m),uL**(-m)
    numeratorL=c*qL+delta*(xL+r-2)
    numeratorU=c*qU+delta*(xU+r-2)
    assert 0<numeratorL<=numeratorU
    z=r-1
    return z*numeratorL/(r-sL),z*numeratorU/(r-sU)


def upward_decimal(value,places=12):
    grid=10**places;k=-(-value.numerator*grid//value.denominator)
    return f'{k//grid}.{k%grid:0{places}d}'


def downward_decimal(value,places=12):
    grid=10**places;k=value.numerator*grid//value.denominator
    return f'{k//grid}.{k%grid:0{places}d}'


def example(parameters):
    alpha,a,r,c,delta=[F(parameters[k]) for k in ("alpha","a","r","c","delta")]
    beta=1-alpha;gamma=alpha/beta;m,n=gamma.numerator,gamma.denominator
    l=max(a,(1-alpha*r)/beta)
    assert F(1,2)<alpha<1 and 0<a<1<r and l<1 and c>0 and delta>0
    rootL,rootU=F(parameters['stationary_u_lower']),F(parameters['stationary_u_upper'])
    assert 0<rootL<rootU<1
    assert P(rootL,alpha,r,c,delta)>0>P(rootU,alpha,r,c,delta)
    assert delta*gamma*(gamma+1)<2*c*rootL**(m+2*n)
    for u in (rootL,rootU):
        assert P(u,alpha,r,c,delta)==n*u**(m+n)*H_u(u,alpha,r,c,delta)
    assert l<rootL**n<rootU**n<1
    endL,endU=power_root(l,n)
    endpoint=rational_interval(endL,endU,alpha,r,c,delta)
    interior=rational_interval(rootL,rootU,alpha,r,c,delta)
    if endpoint[0]>interior[1]:winner='left endpoint'
    elif interior[0]>endpoint[1]:winner='interior stationary maximum'
    else:winner='both candidate intervals retained'
    globalL=max(endpoint[0],interior[0]);globalU=max(endpoint[1],interior[1])
    baseline=c*alpha*(r*r-1)/2
    return {'alpha':str(alpha),'a':str(a),'r':str(r),'c':str(c),'delta':str(delta),
            'gamma_m':m,'gamma_n':n,'left_density':str(l),
            'stationary_u_lower':str(rootL),'stationary_u_upper':str(rootU),
            'stationary_bracket_checks':{'P_lower_positive':True,'P_upper_negative':True,
                                         'H_strictly_decreasing_from_lower':True},
            'endpoint_u_lower':str(endL),'endpoint_u_upper':str(endU),
            'endpoint_value_interval':[str(v) for v in endpoint],
            'stationary_value_interval':[str(v) for v in interior],
            'global_value_interval':[str(globalL),str(globalU)],
            'global_decimal_interval_outward':[downward_decimal(globalL),upward_decimal(globalU)],
            'integrated_gradient_baseline':str(baseline),
            'extra_cumulative_m_lower':str(max(F(0),globalL-baseline)),
            'winner':winner,'status':'EXACT FRACTION BRACKET PASS'}



def polynomial_identities():
    names="alpha s r q z c delta gamma X t p e".split()
    alpha,s,r,q,z,c,delta,gamma,X,t,p,e=[Polynomial({(name,):1}) for name in names]
    beta=1-alpha
    D=beta*s+alpha*r-1
    identities={
      "lower_cutoff_operator_factor":beta*p*s+alpha*(s-r)-((beta*p+alpha)*s-alpha*r),
      "upper_cutoff_positive_coefficients":2*(1+q)*(beta*q+alpha*z)*q+alpha*(q-z)*q*q-q*((2-alpha)*q*q+(2*beta+alpha*z)*q+2*alpha*z),
      "negative_power_entropy_elliptic_multiplier":alpha*(s-X-s+1)-beta*(X-1)-(1-X),
      "axis_enhanced_upper_fiber_simplification":s*D-D*X+alpha*(s-r)*(s-1)+beta*(s-r)*(X-1)-(s-1)**2-(r-1)*(1-X),
      "stationary_numerator_derivative_cleared":c*(2*s-2*r)*s*s+delta*(-gamma*(gamma+1)*X*s+gamma*r*(gamma+1)*X)-(r-s)*(delta*gamma*(gamma+1)*X-2*c*s*s),
      "stationary_numerator_at_equilibrium":c*(1-r)+delta*(gamma+1-gamma*r+r-2)-(r-1)*(-c+delta*(1-gamma)),
      "adjoint_first_resonance":alpha*(1+beta)-1+beta*beta,
      "rational_positive_integrand_lower_bound":s*s+e*e-F(4,5)*e*(s+e)-(s-F(2,5)*e)**2-F(1,25)*e*e,
    }
    for label,polynomial in identities.items():
        if polynomial.terms:raise AssertionError((label,polynomial.terms))
    return [{"identity":label,"remaining_rational_coefficients":0,"status":"PASS"} for label in identities]


HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run():
    data=json.loads((HERE/'maximum-brackets.json').read_text())
    assert data['schema']=='upper-signal-rational-maximum-brackets-v1'
    examples=[example(parameters) for parameters in data['examples']]
    paths=['theory/continuum-upper-signal-envelope.md']+['verification/continuum-20261015/upper-signal/'+name for name in ('verify_upper_signal.py','boxes.json','maximum-brackets.json','provenance.json')]
    result={
      'schema':'continuum-upper-signal-envelope-exact-receipt-v1',
      'scope':'Exact rational identities, scalar-maximization examples and fixed-box normalized margin upper bounds. The proof supplies the positive-measure and convexity arguments.',
      'acceptance':'Frozen rational inputs are accepted exclusively by Fraction and integer arithmetic.',
      'inputs_sha256':{name:sha256(ROOT/name) for name in paths},
      'polynomial_identities':polynomial_identities(),
      'examples':examples,
      'improved_normalized_margin_bounds':improved_margin_bounds(),
      'status':'EXACT PASS'}
    (HERE/'exact-receipt.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'polynomial_identities':len(result['polynomial_identities']),'scalar_maximum_examples':len(examples),'normalized_margin_bounds':len(result['improved_normalized_margin_bounds'])},indent=2))


def check_manifest():
    manifest=json.loads((HERE/'sha256-manifest.json').read_text())
    for name,expected in manifest['files_sha256'].items():
        actual=sha256(ROOT/name)
        if actual!=expected:raise AssertionError((name,expected,actual))
    print(json.dumps({'status':'HASH PASS','files':len(manifest['files_sha256'])},indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-manifest',action='store_true')
    arguments=parser.parse_args()
    if arguments.check_manifest:check_manifest()
    else:run()
