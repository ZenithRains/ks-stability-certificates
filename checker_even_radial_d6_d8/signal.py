"""Exact Jensen and Riccati calibration for the even-dimensional Bessel kernels."""

from fractions import Fraction
from functools import cache
from math import isqrt, lcm

import sympy as sp

from checker import require

from .inputs import radial_parameters

PANEL_SCALE = 10**24
ROOT_SCALE = 2**26
EXP_SCALE = 10**60


def _ceil_div(numerator, denominator):
    return -(-numerator // denominator)


@cache
def _verify_identities():
    """Check the signal reduction, Riccati certificates, and weight recurrences."""
    alpha, theta = sp.symbols("alpha theta")
    U2, V2, BV2, G0, BG2, BD2, BH2 = sp.symbols("U2 V2 BV2 G0 BG2 BD2 BH2")
    Q = (1-alpha)*U2 + alpha*(V2+BV2+G0)/2 + 3*alpha*BG2/2 + alpha*BH2
    require(sp.expand(Q.subs(alpha, theta*alpha) - theta*Q - (1-theta)*U2) == 0,
            "radial smaller-alpha signal identity failed")
    reduced = ((1-alpha/2)*V2 + alpha*G0/2 + (1-alpha)*BD2 + alpha*BH2
               + (2-alpha/2)*BG2 + alpha*BV2/2)
    require(sp.expand(Q.subs(U2, V2+2*BG2+BD2) - reduced) == 0,
            "radial signal quadratic reduction failed")

    r = sp.Symbol("r", positive=True)
    m, kernel_slope, first, second = sp.symbols("m kernel_slope first second")
    # w'/w = m/r - kernel_slope. The cross term integrates against (w/r)'.
    radial_hessian = second**2 + m*first**2/r**2
    radial_laplacian = second + m*first/r
    cross_term = 2*(1-alpha)*m*second*first/r
    integrated_cross_term = -(1-alpha)*m*((m/r-kernel_slope)/r-1/r**2)*first**2
    reduced_radial = (second**2 + (m/r**2+(1-alpha)*m*kernel_slope/r)*first**2)
    require(sp.expand((1-alpha)*radial_laplacian**2 + alpha*radial_hessian
                      - cross_term + integrated_cross_term - reduced_radial) == 0,
            "radial Hessian integration identity failed")

    ell6 = 1 + 5/(2*r) + 15/(8*r*(r+sp.Rational(3, 2)))
    ell8 = 1 + 7/(2*r) + 35/(8*r*(r+sp.Rational(9, 4)))
    residual6 = 15*(8*r+9)/(16*r**2*(2*r+3)**2)
    residual8 = 35*(5*r+7)/(r**2*(4*r+9)**2)
    slope6 = (8*r**2+24*r+3)/(2*(2*r+3)**2)
    slope8 = (16*r**2+72*r+11)/(4*r+9)**2
    i, steps = sp.symbols("i steps", positive=True)
    for dimension, ell, residual, slope in (
            (6, ell6, residual6, slope6), (8, ell8, residual8, slope8)):
        require(sp.cancel(sp.diff(ell, r) - ell**2 + (dimension-1)*ell/r + 1 - residual) == 0,
                f"d{dimension} Riccati identity failed")
        require(sp.cancel(sp.diff(r*ell, r) - slope) == 0,
                f"d{dimension} Riccati product derivative identity failed")
        numerator, denominator = _ell_ratio(dimension, i, steps)
        require(sp.cancel(numerator/denominator - ell.subs(r, i/steps)) == 0,
                f"d{dimension} Riccati cell evaluation identity failed")
        for expression in (ell, residual, -sp.diff(ell, r), slope):
            numerator, denominator = sp.fraction(sp.cancel(expression))
            require(all(coefficient > 0 for poly in (numerator, denominator)
                        for _, coefficient in sp.Poly(poly, r).terms()),
                    f"d{dimension} Riccati sign check failed")

    K0, K1 = sp.symbols("K0 K1")
    K2 = K0 + 2*K1/r
    K3 = K1 + 4*K2/r
    for dimension, weight in ((6, r**3*K2/8), (8, r**4*K3/48)):
        normalizer, factor2, factor4 = _kernel_factors(dimension, i, steps)
        scaled_weight = r**2 * (factor2*K0 + factor4*K1) / normalizer
        require(sp.cancel(scaled_weight.subs(i, r*steps) - weight) == 0,
                f"d{dimension} Bessel weight recurrence failed")
        require(sp.diff(factor2, i).is_nonnegative and sp.diff(factor4, i).is_nonnegative,
                f"d{dimension} Bessel cell factors must be nondecreasing")

    z = sp.Symbol("z", positive=True)
    gap = 1 - z + z**2/2 - sp.exp(-z)
    require(gap.subs(z, 0) == 0 and sp.diff(gap, z).subs(z, 0) == 0
            and sp.diff(gap, z, 2) == 1 - sp.exp(-z),
            "integrated exponential majorant identity failed")


def _taylor_exp(argument, degree):
    total = term = Fraction(1)
    for k in range(1, degree + 1):
        term *= argument / k
        total += term
    return total


@cache
def _jensen_panels():
    """Build the positive downward-rounded Jensen weights and root offsets."""
    panels = []
    total_units = 0
    for j in range(96):
        y = Fraction(3*j*j + 3*j + 1, 3072)
        b = PANEL_SCALE * _taylor_exp(-2*y, 79) / 16
        units = b.numerator // b.denominator
        require(0 < y < 9 and units > 0, "Jensen panel: positive weight and mean below nine required")
        offset = ROOT_SCALE**2 * y.numerator // y.denominator
        panels.append((offset, units * ROOT_SCALE))
        total_units += units
    return tuple(panels), Fraction(total_units, PANEL_SCALE)


def _kernel_lower_units(panels, i, steps):
    """Bound A_2 and max(A_4, 1/r) from below at r=i/N."""
    # N divides ROOT_SCALE**2, so only the panel offset needs a floor.
    right_root_units = i * (ROOT_SCALE**2 // steps)
    units2 = units4 = 0
    for offset, weight in panels:
        root = isqrt(right_root_units + offset) + 1
        twice_square = 2 * root * root
        units2 += weight // root
        units4 += weight * (twice_square + ROOT_SCALE**2) // (twice_square * root)
    return units2, max(units4, steps * PANEL_SCALE // i)


def _kernel_factors(dimension, left, steps):
    """Return the normalizer and recurrence factors at left/steps, scaled to integers."""
    if dimension == 6:
        return 8*steps, left, 2*steps
    steps_squared = steps**2
    return 48*steps_squared, 4*left*steps, left**2 + 8*steps_squared


def _cell_kernel_ratio(dimension, panels, i, steps):
    """Bound e**(-r) * r**2/w_D(r) on [(i-1)/N, i/N]."""
    units2, units4 = _kernel_lower_units(panels, i, steps)
    require(units2 > 0 and units4 > 0, "Jensen quadrature: kernel lower bounds must be positive")
    normalizer, factor2, factor4 = _kernel_factors(dimension, i-1, steps)
    return normalizer * PANEL_SCALE, factor2*units2 + factor4*units4


def _ell_ratio(dimension, i, steps):
    """Return the exact numerator and denominator of ell_d(i/steps)."""
    if dimension == 6:
        offset = 2*i + 3*steps
        denominator = 4*i*offset
        return denominator + 10*steps*offset + 15*steps**2, denominator
    offset = 4*i + 9*steps
    denominator = 2*i*offset
    return denominator + 7*steps*offset + 35*steps**2, denominator


def _dual_polynomial(beta, g, s):
    g1 = g[1] if len(g) > 1 else 0
    require(s[0] == 2*(g1-beta), "radial origin cancellation: s[0] must equal 2*(g[1] - beta)")
    r = sp.Symbol("r")
    rate = sp.Rational(beta)
    variable = sp.Poly(r, r, domain=sp.QQ)

    def radial_polynomial(coefficients):
        return variable * sp.Poly.from_list(list(reversed(coefficients)), r, domain=sp.QQ)

    def derivative(polynomial):
        return polynomial.diff() - rate * polynomial

    rg, rs = radial_polynomial(g), radial_polynomial(s)
    numerator = derivative(rs) - derivative(derivative(rg))
    q, remainder = numerator.div(variable)
    require(remainder.is_zero, "radial origin cancellation: dual numerator must be divisible by r")
    require(rg.diff().eval(0) == 1 and rg.eval(0) == rs.eval(0) == 0,
            "radial point-evaluation boundary identity failed")
    return [Fraction(value) for value in reversed(q.all_coeffs())]


def _integer_cell_polynomial(coefficients, steps):
    """Represent p(x/N) over a single exact denominator for integer shifts."""
    scaled = [value / steps**k for k, value in enumerate(coefficients)]
    while len(scaled) > 1 and not scaled[-1]:
        scaled.pop()
    denominator = lcm(*(value.denominator for value in scaled))
    return [int(value * denominator) for value in scaled], denominator


def _cell_bound_and_shift(coefficients):
    """Enclose p(i+z), 0 <= z <= 1, then Horner-shift in place to i+1."""
    lower = upper = coefficients[0]
    for value in coefficients[1:]:
        if value < 0:
            lower += value
        else:
            upper += value
    # Nested Horner multiplication by (z+1), with no rounding or fractions.
    for start in range(len(coefficients)-2, -1, -1):
        for k in range(start, len(coefficients)-1):
            coefficients[k] += coefficients[k+1]
    return max(abs(lower), abs(upper))


def _multiply(p, q):
    product = [0] * (len(p) + len(q) - 1)
    for i, left in enumerate(p):
        for j, right in enumerate(q):
            product[i+j] += left * right
    return product


def _tail_moment(dimension, polynomials, steps, tail, gamma, A, C, panel_mass):
    # The cell shifts now center each polynomial at T, in the variable N(r-T).
    g, s, q = ([Fraction(abs(value) * steps**k, denominator)
                for k, value in enumerate(coefficients)]
               for coefficients, denominator in polynomials)
    squares = [_multiply(p, p) for p in (g, s, q)]
    energy = [Fraction(0)] * max(map(len, squares))
    for square, factor in zip(squares, (1, 1/A, 1/C)):
        for k, value in enumerate(square):
            energy[k] += factor * value
    normalizer, factor2, factor4 = _kernel_factors(dimension, tail, 1)
    kernel_factor = Fraction(normalizer, factor2 + factor4) / panel_mass
    majorant = _multiply(energy, [tail+3, 1])
    # Starting with the zeroth exponential moment, each ratio is (k+1)/gamma.
    moment, integral = 1/gamma, Fraction(0)
    for k, value in enumerate(majorant, 1):
        integral += value * moment
        moment *= k/gamma
    return integral * kernel_factor


def _calibration(dimension, alpha, descriptor):
    require(dimension in (6, 8), "radial calibration: expected dimension six or eight")
    beta, g, s, steps, tail = radial_parameters(descriptor)
    q = _dual_polynomial(beta, g, s)
    _verify_identities()
    panels, panel_mass = _jensen_panels()

    A, C = 2-alpha/2, alpha/2
    gamma = 2*beta - 1
    h = Fraction(1, steps)
    z = gamma*h
    taylor = _taylor_exp(z, 16)
    require(taylor > 0, "radial exponential step: positive Taylor polynomial required")
    step = _ceil_div(EXP_SCALE * taylor.denominator, taylor.numerator)
    require(0 < step < EXP_SCALE, "radial exponential step: rounding stalled at unit weight")
    exp_integral = h * (1 - z/2 + z*z/6)
    integral_num = exp_integral.numerator
    integral_den = exp_integral.denominator * EXP_SCALE

    polynomials = [_integer_cell_polynomial(p, steps) for p in (g, s, q)]
    (g_cell, g_den), (s_cell, s_den), (q_cell, q_den) = polynomials
    g_den2, s_den2, q_den2 = g_den**2, s_den**2, q_den**2
    a, b = alpha.numerator, alpha.denominator
    m = dimension-1
    # D_*(i/N) uses the common denominator 2*b*i²*ell_den.
    A_num, radial_num, slope_num = 4*b-a, 2*b*m*steps**2, 2*(b-a)*m*steps
    q_num, q_denom = EXP_SCALE * 2*b, a*q_den2
    exp_units, cell_units = EXP_SCALE, 0
    for i in range(1, steps*tail + 1):
        ell_num, ell_den = _ell_ratio(dimension, i, steps)
        i2 = i*i
        D_num = (A_num*i2 + radial_num)*ell_den + slope_num*i*ell_num
        D_den = 2*b*i2*ell_den
        g_max = _cell_bound_and_shift(g_cell)
        s_max = _cell_bound_and_shift(s_cell)
        q_max = _cell_bound_and_shift(q_cell)
        energy_units = (_ceil_div(EXP_SCALE * g_max**2, g_den2)
                        + _ceil_div(EXP_SCALE * s_max**2 * D_den, s_den2 * D_num)
                        + _ceil_div(q_num * q_max**2, q_denom))

        kernel_num, kernel_den = _cell_kernel_ratio(dimension, panels, i, steps)
        cell_units += _ceil_div(exp_units * energy_units * kernel_num * integral_num,
                                kernel_den * integral_den)
        exp_units = _ceil_div(exp_units * step, EXP_SCALE)

    tail_moment = _tail_moment(dimension, polynomials, steps, tail, gamma, A, C, panel_mass)
    tail_units = _ceil_div(exp_units * tail_moment.numerator, tail_moment.denominator)
    upper = Fraction(cell_units + tail_units, EXP_SCALE)
    require(upper > 0, "radial calibration: squared norm upper bound must be positive")
    return upper, {
        "kind": descriptor["kind"], "dual_norm_squared_upper": str(upper),
        "q_coefficients": list(map(str, q)), "quadrature_cells": steps*tail,
        "tail_start": tail, "tail_upper": str(Fraction(tail_units, EXP_SCALE)),
        "rounding_scale": EXP_SCALE, "jensen_panel_count": len(panels),
        "jensen_panel_scale": PANEL_SCALE, "sqrt_rounding_scale": ROOT_SCALE,
        "exponential_step_upper_numerator": step,
        "signal_quadratic_reduction": "passed", "radial_integration_identity": "passed",
        "smaller_alpha_square_identity": "passed", "riccati_lower_bound_identities": "passed",
        "bessel_recurrence_identities": "passed",
        "origin_cancellation": "passed", "outward_quadrature": "passed", "infinite_tail": "passed",
    }


def signal_and_comparison(data, numbers):
    """Certify the signal capacity and the strict eventual rectangle margins."""
    alpha, K = (numbers[key] for key in ("alpha", "signal_K"))
    upper, details = _calibration(int(data["dimension_bound"]), alpha, data["radial_calibration"])
    capacity = 1-alpha/2 + 1/upper
    require(K < capacity, "radial signal: requested K must be below the strict certified capacity")

    a, V, M = (numbers[key] for key in ("a", "V", "M"))
    denominator = 1-(1-alpha)*a
    require(denominator > 0, "comparison: lower-density denominator must be positive")
    signal_margin = K-1/V
    lower_margin = K-alpha/denominator
    upper_margin = M-(1-alpha*a)/(1-alpha)
    require(min(signal_margin, lower_margin, upper_margin) > 0,
            "comparison: all three strict rectangle margins are required")
    V_bar = (1/K + min(V, denominator/alpha))/2
    details.update({
        "kappa": str(K), "certified_capacity_lower": str(capacity),
        "capacity_margin": str(capacity-K), "kappa_minus_alpha": str(K-alpha),
        "signal_comparison_margin": str(signal_margin),
        "lower_density_comparison_margin": str(lower_margin),
        "upper_density_margin": str(upper_margin),
        "intermediate_signal_upper_bound": str(V_bar),
    })
    return details
