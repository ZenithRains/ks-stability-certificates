"""Exact comparison margins and generalized odd-dimensional dual norms."""
from decimal import Decimal
from fractions import Fraction
from math import factorial

import sympy as sp

from checker import require


KERNELS = {
    "3": ((1,), 1),
    "5": ((1, 1), 3),
    "7": ((3, 3, 1), 15),
    "9": ((15, 15, 6, 1), 105),
}
RADIUS = sp.Symbol("r", positive=True)


def _polynomial(coefficients):
    return sp.Poly.from_list(list(reversed(coefficients)), RADIUS, domain=sp.QQ)


def _coefficient_strings(polynomial):
    return [_rational_string(Fraction(value)) for value in reversed(polynomial.all_coeffs())]


def _rational_string(value):
    # Exact moment denominators can exceed Python's decimal conversion limit.
    numerator = str(Decimal(value.numerator))
    if value.denominator == 1:
        return numerator
    return numerator + "/" + str(Decimal(value.denominator))


def kernel_data(dimension, alpha):
    d = int(dimension)
    P, c = _polynomial([1]), 1
    radius = _polynomial([0, 1])
    for lower in range(3, d, 2):
        P = (radius + lower - 2) * P - radius * P.diff()
        c *= lower
        expected, expected_c = KERNELS[str(lower + 2)]
        require(P == _polynomial(expected) and c == expected_c,
                "odd kernel: dimensional recurrence failed")
    require(all(value > 0 for value in P.all_coeffs()),
            "odd kernel: polynomial coefficients must be positive")
    require(sum(value * factorial(degree + 1) for (degree,), value in P.terms()) == c,
            "odd kernel: mass normalization failed")
    require((d - 2) * P.eval(0) == c, "odd kernel: origin normalization failed")
    log_derivative = -1 - (d - 2) / RADIUS + P.diff().as_expr() / P.as_expr()
    require(sp.cancel(sp.diff(log_derivative, RADIUS) + log_derivative**2
                      + (d - 1) * log_derivative / RADIUS - 1) == 0,
            "odd kernel: elliptic ODE identity failed")

    t = 1 - alpha
    A = 2 - alpha / 2
    gradient = ((A * radius**2 + (d - 1)) * P
                + t * (d - 1) * ((radius + d - 2) * P - radius * P.diff()))
    require(all(value > 0 for value in gradient.all_coeffs()),
            "odd energy: gradient polynomial coefficients must be positive")
    return P, c, gradient


def calibration(data, numbers):
    """Reconstruct the radial dual and report its exact squared norm."""
    alpha = numbers["alpha"]
    descriptor = data["radial_calibration"]
    beta = Fraction(descriptor["beta"])
    g = _polynomial([Fraction(value) for value in descriptor["g"]])
    b = _polynomial([Fraction(value) for value in descriptor["b"]])
    P, c, gradient = kernel_data(data["dimension_bound"], alpha)
    radius = _polynomial([0, 1])
    W = radius * P
    s0 = gradient * b
    weighted_g, weighted_s = W * g, W * s0

    def D_beta(polynomial):
        return polynomial.diff() - beta * polynomial

    numerator = D_beta(weighted_s) - D_beta(D_beta(weighted_g))
    q0, remainder = numerator.div(W)
    require(remainder.is_zero, "odd calibration: polynomial pole cancellation failed")
    require((D_beta(D_beta(weighted_g)) - D_beta(weighted_s) + W * q0).is_zero,
            "odd calibration: interior dual identity failed")
    p0 = P.eval(0)
    require(p0 > 0 and weighted_g.eval(0) == 0 and weighted_g.diff().eval(0) == p0
            and weighted_s.eval(0) == 0,
            "odd calibration: normalized point-evaluation boundary failed")

    gamma = 2 * beta - 1
    normalization = Fraction(c) / Fraction(p0)**2
    norm_polynomial = W * (g**2 + radius**2 * P * gradient * b**2 + (2 / alpha) * q0**2)
    J = normalization * sum(
        (Fraction(value) * factorial(degree) / gamma**(degree + 1)
         for (degree,), value in norm_polynomial.terms()), Fraction(0))
    require(J > 0, "odd calibration: the exact squared dual norm must be positive")
    return J, {
        "kind": "generalized-odd-polynomial",
        "kernel_P": _coefficient_strings(P), "kernel_c": c,
        "kernel_mass": "1", "kernel_normalization": str(normalization),
        "gradient_polynomial": _coefficient_strings(gradient),
        "q_coefficients": _coefficient_strings(q0),
        "dual_norm_squared": _rational_string(J),
        "kernel_recurrence": "passed", "kernel_elliptic_identity": "passed",
        "pole_cancellation": "passed", "point_evaluation_boundary": "passed",
        "interior_dual_identity": "passed", "exact_exponential_moments": "passed",
    }


