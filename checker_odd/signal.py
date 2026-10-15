"""Exact odd-dimensional radial dual calibrations using factorial moments."""

from fractions import Fraction as F
from math import factorial

import sympy as sp

from checker import require

# The ascending polynomial coefficients belong to the frozen implementation.
KERNELS = {
    "3": ((1,), 1),
    "5": ((1, 1), 3),
    "7": ((3, 3, 1), 15),
    "9": ((15, 15, 6, 1), 105),
}


def _add(a, b):
    return [(a[i] if i < len(a) else F(0)) + (b[i] if i < len(b) else F(0))
            for i in range(max(len(a), len(b)))]


def _scale(a, c):
    return [x*c for x in a]


def _mul(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def _diff(a):
    return [i*a[i] for i in range(1, len(a))] or [F(0)]


def _trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def _quotient(numerator, denominator):
    """Exact polynomial division, with acceptance requiring zero remainder."""
    work = _trim(numerator)
    denominator = _trim(denominator)
    out = [F(0)]*max(1, len(work)-len(denominator)+1)
    while len(work) >= len(denominator) and any(work):
        degree = len(work)-len(denominator)
        value = work[-1]/denominator[-1]
        out[degree] += value
        for j, x in enumerate(denominator):
            work[degree+j] -= value*x
        work = _trim(work)
    require(not any(work), "odd calibration: polynomial pole cancellation failed")
    return _trim(out)


def _identity(expression, name):
    require(sp.cancel(expression) == 0, name + ": identity failed")


def kernel_data(dimension, alpha):
    d = int(dimension)
    P, c = KERNELS[dimension]
    P = list(map(F, P))
    require(all(x > 0 for x in P), "odd kernel: polynomial coefficients must be positive")
    require(sum((x*factorial(j+1) for j, x in enumerate(P)), F(0)) == c,
            "odd kernel: mass normalization failed")
    require(P[0]/c == F(1, d-2), "odd kernel: origin normalization failed")
    # Rebuild each recurrence from dimension three to the selected bound.
    current, current_c = [F(1)], 1
    for lower in range(3, d, 2):
        current = _add(_mul([lower-2, 1], current), _scale([0]+_diff(current), -1))
        current_c *= lower
        expected, expected_c = KERNELS[str(lower+2)]
        require(current == list(expected) and current_c == expected_c,
                "odd kernel: dimensional recurrence failed")
    r = sp.symbols("r", positive=True)
    p = sum(sp.Rational(x)*r**j for j, x in enumerate(P))
    log_derivative = -1-(d-2)/r+sp.diff(p, r)/p
    _identity(sp.diff(log_derivative, r)+log_derivative**2+(d-1)*log_derivative/r-1,
              "odd kernel elliptic equation")
    t = 1-alpha
    A = 2-alpha/2
    Dp = _add(_mul([(d-1)*(1+(d-2)*t), (d-1)*t, A], P),
              _scale(_mul([0, 1], _diff(P)), -(d-1)*t))
    require(all(x > 0 for x in Dp), "odd energy: gradient polynomial coefficients must be positive")
    return P, c, Dp


def calibration(data, numbers):
    alpha = numbers["alpha"]
    given = data["radial_calibration"]
    beta = F(given["beta"])
    b = list(map(F, given["b"]))
    P, c, Dp = kernel_data(data["dimension_bound"], alpha)
    W = [F(0)]+P
    s0 = _mul(Dp, b)
    T = _mul(W, s0)
    numerator = _add(_diff(T), _add(_scale(T, -beta),
                    _add(_scale(_diff(_diff(W)), -1),
                         _add(_scale(_diff(W), 2*beta), _scale(W, -beta*beta)))))
    q0 = _quotient(numerator, W)
    # Verify the interior integration identity after conjugating d/dr by exp(-beta*r).
    D_beta = lambda p: _add(_diff(p), _scale(p, -beta))
    interior = _add(D_beta(D_beta(W)), _add(_scale(D_beta(T), -1), _mul(W, q0)))
    require(not any(interior), "odd calibration: interior dual identity failed")
    require(_diff(W)[0] == P[0] > 0, "odd calibration: normalized point-evaluation boundary failed")
    gamma = 2*beta-1
    normalization = F(c)/(P[0]*P[0])

    def moment(polynomial):
        weighted = _mul(P, polynomial)
        return normalization*sum((x*F(factorial(j+1))/gamma**(j+2)
                                  for j, x in enumerate(weighted)), F(0))

    gradient_factor = _mul([0, 0]+P, Dp)
    polynomial = _add(_mul(gradient_factor, _mul(b, b)), _scale(_mul(q0, q0), 2/alpha))
    J = moment([1])+moment(polynomial)
    require(J > 0, "odd calibration: the exact squared dual norm must be positive")
    return J, {
        "kind": "odd-polynomial", "kernel_P": list(map(str, P)), "kernel_c": c,
        "kernel_mass": "1", "kernel_normalization": str(normalization),
        "gradient_polynomial": list(map(str, Dp)), "q_coefficients": list(map(str, q0)),
        "dual_norm_squared": str(J), "kernel_recurrence": "passed",
        "kernel_elliptic_identity": "passed", "pole_cancellation": "passed",
        "point_evaluation_boundary": "passed", "interior_dual_identity": "passed",
        "exact_exponential_moments": "passed",
    }


def signal_and_comparison(data, numbers):
    alpha = numbers["alpha"]
    K = numbers["signal_K"]
    # Reconstruct the quadratic signal reduction and its affine parameter descent.
    coefficient, theta = sp.symbols("coefficient theta")
    U2, V2, BV2, G0, BG2, BD2, BH2 = sp.symbols("U2 V2 BV2 G0 BG2 BD2 BH2")

    def Q(a):
        return (1-a)*U2+a*(V2+BV2+G0)/2+3*a*BG2/2+a*BH2

    _identity(Q(theta*coefficient)-theta*Q(coefficient)-(1-theta)*U2,
              "odd smaller-alpha signal")
    reduced = ((1-coefficient/2)*V2+coefficient*G0/2+(1-coefficient)*BD2
               +coefficient*BH2+(2-coefficient/2)*BG2+coefficient*BV2/2)
    _identity(Q(coefficient).subs(U2, V2+2*BG2+BD2)-reduced,
              "odd signal quadratic reduction")
    J, details = calibration(data, numbers)
    capacity = 1-alpha/2+1/J
    require(K < capacity, "odd signal: requested K exceeds the strict certified capacity")
    a, V, M = (numbers[key] for key in ("a", "V", "M"))
    denominator = 1-(1-alpha)*a
    require(denominator > 0, "comparison: lower-density denominator must be positive")
    signal_margin = K-1/V
    lower_margin = K-alpha/denominator
    upper_margin = M-(1-alpha*a)/(1-alpha)
    require(signal_margin > 0 and lower_margin > 0 and upper_margin > 0,
            "comparison: all three strict rectangle margins are required")
    details.update({
        "kappa": str(K), "certified_capacity_lower": str(capacity),
        "capacity_margin": str(capacity-K), "kappa_minus_alpha": str(K-alpha),
        "signal_comparison_margin": str(signal_margin),
        "lower_density_comparison_margin": str(lower_margin),
        "upper_density_margin": str(upper_margin), "signal_quadratic_reduction": "passed",
        "smaller_alpha_square_identity": "passed",
    })
    return details
