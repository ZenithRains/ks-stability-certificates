"""Exact scalar calibrations for the radial Bessel-kernel energy."""

from fractions import Fraction as F
from math import factorial, isqrt

import sympy as sp

from checker import require

ROUNDING_SCALE = 10**24
EXPONENTIAL_TERMS = 17


def _add(a,b):
    return [(a[i] if i<len(a) else F(0))+(b[i] if i<len(b) else F(0))
            for i in range(max(len(a),len(b)))]


def _mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def _scale(a,t):
    return [x*t for x in a]


def _derivative(a):
    return [i*a[i] for i in range(1,len(a))] or [F(0)]


def _moment(a,gamma):
    return sum((v*F(factorial(i+1))/gamma**(i+2) for i,v in enumerate(a)),F(0))


def _ceil(value):
    return -(-value.numerator//value.denominator)


def _kernel_R(r):
    return F(31,20)*r+F(93,80)-F(13,80)/(1+F(169,100)*r)


def kernel_identities():
    """Recompute the fixed four-dimensional kernel subsolution and its SOS."""
    r=sp.symbols("r", positive=True)
    R=sp.Rational(31,20)*r+sp.Rational(93,80)-sp.Rational(13,80)/(1+sp.Rational(169,100)*r)
    log_derivative=-1-1/r+sp.diff(R,r)/(2*R)
    residual=sp.diff(log_derivative,r)+log_derivative**2+log_derivative/r-1-1/r**2
    N=795588447043*r**4+346453498300*r**3-381060752150*r**2-50911867500*r+56120000000
    denominator=r*(169*r+100)**2*(20956*r**2+28117*r+8000)**2
    require(sp.cancel(residual-N/denominator)==0, "d4 kernel differential identity failed")
    remainder=3488447043*r**4+150653498300*r**3+25139247850*r**2+788132500*r+895000000
    require(sp.expand(N-(890000*r**2+110000*r-235000)**2-remainder)==0,
            "d4 kernel positive decomposition failed")
    require(all(v>0 for v in sp.Poly(remainder,r).all_coeffs()),
            "d4 kernel remainder coefficients must be positive")
    require(R.subs(r,0)==1 and 1-sp.diff(R,r).subs(r,0)/2==sp.Rational(1403,16000),
            "d4 kernel boundary coefficients failed")
    ell=1+sp.Rational(3,2)/r
    require(sp.simplify(ell**2-3*ell/r-1-sp.diff(ell,r)+sp.Rational(3,4)/r**2)==0,
            "d4 logarithmic-derivative comparison failed")
    return {"kernel_subsolution_identity":"passed", "kernel_positive_decomposition":"passed",
            "kernel_logarithmic_derivative_identity":"passed"}


def _d3(alpha,calibration):
    beta=F(calibration["beta"])
    b=list(map(F,calibration["b"]))
    A=2-alpha/2; B=2*(1-alpha); E=4-2*alpha; C=alpha/2
    gamma=2*beta-1
    s=_mul([E,B,A],b)
    require(s[0]==-2*beta, "d3 calibration: constant coefficient must cancel the origin singularity")
    # q=s'+s/r-beta*s-beta²+2beta/r after the exact singular cancellation.
    q=_add(_derivative(s),_add(s[1:],_scale(s,-beta)))
    q=_add(q,[-beta*beta])
    gradient=_mul([0,0,E,B,A],_mul(b,b))
    polynomial=_add(gradient,_scale(_mul(q,q),1/C))
    J=1/(gamma*gamma)+_moment(polynomial,gamma)
    require(J>0, "d3 calibration: the squared dual norm must be positive")
    return J, {"kind":"d3-polynomial", "dual_norm_squared":str(J),
               "q_coefficients":list(map(str,q)), "origin_cancellation":"passed",
               "exact_exponential_moments":"passed"}


def _d4(alpha,calibration):
    beta=F(calibration["beta"]);b=F(calibration["b"]);c=F(calibration["c"])
    N=calibration["steps_per_unit"]; R=calibration["tail_start"]
    A=2-alpha/2;C=alpha/2;B=3*(1-alpha);H=3+F(9,2)*(1-alpha)
    gamma=2*beta-1;h=F(1,N);scale=ROUNDING_SCALE
    q0=2*b+beta*beta;q1=3*c-beta*b;q2=-beta*c
    require(q0>0 and q2>0 and 4*q0*q2-q1*q1>0,
            "d4 calibration: q must be a strictly positive convex quadratic")
    require(A>0 and B>0 and H>0, "d4 calibration: gradient denominator coefficients must be positive")
    z=gamma*h
    exponential_taylor=sum((z**k/F(factorial(k)) for k in range(EXPONENTIAL_TERMS)),F(0))
    p=_ceil(scale/exponential_taylor)
    weight=scale;total_units=0
    for i in range(R*N):
        left=F(i,N);right=F(i+1,N)
        s_right=-2*beta+b*right+c*right*right
        q_max=max(q0+q1*left+q2*left*left,q0+q1*right+q2*right*right)
        denominator=A*right**2+B*right+H
        algebraic=2*right*(1+q_max*q_max/C+right**2*s_right*s_right/denominator)
        value=_kernel_R(left)
        root=isqrt((scale*scale*value.numerator)//value.denominator)
        require(root>0, "d4 quadrature: kernel square-root lower bound must be positive")
        total_units+=_ceil(h*weight*algebraic*scale/root)
        weight=(weight*p+scale-1)//scale
    # R(r)>=1 and D_*(r)>=A. Absolute coefficients give a positive tail majorant.
    ss=_mul([-2*beta,b,c],[-2*beta,b,c]);qq=_mul([q0,q1,q2],[q0,q1,q2])
    tail_coefficients=[F(0)]+[2*(F(1) if j==0 else F(0))+2*abs(ss[j])/A+2*abs(qq[j])/C
                               for j in range(5)]
    tail_polynomial=F(0)
    for degree,value in enumerate(tail_coefficients):
        moment=sum((F(factorial(degree),factorial(degree-k))*F(R)**(degree-k)/gamma**(k+1)
                    for k in range(degree+1)),F(0))
        tail_polynomial+=value*moment
    tail_units=_ceil(weight*tail_polynomial)
    upper=F(total_units+tail_units,scale)
    require(upper>0, "d4 quadrature: squared norm upper bound must be positive")
    details={"kind":"d4-quadratic", "dual_norm_squared_upper":str(upper),
             "quadrature_cells":R*N,"tail_start":R,"rounding_scale":scale,
             "exponential_step_upper_numerator":p,"tail_upper":str(F(tail_units,scale)),
             "origin_cancellation":"passed","outward_quadrature":"passed",
             "infinite_tail":"passed"}
    details.update(kernel_identities())
    return upper,details


def signal_and_comparison(data,numbers):
    alpha=numbers["alpha"]; K=numbers["signal_K"]
    # Recompute the multidimensional Q reduction and the affine parameter descent.
    coefficient,theta=sp.symbols("coefficient theta")
    U2,V2,BV2,G0,BG2,BD2,BH2=sp.symbols("U2 V2 BV2 G0 BG2 BD2 BH2")
    def Q(a):
        return (1-a)*U2+a*(V2+BV2+G0)/2+3*a*BG2/2+a*BH2
    require(sp.expand(Q(theta*coefficient)-theta*Q(coefficient)-(1-theta)*U2)==0,
            "radial smaller-alpha signal identity failed")
    reduced=(1-coefficient/2)*V2+coefficient*G0/2+(1-coefficient)*BD2+coefficient*BH2+(2-coefficient/2)*BG2+coefficient*BV2/2
    require(sp.expand(Q(coefficient).subs(U2,V2+2*BG2+BD2)-reduced)==0,
            "radial signal quadratic reduction failed")
    m,r,hh=sp.symbols("m r hh", nonzero=True)
    j=m/r-hh
    integrated=2-coefficient/2+((1-coefficient)*m*m+coefficient*m)/r**2-(1-coefficient)*m*(j/r-1/r**2)
    require(sp.simplify(integrated-(2-coefficient/2+m/r**2+(1-coefficient)*m*hh/r))==0,
            "radial Hessian integration identity failed")
    calibration=data["radial_calibration"]
    J,details=(_d3 if data["dimension_bound"]=="3" else _d4)(alpha,calibration)
    certified_capacity=1-alpha/2+1/J
    require(K<certified_capacity, "radial signal: requested K exceeds the strict certified capacity")
    a,V,M=(numbers[key] for key in ("a","V","M"))
    denominator=1-(1-alpha)*a
    require(denominator>0, "comparison: lower-density denominator must be positive")
    signal_margin=K-1/V;lower_margin=K-alpha/denominator
    upper_margin=M-(1-alpha*a)/(1-alpha)
    require(signal_margin>0 and lower_margin>0 and upper_margin>0,
            "comparison: all three strict rectangle margins are required")
    details.update({"kappa":str(K),"certified_capacity_lower":str(certified_capacity),
                    "capacity_margin":str(certified_capacity-K),"kappa_minus_alpha":str(K-alpha),
                    "signal_comparison_margin":str(signal_margin),
                    "lower_density_comparison_margin":str(lower_margin),
                    "upper_density_margin":str(upper_margin),
                    "signal_quadratic_reduction":"passed","radial_integration_identity":"passed",
                    "smaller_alpha_square_identity":"passed"})
    return details