def _signal_identities(check_square):
    alpha, theta = sp.symbols("alpha theta")
    U2, V2, BV2, G0, BG2, BD2, BH2 = sp.symbols("U2 V2 BV2 G0 BG2 BD2 BH2")

    def Q(coefficient):
        return ((1 - coefficient) * U2 + coefficient * (V2 + BV2 + G0) / 2
                + 3 * coefficient * BG2 / 2 + coefficient * BH2)

    require(sp.expand(Q(theta * alpha) - theta * Q(alpha) - (1 - theta) * U2) == 0,
            "smaller-alpha signal identity failed")
    if check_square:
        L, T, root = sp.symbols("L T root")
        kappa = (1 - alpha) * L + alpha / 2
        square = (kappa * V2 + (1 - alpha) * (U2 - 2 * L * T + L**2 * BV2)
                  + (2 * kappa + alpha / 2) * BG2 + alpha * G0 / 2 + alpha * BH2)
        scalar_residual = (1 - alpha) * L * (L - 1) - alpha / 2
        residual = (Q(alpha) - square).subs(T, (V2 + BV2) / 2 + BG2)
        require(sp.expand(residual + scalar_residual * BV2) == 0,
                "all-dimension signal square identity failed")
        L_from_root = (1 + root / (1 - alpha)) / 2
        require(sp.cancel(kappa.subs(L, L_from_root) - (1 + root) / 2) == 0
                and sp.cancel(scalar_residual.subs(L, L_from_root)
                              - (root**2 - (1 - alpha**2)) / (4 * (1 - alpha))) == 0,
                "all-dimension signal square scalar identities failed")
    else:
        reduction = ((1 - alpha / 2) * V2 + alpha * G0 / 2 + (1 - alpha) * BD2
                     + alpha * BH2 + (2 - alpha / 2) * BG2 + alpha * BV2 / 2)
        require(sp.expand(Q(alpha).subs(U2, V2 + 2 * BG2 + BD2) - reduction) == 0,
                "odd signal quadratic reduction failed")


def signal_and_comparison(data, numbers):
    alpha, K, a, V, M = (numbers[key] for key in ("alpha", "signal_K", "a", "V", "M"))
    all_dimensions = data["dimension_bound"] == "all"
    _signal_identities(all_dimensions)
    if all_dimensions:
        radicand = 1 - alpha**2
        root_required = 2 * K - 1
        square_margin = radicand - root_required**2
        require(root_required > 0, "all-dimension signal: expected 2K - 1 > 0")
        require(square_margin > 0, "all-dimension signal: K must be below the strict capacity")
        details = {
            "kind": "all-dimension-square", "radicand": str(radicand),
            "root_required": str(root_required), "radicand_minus_required_square": str(square_margin),
            "square_identity": "passed",
        }
    else:
        J, details = calibration(data, numbers)
        capacity = 1 - alpha / 2 + 1 / J
        require(K < capacity, "odd signal: K must be below the strict certified capacity")
        details.update({
            "certified_capacity_lower": _rational_string(capacity),
            "capacity_margin": _rational_string(capacity - K),
            "signal_quadratic_reduction": "passed",
        })

    denominator = 1 - (1 - alpha) * a
    signal_margin = K - 1 / V
    lower_margin = K - alpha / denominator
    upper_margin = M - (1 - alpha * a) / (1 - alpha)
    require(min(signal_margin, lower_margin, upper_margin) > 0,
            "comparison: all three strict rectangle margins are required")
    V_bar = (1 / K + min(V, denominator / alpha)) / 2
    details.update({
        "kappa": str(K), "kappa_minus_alpha": str(K - alpha),
        "signal_comparison_margin": str(signal_margin),
        "lower_density_comparison_margin": str(lower_margin),
        "upper_density_margin": str(upper_margin),
        "intermediate_signal_upper_bound": str(V_bar),
        "smaller_alpha_square_identity": "passed",
    })
    return details
