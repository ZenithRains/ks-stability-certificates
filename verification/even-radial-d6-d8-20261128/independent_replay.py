"""Replay the fixed dimension-six and dimension-eight witnesses with the standard library."""

import argparse
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path
import sys

CONTRACT = "ks-joint-entropy-even-radial-d6-d8-v1"
CERTIFICATES = (("d-le-6-08275", "6", "331/400", 223, 705, 11),
                ("d-le-8-08175", "8", "327/400", 223, 614, 10))
MAX_BYTES = 8 * 1024 * 1024
MAX_DIGITS = 120
PANEL_SCALE = 10**24
ROOT_SCALE = 2**26
SCALE = 10**60
SCALARS = {
    "alpha", "a", "V", "M", "signal_K", "potential_coefficient", "delta",
    "h_convexity", "modified_G_derivative",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def matching(actual, expected, where):
    """Compare JSON recursively, including types and array order."""
    require(type(actual) is type(expected), f"{where}: JSON type differs")
    if isinstance(actual, dict):
        require(actual.keys() == expected.keys(), f"{where}: keys differ")
        for key in actual:
            matching(actual[key], expected[key], f"{where}.{key}")
    elif isinstance(actual, list):
        require(len(actual) == len(expected), f"{where}: list length differs")
        for index, (left, right) in enumerate(zip(actual, expected)):
            matching(left, right, f"{where}[{index}]")
    else:
        require(actual == expected, f"{where}: {actual!r} differs from {expected!r}")


def read_json(path):
    def object_pairs(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"{path}: duplicate key {key!r}")
            result[key] = value
        return result

    def integer(token):
        require(len(token.removeprefix("-")) <= MAX_DIGITS,
                f"{path}: integer exceeds {MAX_DIGITS} digits")
        return int(token)

    def forbidden(token):
        raise ValueError(f"{path}: forbidden JSON number {token!r}")

    with path.open("rb") as source:
        raw = source.read(MAX_BYTES + 1)
    require(len(raw) <= MAX_BYTES, f"{path}: exceeds 8 MiB")
    try:
        value = json.loads(raw, object_pairs_hook=object_pairs, parse_int=integer,
                           parse_float=forbidden, parse_constant=forbidden)
    except (UnicodeError, json.JSONDecodeError, RecursionError) as exc:
        raise ValueError(f"{path}: invalid JSON: {exc}") from exc
    return value, hashlib.sha256(raw).hexdigest()


def keys(value, expected, where):
    require(type(value) is dict and value.keys() == expected, f"{where}: unexpected keys")


def array(value, low, high, where):
    require(type(value) is list and low <= len(value) <= high,
            f"{where}: array length outside [{low}, {high}]")
    return value


def rational(value, where):
    require(type(value) is str and len(value) <= 2 * MAX_DIGITS + 2,
            f"{where}: expected a bounded rational string")
    parts = value.removeprefix("-").split("/")
    require(len(parts) <= 2 and all(
        1 <= len(part) <= MAX_DIGITS and part.isascii() and part.isdecimal()
        for part in parts
    ), f"{where}: invalid rational components")
    require(len(parts) == 1 or int(parts[1]) > 0, f"{where}: zero denominator")
    number = F(value)
    require(str(number) == value, f"{where}: rational is not canonical")
    return number


def parse_coefficients(data):
    keys(data, SCALARS | {
        "contract_id", "dimension_bound", "radial_calibration", "denominator",
        "h_knots", "h_curvatures", "signal_knots", "modified_G_derivatives",
    }, "coefficients")
    require(data["contract_id"] == CONTRACT, "wrong contract ID")
    require(data["dimension_bound"] in ("6", "8"), "invalid dimension label")
    values = {key: rational(data[key], key) for key in SCALARS}
    alpha, a, V, M, K, c = (values[key] for key in (
        "alpha", "a", "V", "M", "signal_K", "potential_coefficient"))
    require(0 < alpha < K < 1 and 0 < a < 1 < min(V, M) and c >= 0,
            "invalid scalar range")
    require(all(values[key] > 0 for key in ("delta", "h_convexity", "modified_G_derivative")),
            "all entropy margins must be positive")
    require(type(data["denominator"]) is int and data["denominator"] > 0,
            "denominator must be a positive integer")

    knots = []
    for knot_key, row_key, end, limit in (
        ("h_knots", "h_curvatures", M, 33),
        ("signal_knots", "modified_G_derivatives", V, 21),
    ):
        nodes = [rational(value, knot_key) for value in array(data[knot_key], 2, limit, knot_key)]
        require(nodes[0] == a and nodes[-1] == end and 1 in nodes
                and all(left < right for left, right in zip(nodes, nodes[1:])),
                f"{knot_key}: invalid endpoints, ordering, or equilibrium knot")
        for row in array(data[row_key], len(nodes) - 1, len(nodes) - 1, row_key):
            require(all(type(value) is int for value in array(row, 1, 17, row_key)),
                    f"{row_key}: expected integer coefficients")
        knots.append(nodes)

    descriptor = data["radial_calibration"]
    keys(descriptor, {"kind", "beta", "g", "s", "steps_per_unit", "tail_start"}, "calibration")
    require(descriptor["kind"] == "even-jensen-polynomial", "invalid calibration kind")
    beta = rational(descriptor["beta"], "beta")
    require(F(1, 2) < beta <= 12, "invalid beta")
    g, s = ([rational(value, key) for value in array(descriptor[key], 1, 25, key)]
            for key in ("g", "s"))
    require(g[0] == 1, "g(0) must equal one")
    N, T = descriptor["steps_per_unit"], descriptor["tail_start"]
    require(type(N) is int and 32 <= N <= 32768 and N & (N - 1) == 0,
            "invalid power-of-two steps_per_unit")
    require(type(T) is int and 4 <= T <= 32 and N * T <= 524288, "invalid tail or cell count")
    return values, knots, (beta, g, s, N, T)


class Poly:
    """Sparse rational power basis with a fixed number of indeterminates."""

    def __init__(self, arity, terms):
        self.arity = arity
        self.terms = {power: F(value) for power, value in terms.items() if value}

    @classmethod
    def univariate(cls, coefficients):
        return cls(1, {(k,): value for k, value in enumerate(coefficients)})

    @classmethod
    def variables(cls, arity):
        return tuple(cls(arity, {tuple(int(i == j) for i in range(arity)): 1})
                     for j in range(arity))

    def constant(self, value):
        return Poly(self.arity, {(0,) * self.arity: value})

    def __add__(self, other):
        other = other if isinstance(other, Poly) else self.constant(other)
        terms = self.terms.copy()
        for power, value in other.terms.items():
            terms[power] = terms.get(power, 0) + value
        return Poly(self.arity, terms)

    __radd__ = __add__

    def __neg__(self):
        return Poly(self.arity, {power: -value for power, value in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if not isinstance(other, Poly):
            return Poly(self.arity, {power: other * value for power, value in self.terms.items()})
        terms = {}
        for a, left in self.terms.items():
            for b, right in other.terms.items():
                power = tuple(i + j for i, j in zip(a, b))
                terms[power] = terms.get(power, 0) + left * right
        return Poly(self.arity, terms)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        product = self.constant(1)
        for _ in range(exponent):
            product *= self
        return product

    def coefficients(self):
        return [self.terms.get((k,), F(0)) for k in range(self.degrees()[0] + 1)]

    def degrees(self):
        return tuple(max((powers[i] for powers in self.terms), default=0)
                     for i in range(self.arity))

    def derivative(self):
        return Poly(1, {(k - 1,): k * value for (k,), value in self.terms.items() if k})

    def primitive(self):
        return Poly(1, {(k + 1,): value / (k + 1) for (k,), value in self.terms.items()})

    def value(self, x):
        return sum((value * x**k for (k,), value in self.terms.items()), F(0))

    def lift(self, x):
        return sum((value * x**k for (k,), value in self.terms.items()), x.constant(0))


def identity(expression, name):
    require(not expression.terms, f"{name}: nonzero polynomial difference")


def riccati_identities():
    r, = Poly.variables(1)
    slopes = {}
    for D, shift, correction, residual, product_derivative, origin in (
        (6, F(3, 2), F(15, 8), F(15, 64)*(8*r+9),
         F(1, 8)*(8*r**2+24*r+3), F(15, 4)),
        (8, F(9, 4), F(35, 8), F(35, 16)*(5*r+7),
         F(1, 16)*(16*r**2+72*r+11), F(49, 9)),
    ):
        den = r*(r+shift)
        num = den + F(D-1, 2)*(r+shift) + correction
        derivative_num = num.derivative()*den - num*den.derivative()
        product_num = num*den + r*derivative_num
        identity(derivative_num - num**2 + den**2 + (D-1)*num*(r+shift)
                 - residual, f"D={D} Riccati residual")
        identity(product_num - r**2*product_derivative, f"D={D} derivative of r*ell")
        for part in (num, den, residual, -derivative_num, product_num):
            require(part.terms and min(part.terms.values()) > 0,
                    f"D={D}: slope or derivative sign failed")
        require(num.degrees() == den.degrees()
                and num.value(0)/shift == origin < D-2
                and num.coefficients()[-1] == den.coefficients()[-1],
                f"D={D}: slope endpoint limits failed")
        slopes[D] = num, den
    return slopes


def kernel_identities():
    r, K0, K1 = Poly.variables(3)
    # These are r*K2 and r^2*K3. The factors of r cancel in w_D/r^2.
    rK2 = r*K0 + 2*K1
    r2K3 = r**2*K1 + 4*rK2
    x, = Poly.variables(1)
    factors = {6: (8, x, x.constant(2)), 8: (48, 4*x, x**2+8)}
    for D, recurrence in ((6, rK2), (8, r2K3)):
        normalizer, factor2, factor4 = factors[D]
        nu = D//2-1
        require(normalizer == 2**nu * math.factorial(nu), f"D={D}: weight normalization")
        identity(factor2.lift(r)*K0 + factor4.lift(r)*K1 - recurrence,
                 f"D={D} Bessel recurrence")
        for factor in (factor2, factor4):
            require(all(value >= 0 for value in factor.terms.values()),
                    f"D={D}: recurrence factors must be nonnegative and nondecreasing")
    y, = Poly.variables(1)
    gap = (1+y)**2 - (1+y**2)
    identity(gap - 2*y, "sinh substitution comparison with 1/r")
    return factors


def common_identities():
    alpha, theta, U2, V2, BV2, G2, BG2, BD2, BH2 = Poly.variables(9)

    def signal(a, u2):
        return (1-a)*u2 + F(1, 2)*a*(V2 + BV2 + G2) + F(3, 2)*a*BG2 + a*BH2

    Q = signal(alpha, U2)
    identity(signal(theta*alpha, U2) - theta*Q - (1-theta)*U2, "scaled signal")
    reduced = ((1-F(1, 2)*alpha)*V2 + F(1, 2)*alpha*G2 + (1-alpha)*BD2
               + alpha*BH2 + (2-F(1, 2)*alpha)*BG2 + F(1, 2)*alpha*BV2)
    identity(signal(alpha, V2 + 2*BG2 + BD2) - reduced, "quadratic reduction")

    a, m, r, slope, first, second = Poly.variables(6)
    # The entire mixed-term identity below is multiplied by r^2.
    raw = (1-a)*(r*second + m*first)**2 + a*((r*second)**2 + m*first**2)
    mixed = 2*(1-a)*m*r*second*first
    integrated = -(1-a)*m*(m - r*slope - 1)*first**2
    identity(raw - mixed + integrated - ((r*second)**2
             + (m + (1-a)*m*r*slope)*first**2), "radial integration")

    R, H, G, s, r, alpha, c, theta, derivative, M = Poly.variables(10)

    def joint(aa, cc, gg):
        return R - (aa*H + gg)*(s-r) + cc*s*(s-1)*(r-1)

    identity(joint(theta*alpha, theta*c, theta*G)
             - (1-theta)*R - theta*joint(alpha, c, G), "scaled entropy")
    identity(theta*derivative - (theta*c)*(theta*alpha)*M
             - theta*(derivative-c*alpha*M) - theta*(1-theta)*c*alpha*M, "scaled gradient")


def taylor(argument, degree):
    return sum((argument**k / math.factorial(k) for k in range(degree + 1)), F(0))


def jensen_panels():
    x, = Poly.variables(1)
    for p in (F(1, 2), F(3, 2)):
        # Factor exp(-2*y)*(r+y)**(-p-2) from the second derivative.
        first = -2*x-p
        second = x*(first.derivative()-2*first) - (p+1)*first
        identity(second - (4*x**2+4*p*x+p*(p+1)), "Jensen convexity")
        require(min(second.terms.values()) > 0, "nonpositive Jensen convexity coefficient")
    table = []
    for j in range(96):
        left, right = F(j, 32), F(j + 1, 32)
        y = (right**3 - left**3) / (3*(right - left))
        units = math.floor(PANEL_SCALE * taylor(-2*y, 79) / 16)
        require(y == F(3*j*j + 3*j + 1, 3072) and 0 < y < 9 and units > 0,
                f"Jensen panel {j}: invalid mean or mass")
        tail_gap = (x+3)**2 - (x+y)
        require(min(tail_gap.terms.values()) > 0, f"Jensen panel {j}: tail root comparison")
        table.append((y, F(units, PANEL_SCALE)))
    return table


def ceil_div(numerator, denominator):
    return -(-numerator // denominator)


def scaled_integer_coefficients(polynomials, N):
    rows = [[value / N**k for k, value in enumerate(poly.coefficients())]
            for poly in polynomials]
    denominator = math.lcm(*(value.denominator for row in rows for value in row))
    return [[int(denominator*value) for value in row] for row in rows], denominator


def horner(coefficients, value):
    total = coefficients[-1]
    for coefficient in coefficients[-2::-1]:
        total = total*value + coefficient
    return total


def consecutive_values(coefficients, first, last):
    """Evaluate an integer polynomial on consecutive integers by finite differences."""
    degree = len(coefficients) - 1
    if last-first <= degree:
        yield from (horner(coefficients, i) for i in range(first, last+1))
        return
    values = [horner(coefficients, first+i) for i in range(degree+1)]
    differences = []
    while values:
        differences.append(values[0])
        values = [right-left for left, right in zip(values, values[1:])]
    indices = range(degree)
    for _ in range(first, last+1):
        yield differences[0]
        for k in indices:
            differences[k] += differences[k+1]


def cell_bounds(poly, N, cells):
    """Yield exact shifted-cell bounds as integer numerators over a fixed denominator."""
    (coefficients,), denominator = scaled_integer_coefficients((poly,), N)
    # The kth coefficient at shift i is p^(k)(i)/k! in the scaled variable.
    # Evaluate each such integer polynomial by forward differences.
    shifted = ([math.comb(j, k)*coefficients[j] for j in range(k, len(coefficients))]
               for k in range(len(coefficients)))
    sequences = [consecutive_values(row, 0, cells-1) for row in shifted]

    def bounds():
        for a0, *higher in zip(*sequences, strict=True):
            lo = a0 + sum(value for value in higher if value < 0)
            hi = a0 + sum(value for value in higher if value > 0)
            yield max(abs(lo), abs(hi))

    return bounds(), denominator


def panel_kernel(table, N):
    root_square = ROOT_SCALE**2
    offsets = [(math.floor(y * root_square), int(b * PANEL_SCALE) * ROOT_SCALE)
               for y, b in table]
    stride, remainder = divmod(root_square, N)
    require(remainder == 0, "root grid must have integral stride")
    root = math.isqrt

    def evaluate(i):
        right = i*stride
        units2 = units4 = 0
        for offset, weight in offsets:
            u = root(right + offset) + 1
            # u^2 > floor(root_square*(r_R+y)), hence u^2 exceeds the rational itself.
            twice_square = 2*u*u
            units2 += weight // u
            units4 += weight * (twice_square+root_square) // (twice_square*u)
        # Floor the whole K1 contribution on each panel before taking the maximum.
        return units2, max(units4, N*PANEL_SCALE//i)

    return evaluate


def dual_polynomials(beta, g_values, s_values):
    r, = Poly.variables(1)
    g, s = map(Poly.univariate, (g_values, s_values))

    def twisted(p):
        return p.derivative() - beta*p

    require(s.value(0) == 2*(g.derivative().value(0) - beta), "origin cancellation failed")
    rg, rs = r*g, r*s
    require(rg.value(0) == rs.value(0) == 0 and rg.derivative().value(0) == 1,
            "point-evaluation boundary data failed")
    numerator = twisted(rs) - twisted(twisted(rg))
    require(numerator.value(0) == 0, "nonzero remainder in division by r")
    q = Poly.univariate(numerator.coefficients()[1:])
    identity(r*q - numerator, "dual polynomial division")
    return g, s, q


def quadrature(D, alpha, calibration, slope, kernel_factors, table):
    beta, g_values, s_values, N, T = calibration
    polynomials = dual_polynomials(beta, g_values, s_values)
    A, C, gamma = 2-alpha/2, alpha/2, 2*beta-1
    z = gamma/N
    step_taylor = taylor(z, 16)
    require(step_taylor > 0, "nonpositive exponential Taylor step")
    step = math.ceil(SCALE / step_taylor)
    require(0 < step < SCALE, "exponential recurrence stalled")
    exp_integral = (1-z/2+z**2/6)/N

    r, = Poly.variables(1)
    ell_num, ell_den = slope
    d_den = r**2 * ell_den
    d_num = A*d_den + (D-1)*ell_den + (1-alpha)*(D-1)*r*ell_num
    (dn, dd), _ = scaled_integer_coefficients((d_num, d_den), N)
    require(min(d_num.terms.values()) > 0 and min(d_den.terms.values()) > 0,
            "gradient weight at positive endpoints must be positive")
    (g_bounds, g_den), (s_bounds, s_den), (q_bounds, q_den) = [
        cell_bounds(poly, N, N*T) for poly in polynomials
    ]
    g_square, s_square = g_den**2, s_den**2
    q_num, q_denom = SCALE*C.denominator, C.numerator*q_den**2
    normalizer, factor2, factor4 = kernel_factors
    (kernel2, kernel4), factor_den = scaled_integer_coefficients((factor2, factor4), N)
    integral_num = exp_integral.numerator * normalizer * factor_den * PANEL_SCALE
    integral_den = exp_integral.denominator * SCALE
    kernel_units = panel_kernel(table, N)
    weight, cells = SCALE, 0
    for i, (g, s, q) in enumerate(zip(g_bounds, s_bounds, q_bounds, strict=True), 1):
        energy = (ceil_div(SCALE*g*g, g_square)
                  + ceil_div(SCALE*s*s*horner(dd, i), s_square*horner(dn, i))
                  + ceil_div(q_num*q*q, q_denom))
        units2, units4 = kernel_units(i)
        require(min(units2, units4) > 0, f"cell {i}: nonpositive Jensen kernel bound")
        kernel = horner(kernel2, i-1)*units2 + horner(kernel4, i-1)*units4
        cells += ceil_div(weight*energy*integral_num, kernel*integral_den)
        weight = ceil_div(weight*step, SCALE)

    # Recompute the Taylor coefficients at T directly for the exact tail.
    majorants = [Poly.univariate(map(abs, poly.lift(r+T).coefficients())) for poly in polynomials]
    g, s, q = majorants
    tail_factor = (factor2+factor4).value(T)
    require(tail_factor == (T+2 if D == 6 else T*T+4*T+8),
            f"D={D}: tail recurrence factor")
    total_mass = sum(b for _, b in table)
    radial_majorant = (normalizer/(tail_factor*total_mass))*(r+T+3)
    tail_poly = radial_majorant * (g**2 + (1/A)*s**2 + (1/C)*q**2)
    integral = sum(value * math.factorial(k) / gamma**(k+1)
                   for (k,), value in tail_poly.terms.items())
    tail_units = math.ceil(weight * integral)
    upper = F(cells + tail_units, SCALE)
    require(upper > 0, "dual norm bound must be positive")
    return upper, {
        "kind": "even-jensen-polynomial",
        "dual_norm_squared_upper": str(upper),
        "q_coefficients": list(map(str, polynomials[2].coefficients())),
        "quadrature_cells": N*T,
        "tail_start": T,
        "tail_upper": str(F(tail_units, SCALE)),
        "rounding_scale": SCALE,
        "jensen_panel_count": len(table),
        "jensen_panel_scale": PANEL_SCALE,
        "sqrt_rounding_scale": ROOT_SCALE,
        "exponential_step_upper_numerator": step,
        "signal_quadratic_reduction": "passed",
        "radial_integration_identity": "passed",
        "smaller_alpha_square_identity": "passed",
        "riccati_lower_bound_identities": "passed",
        "bessel_recurrence_identities": "passed",
        "origin_cancellation": "passed",
        "outward_quadrature": "passed",
        "infinite_tail": "passed",
    }


def comparison(values, upper):
    alpha, K, a, V, M = (values[k] for k in ("alpha", "signal_K", "a", "V", "M"))
    capacity = 1-alpha/2+1/upper
    threshold = 1-(1-alpha)*a
    require(threshold > 0, "lower density denominator must be positive")
    margins = {
        "signal_comparison_margin": K-1/V,
        "lower_density_comparison_margin": K-alpha/threshold,
        "upper_density_margin": M-(1-alpha*a)/(1-alpha),
    }
    require(capacity > K and min(margins.values()) > 0, "nonpositive capacity or rectangle margin")
    V_bar = (1/K + min(V, threshold/alpha))/2
    require(1/K < V_bar < min(V, threshold/alpha), "intermediate signal bound failed")
    # These are the worst lower and upper carrying capacities on 0 < alpha' <= alpha.
    require((1-alpha*V_bar)/(1-alpha) > a and (1-alpha*a)/(1-alpha) < M,
            "carrying capacity does not give strict rectangle entry")
    return {key: str(value) for key, value in {
        **margins, "kappa": K, "certified_capacity_lower": capacity,
        "capacity_margin": capacity-K, "kappa_minus_alpha": K-alpha,
        "intermediate_signal_upper_bound": V_bar,
    }.items()}


def legendre_segments(rows, knots, denominator):
    x, = Poly.variables(1)
    segments = []
    for left, right, row in zip(knots, knots[1:], rows):
        # Rodrigues' formula in the unit interval gives L_j(2t-1).
        unit = [F(0)] * len(row)
        for j, value in enumerate(row):
            for k in range(j + 1):
                unit[k] += F(value, denominator) * (-1)**(j - k) * math.comb(j, k) * math.comb(j+k, k)
        segments.append(Poly.univariate(unit).lift(F(1)/(right-left)*(x-left)))
    return segments


def continuous_primitive(pieces, knots, name):
    result = []
    anchor = F(0)
    for piece, left, right in zip(pieces, knots, knots[1:]):
        primitive = piece.primitive()
        local = primitive + anchor - primitive.value(left)
        result.append(local)
        anchor = local.value(right)

    equilibrium = knots.index(1)
    offset = result[equilibrium].value(1)
    result = [piece - offset for piece in result]
    for index, knot in enumerate(knots[1:-1]):
        require(result[index].value(knot) == result[index+1].value(knot),
                f"{name}: continuity failed at {knot}")
    require(result[equilibrium-1].value(1) == result[equilibrium].value(1) == 0,
            f"{name}: equilibrium anchors failed")
    for piece, primitive in zip(pieces, result):
        identity(primitive.derivative() - piece, f"{name} derivative")
    return result


def entropy_checks(data, values, knots):
    h_nodes, g_nodes = knots
    denominator = data["denominator"]
    k = legendre_segments(data["h_curvatures"], h_nodes, denominator)
    m = legendre_segments(data["modified_G_derivatives"], g_nodes, denominator)
    hp = continuous_primitive(k, h_nodes, "h'")
    h = continuous_primitive(hp, h_nodes, "h")
    alpha, c, M, delta = (values[key] for key in ("alpha", "potential_coefficient", "M", "delta"))
    G = continuous_primitive([piece + c*alpha*M for piece in m], g_nodes, "G")
    equilibrium = h_nodes.index(1)
    require(k[equilibrium-1].value(1) + k[equilibrium].value(1) == 2,
            "mean equilibrium curvature normalization failed")

    x, y = Poly.variables(2)
    for family, nodes, pieces, floor in (
        ("curvature", h_nodes, k, values["h_convexity"]),
        ("modified_G", g_nodes, m, values["modified_G_derivative"]),
    ):
        for index, (left, right, piece) in enumerate(zip(nodes, nodes[1:], pieces)):
            yield f"{family}_{index}", piece.lift(left + (right-left)*x) - floor, True

    for i, (left, right, hi, hpi) in enumerate(zip(h_nodes, h_nodes[1:], h, hp)):
        for j, (bottom, top, Gj) in enumerate(zip(g_nodes, g_nodes[1:], G)):
            prefix = f"joint_{i}_{j}"
            contact = 1 in (left, right) and 1 in (bottom, top)
            if contact:
                s, r = 1+x, 1+y
            else:
                s, r = left+(right-left)*x, bottom+(top-bottom)*y
            hp_s = hpi.lift(s)
            H = s*hp_s - hi.lift(s)
            residual = (s*(s-1)*hp_s - (alpha*H + Gj.lift(r))*(s-r)
                        + c*s*(s-1)*(r-1) - delta*((s-1)**2 + (r-1)**2))
            if not contact:
                yield f"{prefix}_rectangle", residual, False
                continue
            Q, Z = left+right-2, bottom+top-2
            require(all(a+b >= 2 for a, b in residual.terms),
                    f"{prefix}: equilibrium vanishing order below two")
            for triangle in (0, 1):
                transformed = sum(
                    (value * Q**a * Z**b * x**(a+b-2) * y**(b if triangle == 0 else a)
                     for (a, b), value in residual.terms.items()), x.constant(0))
                yield f"{prefix}_triangle{triangle}", transformed, False


def bernstein(polynomial):
    """Convert powers to Bernstein coefficients by binomial moments."""
    nx, ny = polynomial.degrees()
    x_ratios = [[F(math.comb(i, k), math.comb(nx, k)) for k in range(i+1)]
                for i in range(nx+1)]
    y_ratios = [[F(math.comb(j, k), math.comb(ny, k)) for k in range(j+1)]
                for j in range(ny+1)]
    matrix = [[F(0)] * (ny+1) for _ in range(nx+1)]
    for (a, b), coefficient in polynomial.terms.items():
        for i in range(a, nx+1):
            weighted = coefficient * x_ratios[i][a]
            for j in range(b, ny+1):
                matrix[i][j] += weighted * y_ratios[j][b]
    return matrix


def half_rows(rows):
    """Restrict a Bernstein row to each half using explicit binomial averages."""
    weights = [[math.comb(i, j) for j in range(i+1)] for i in range(len(rows[0]))]

    def left_half(row):
        return [sum(value * weight for value, weight in zip(row, stencil)) / (2**i)
                for i, stencil in enumerate(weights)]

    return ([left_half(row) for row in rows],
            [left_half(row[::-1])[::-1] for row in rows])


def ordered_cover(name, polynomial, segment):
    matrix = bernstein(polynomial)
    current = [(matrix, (F(0), F(1), F(0), F(1)))]
    leaves, visited, measure = [], 0, F(0)
    # Both children partition their parent with disjoint interiors. Processing one
    # breadth level at a time also recovers the prescribed archive order.
    for depth in range(56):
        following = []
        for coefficients, (a, b, c, d) in current:
            visited += 1
            require(visited <= 10000, f"{name}: exceeded the node limit")
            minimum = min(map(min, coefficients))
            if minimum >= 0:
                require(minimum > 0, f"{name}: a leaf Bernstein coefficient is zero")
                if segment:
                    require(c == 0 and d == 1, f"{name}: split in a constant coordinate")
                measure += (b-a)*(d-c)
                leaves.append({"box": list(map(str, (a, b, c, d))),
                               "minimum": str(minimum), "depth": depth})
                continue

            require(depth < 55, f"{name}: exceeded the depth limit")
            columns = list(zip(*coefficients))
            corners = (coefficients[0][0], coefficients[0][-1],
                       coefficients[-1][0], coefficients[-1][-1])
            require(min(corners) >= 0, f"{name}: negative exact corner value")

            def variation(rows):
                return max((abs(left-right) for row in rows for left, right in zip(row, row[1:])),
                           default=F(0))

            if variation(columns) > variation(coefficients):
                left, right = half_rows(columns)
                mid = (a+b)/2
                following.extend(((list(zip(*left)), (a, mid, c, d)),
                                  (list(zip(*right)), (mid, b, c, d))))
            else:
                left, right = half_rows(coefficients)
                mid = (c+d)/2
                following.extend(((left, (a, b, c, mid)), (right, (a, b, mid, d))))
        if not following:
            break
        current = following

    require(measure == 1 and visited == 2*len(leaves)-1,
            f"{name}: incomplete unit-domain cover")
    return {"name": name, "degrees": list(polynomial.degrees()), "leaves": leaves}


def validate_archive(archive, data, count):
    keys(archive, {"parameters", "checks"}, "subdivision")
    matching(archive["parameters"], data, "subdivision.parameters")
    for check in array(archive["checks"], count, count, "subdivision.checks"):
        keys(check, {"name", "degrees", "leaves"}, "subdivision check")
        require(type(check["name"]) is str, "expected a check name")
        require(all(type(k) is int and k >= 0
                    for k in array(check["degrees"], 2, 2, "degrees")), "invalid degrees")
        for leaf in array(check["leaves"], 1, 5000, check["name"]):
            keys(leaf, {"box", "minimum", "depth"}, "leaf")
            a, b, c, d = (rational(point, "leaf endpoint")
                          for point in array(leaf["box"], 4, 4, "leaf.box"))
            require(0 <= a < b <= 1 and 0 <= c < d <= 1, "leaf outside the unit square")
            require(rational(leaf["minimum"], "leaf minimum") > 0, "nonpositive archive minimum")
            depth = leaf["depth"]
            require(type(depth) is int and 0 <= depth <= 55, "invalid archive depth")


def source_hashes(root, paths):
    """Reproduce receipt bindings by reading the source files as bytes."""
    bundle = hashlib.sha256()
    individual = {}
    for name in sorted(paths):
        raw = (root / name).read_bytes()
        bundle.update(name.encode() + b"\0" + raw)
        individual[name] = hashlib.sha256(raw).hexdigest()
    return bundle.hexdigest(), individual


def replay(directory, slopes, kernels, table, bindings):
    data, coefficient_hash = read_json(directory / "coefficients.json")
    values, knots, calibration = parse_coefficients(data)
    D = int(data["dimension_bound"])
    density, signal = (len(nodes)-1 for nodes in knots)
    products = density*signal
    count = density + signal + products + 4
    archive_path = directory / "subdivision.json"
    require(archive_path.is_file(), f"{archive_path}: expected a regular file")
    archive, archive_hash = read_json(archive_path)
    validate_archive(archive, data, count)
    upper, comparisons = quadrature(D, values["alpha"], calibration, slopes[D], kernels[D], table)
    comparisons.update(comparison(values, upper))

    checks = [ordered_cover(name, polynomial, segment)
              for name, polynomial, segment in entropy_checks(data, values, knots)]
    require(len(checks) == count, "incomplete list of segment-product checks")
    matching(checks, archive["checks"], f"{directory.name}.subdivision.checks")
    return {
        "contract_id": CONTRACT,
        "status": "algebra-certified",
        "pde_reviewed": False,
        "certificate": directory.name,
        "alpha_max": str(values["alpha"]),
        "alpha_range": "0 < alpha <= alpha_max",
        "dimension_bound": str(D),
        "coefficients_sha256": coefficient_hash,
        **bindings,
        "parameters": data,
        "comparisons": comparisons,
        "normalization": "passed",
        "segment_continuity": "passed",
        "smaller_alpha_entropy_identity": "passed",
        "smaller_alpha_gradient_identity": "passed",
        "continuous_domain_checks": len(checks),
        "joint_rectangle_cells": products,
        "subrectangles": sum(len(check["leaves"]) for check in checks),
        "maximum_depth": max(leaf["depth"] for check in checks for leaf in check["leaves"]),
        "checks": checks,
        # This reproduces the frozen checker's receipt field. The ordered
        # independent regeneration above also starts from coefficients alone.
        "archived_subdivision": {"present": True, "used_for_acceptance": False,
                                 "sha256": archive_hash, "matches_recomputed": True},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write the independent review JSON")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    root = here.parents[1]
    arithmetic_path = here / "arithmetic.json"
    try:
        arithmetic, arithmetic_hash = read_json(arithmetic_path)
        common_identities()
        slopes = riccati_identities()
        kernels = kernel_identities()
        table = jensen_panels()
        own_hash, own_files = source_hashes(root, (
            path.relative_to(root).as_posix()
            for path in (root / "checker_even_radial_d6_d8").glob("*.py")
        ))
        require(len(own_files) == 6, "expected six dimension-six and dimension-eight checker sources")
        shared_hash, shared_files = source_hashes(
            root, ("checker/__init__.py", "checker/inputs.py", "checker/bernstein.py"))
        contract_path = root / "docs/contract-even-radial-d6-d8.md"
        contract_hash = hashlib.sha256(contract_path.read_bytes()).hexdigest()
        bindings = {"checker_sha256": own_hash, "checker_sources_sha256": own_files,
                    "shared_checker_sha256": shared_hash, "shared_sources_sha256": shared_files,
                    "contract_sha256": contract_hash}
        keys(arithmetic, {"contract_id", "status", "pde_reviewed", "certificates", "failures"},
             "arithmetic receipt")
        recorded = array(arithmetic["certificates"], len(CERTIFICATES), len(CERTIFICATES), "receipts")
        receipts = []
        for (name, dimension, alpha, checks, leaves, depth), reference in zip(CERTIFICATES, recorded):
            print(f"Replaying {name}", flush=True)
            receipt = replay(root / "certificates-even-radial-d6-d8" / name,
                             slopes, kernels, table, bindings)
            expected = {"dimension_bound": dimension, "alpha_max": alpha,
                        "continuous_domain_checks": checks, "subrectangles": leaves,
                        "maximum_depth": depth}
            matching({key: receipt[key] for key in expected}, expected, f"{name}.fixed_witness")
            matching(receipt, reference, name)
            receipts.append(receipt)
            print(f"Passed {name}, {receipt['continuous_domain_checks']} checks, "
                  f"{receipt['subrectangles']} leaves, zero discrepancies", flush=True)

        result = {"contract_id": CONTRACT, "pde_reviewed": False, "status": "algebra-certified",
                  "certificates": receipts, "failures": []}
        matching(result, arithmetic, "arithmetic receipt")
        result.update({
            "independent-stdlib-fraction-replayed": "passed",
            "arithmetic_sha256": arithmetic_hash,
            "arithmetic_discrepancies": 0,
            "jensen_table": [{"y": str(y), "b": str(b)} for y, b in table],
        })
        if args.output:
            require(args.output.resolve() != arithmetic_path, "cannot overwrite the reference receipt")
            args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError) as exc:
        print(f"Independent replay failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
