"""Replay the five Phase 1B witnesses using only standard-library arithmetic."""

import argparse
from fractions import Fraction
import hashlib
import json
from math import comb, factorial
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
CONTRACT_ID = "ks-joint-entropy-piecewise-multidim-v1"
CONTRACT = ROOT / "docs" / "contract-piecewise-multidim.md"
REFERENCE = ROOT / "verification" / "multidim-20261128" / "arithmetic.json"
CERTIFICATES = {
    "all-d-0783": "all",
    "d-le-3-08555": "3",
    "d-le-5-0834": "5",
    "d-le-7-0822": "7",
    "d-le-9-08145": "9",
}
RATIONAL_FIELDS = (
    "alpha", "a", "V", "M", "signal_K", "potential_coefficient",
    "delta", "h_convexity", "modified_G_derivative",
)
SIZE_LIMIT = 8 * 1024 * 1024
DIGIT_LIMIT = 120
DEPTH_LIMIT = 55
NODE_LIMIT = 10_000
PASSED = "passed"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def parse_integer(token):
    require(len(token.removeprefix("-")) <= DIGIT_LIMIT, "oversized JSON integer")
    return int(token)


def reject_number(token):
    raise ValueError(f"forbidden JSON number {token!r}")


def read_json(path):
    require(path.is_file(), f"{path}: expected regular file")
    with path.open("rb") as source:
        raw = source.read(SIZE_LIMIT + 1)
    require(len(raw) <= SIZE_LIMIT, f"{path}: exceeds 8 MiB")
    try:
        data = json.loads(raw, object_pairs_hook=unique_object, parse_int=parse_integer,
                          parse_float=reject_number, parse_constant=reject_number)
    except (ValueError, RecursionError) as error:
        raise ValueError(f"{path}: {error}") from error
    return data, hashlib.sha256(raw).hexdigest()


def keys(value, expected, where):
    require(type(value) is dict and set(value) == set(expected), f"{where}: wrong object keys")


def bounded_list(value, lower, upper, where):
    require(type(value) is list and lower <= len(value) <= upper,
            f"{where}: invalid array length")


def rational(value, where):
    message = f"{where}: expected a canonical bounded rational string"
    require(type(value) is str and len(value) <= 2 * DIGIT_LIMIT + 2, message)
    parts = value.split("/")
    require(1 <= len(parts) <= 2, message)
    digits = [parts[0].removeprefix("-"), *parts[1:]]
    require(all(1 <= len(part) <= DIGIT_LIMIT and part.isascii() and part.isdecimal()
                for part in digits), message)
    require(len(parts) == 1 or int(parts[1]) > 0, message)
    result = Fraction(value)
    require(str(result) == value, message)
    return result


def require_same(actual, expected, where):
    """Equality of JSON data, with types and array ordering preserved."""
    require(type(actual) is type(expected), f"{where}: JSON type mismatch")
    if type(expected) is dict:
        keys(actual, expected, where)
        for key in expected:
            require_same(actual[key], expected[key], f"{where}.{key}")
    elif type(expected) is list:
        require(len(actual) == len(expected), f"{where}: array length mismatch")
        for index, (left, right) in enumerate(zip(actual, expected)):
            require_same(left, right, f"{where}[{index}]")
    else:
        require(actual == expected, f"{where}: value mismatch")


def parse_parameters(data):
    keys(data, (*RATIONAL_FIELDS, "contract_id", "dimension_bound", "radial_calibration",
                "denominator", "h_knots", "h_curvatures", "signal_knots",
                "modified_G_derivatives"), "coefficients")
    require(data["contract_id"] == CONTRACT_ID, "unexpected contract_id")
    require(data["dimension_bound"] in CERTIFICATES.values(), "invalid dimension_bound")
    numbers = {key: rational(data[key], key) for key in RATIONAL_FIELDS}
    alpha, a, V, M, K, c, delta, h0, m0 = (numbers[key] for key in RATIONAL_FIELDS)
    require(0 < alpha < K < 1, "expected 0 < alpha < K < 1")
    require(0 < a < 1 < min(V, M), "invalid rectangle")
    require(c >= 0 and min(delta, h0, m0) > 0, "invalid potential or shape margins")
    denominator = data["denominator"]
    require(type(denominator) is int and 1 <= denominator <= 10**24,
            "invalid common denominator")

    partitions = []
    for knot_key, row_key, endpoint in (
            ("h_knots", "h_curvatures", M),
            ("signal_knots", "modified_G_derivatives", V)):
        bounded_list(data[knot_key], 3, 33, knot_key)
        knots = [rational(knot, knot_key) for knot in data[knot_key]]
        require(knots[0] == a and knots[-1] == endpoint and 1 in knots
                and all(lo < hi for lo, hi in zip(knots, knots[1:])), f"{knot_key}: invalid knots")
        count = len(knots) - 1
        rows = data[row_key]
        bounded_list(rows, count, count, row_key)
        for row in rows:
            bounded_list(row, 1, 17, row_key)
            require(all(type(value) is int for value in row), f"{row_key}: expected integers")
        partitions.append(knots)
    require((len(partitions[0]) - 1) * (len(partitions[1]) - 1) <= 1024,
            "joint cell limit exceeded")
    return numbers, partitions


class Polynomial:
    """Sparse power coefficients indexed by (x degree, y degree); x also serves as r."""

    def __init__(self, terms):
        self.terms = {powers: Fraction(value) for powers, value in terms.items() if value}

    @staticmethod
    def univariate(coefficients):
        return Polynomial({(i, 0): value for i, value in enumerate(coefficients)})

    def __add__(self, other):
        if not isinstance(other, Polynomial):
            other = Polynomial.univariate([other])
        terms = self.terms.copy()
        for powers, value in other.terms.items():
            terms[powers] = terms.get(powers, 0) + value
        return Polynomial(terms)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-1 * other)

    def __mul__(self, other):
        if not isinstance(other, Polynomial):
            return Polynomial({powers: value * other for powers, value in self.terms.items()})
        terms = {}
        for (i, j), a in self.terms.items():
            for (k, ell), b in other.terms.items():
                powers = (i + k, j + ell)
                terms[powers] = terms.get(powers, 0) + a * b
        return Polynomial(terms)

    __rmul__ = __mul__

    def derivative(self):
        return Polynomial({(i - 1, j): i * value for (i, j), value in self.terms.items() if i})

    def primitive(self):
        return Polynomial({(i + 1, j): value / (i + 1) for (i, j), value in self.terms.items()})

    def at(self, x):
        return sum((value * x**i for (i, _), value in self.terms.items()), Fraction(0))

    def on_y(self):
        return Polynomial({(0, i): value for (i, _), value in self.terms.items()})

    def degrees(self):
        return [max((powers[axis] for powers in self.terms), default=0) for axis in (0, 1)]

    def coefficients(self):
        return [self.terms.get((i, 0), Fraction(0)) for i in range(self.degrees()[0] + 1)]


def divide(numerator, divisor):
    """Long division of univariate polynomials, including all remainder terms."""
    remainder = numerator.coefficients()
    divisor = divisor.coefficients()
    quotient = [Fraction(0)] * max(1, len(remainder) - len(divisor) + 1)
    for shift in range(len(remainder) - len(divisor), -1, -1):
        factor = remainder[shift + len(divisor) - 1] / divisor[-1]
        quotient[shift] = factor
        for i, coefficient in enumerate(divisor):
            remainder[shift + i] -= factor * coefficient
    return Polynomial.univariate(quotient), Polynomial.univariate(remainder)


X = Polynomial.univariate([0, 1])
Y = X.on_y()


def odd_comparison(dimension, descriptor, alpha, K):
    keys(descriptor, ("kind", "beta", "g", "b"), "radial_calibration")
    require(descriptor["kind"] == "generalized-odd-polynomial", "invalid radial kind")
    beta = rational(descriptor["beta"], "beta")
    require(Fraction(1, 2) < beta <= 12, "beta outside (1/2, 12]")
    for key in ("g", "b"):
        bounded_list(descriptor[key], 1, 17, f"radial {key}")
    g, b = (Polynomial.univariate([rational(value, key) for value in descriptor[key]])
            for key in ("g", "b"))
    require(g.at(0) == 1, "g(0) must equal 1")

    kernels = {3: ([1], 1), 5: ([1, 1], 3), 7: ([3, 3, 1], 15), 9: ([15, 15, 6, 1], 105)}
    d = int(dimension)
    P, c_d = Polynomial.univariate([1]), 1
    for lower in range(3, d, 2):
        P = (X + lower - 2) * P - X * P.derivative()
        c_d *= lower
        require((P.coefficients(), c_d) == kernels[lower + 2], "kernel recurrence mismatch")

    coefficients = P.coefficients()
    p0 = P.at(0)
    require(all(value > 0 for value in coefficients), "kernel positivity failed")
    require(sum(value * factorial(i + 1) for i, value in enumerate(coefficients)) == c_d,
            "kernel mass mismatch")
    require((d - 2) * p0 == c_d, "kernel origin normalization mismatch")
    W = X * P
    # Clear denominators in L' + L^2 + (d-1)L/r - 1, with L = L_num/W.
    L_num = X * P.derivative() - (X + d - 2) * P
    ode = (L_num.derivative() * W - L_num * W.derivative() + L_num * L_num
           + (d - 1) * L_num * P - W * W)
    require(not ode.terms, "kernel elliptic ODE failed")

    r_squared = X * X
    gradient = ((r_squared * (2 - alpha / 2) + (d - 1)) * P
                - (1 - alpha) * (d - 1) * L_num)
    require(all(value > 0 for value in gradient.coefficients()), "radial gradient positivity failed")
    weighted_g, weighted_s = W * g, W * gradient * b

    def shifted_derivative(poly):
        return poly.derivative() - beta * poly

    numerator = shifted_derivative(weighted_s) - shifted_derivative(shifted_derivative(weighted_g))
    q, remainder = divide(numerator, W)
    require(not remainder.terms, "full radial polynomial divisibility failed")
    require((W * q).terms == numerator.terms, "interior radial dual identity failed")
    require(weighted_g.at(0) == weighted_s.at(0) == 0
            and weighted_g.derivative().at(0) == p0 > 0, "radial dual boundary failed")

    gamma = 2 * beta - 1
    normalization = c_d / p0**2
    norm = W * (g * g + r_squared * P * gradient * b * b + (2 / alpha) * q * q)
    J = normalization * sum(value * factorial(i) / gamma**(i + 1)
                            for i, value in enumerate(norm.coefficients()))
    require(J > 0, "radial dual squared norm must be positive")
    capacity = 1 - alpha / 2 + 1 / J
    require(K < capacity, "radial capacity margin must be strictly positive")
    return {
        "kind": "generalized-odd-polynomial",
        "kernel_P": list(map(str, coefficients)),
        "kernel_c": c_d,
        "kernel_mass": "1",
        "kernel_normalization": str(normalization),
        "gradient_polynomial": list(map(str, gradient.coefficients())),
        "q_coefficients": list(map(str, q.coefficients())),
        "dual_norm_squared": str(J),
        "certified_capacity_lower": str(capacity),
        "capacity_margin": str(capacity - K),
    }


def signal_checks(dimension, descriptor, numbers):
    alpha, K, a, V, M = (numbers[key] for key in ("alpha", "signal_K", "a", "V", "M"))
    if dimension == "all":
        require(descriptor is None, "all dimensions require a null radial_calibration")
        square_residual = 4 * K**2 - 4 * K + alpha**2
        require(Fraction(1, 2) < K < 1 and square_residual < 0,
                "strict all-dimension capacity failed")
        comparison = {
            "kind": "all-dimension-square",
            "radicand": str(1 - alpha**2),
            "root_required": str(2 * K - 1),
            "radicand_minus_required_square": str(-square_residual),
        }
    else:
        comparison = odd_comparison(dimension, descriptor, alpha, K)

    floor_numerator = 1 - (1 - alpha) * a
    margins = (K - 1 / V, K - alpha / floor_numerator, M - (1 - alpha * a) / (1 - alpha))
    require(min(margins) > 0, "all three rectangle margins must be strictly positive")
    V_bar = (1 / K + min(V, floor_numerator / alpha)) / 2
    comparison.update(
        kappa=str(K), kappa_minus_alpha=str(K - alpha),
        signal_comparison_margin=str(margins[0]),
        lower_density_comparison_margin=str(margins[1]),
        upper_density_margin=str(margins[2]),
        intermediate_signal_upper_bound=str(V_bar),
    )
    return comparison


def legendre_pieces(rows, denominator):
    # Rodrigues' formula in the coordinate x on [0, 1] gives P_n(2x-1).
    return [
        Polynomial.univariate([
            sum(Fraction(row[n] * (-1)**(n - j) * comb(n, j) * comb(n + j, j), denominator)
                for n in range(j, len(row)))
            for j in range(len(row))
        ])
        for row in rows
    ]


def anchored_primitives(pieces, knots, label):
    """Integrate from the left endpoint, then subtract the common value at one."""
    integrals = []
    left_value = Fraction(0)
    for piece, lo, hi in zip(pieces, knots, knots[1:]):
        integral = piece.primitive() * (hi - lo) + left_value
        integrals.append(integral)
        left_value = integral.at(1)
    equilibrium = knots.index(1)
    anchor = integrals[equilibrium].at(0)
    integrals = [integral - anchor for integral in integrals]

    require(integrals[equilibrium - 1].at(1) == integrals[equilibrium].at(0) == 0,
            f"{label}: equilibrium anchor failed")
    for left, right in zip(integrals, integrals[1:]):
        require(left.at(1) == right.at(0), f"{label}: a knot is discontinuous")
    for integral, piece, lo, hi in zip(integrals, pieces, knots, knots[1:]):
        require(integral.derivative().terms == (piece * (hi - lo)).terms,
                f"{label}: differentiation in physical coordinates failed")
    return integrals


def affine_weights(degree, lo, hi):
    """Power coefficients of (lo + (hi-lo)*t)^n for 0 <= n <= degree."""
    return [[comb(n, i) * lo**(n - i) * (hi - lo)**i for i in range(n + 1)]
            for n in range(degree + 1)]


def check_polynomials(data, numbers, partitions):
    h_knots, g_knots = partitions
    denominator = data["denominator"]
    alpha, c, M, delta = (numbers[key] for key in ("alpha", "potential_coefficient", "M", "delta"))
    k = legendre_pieces(data["h_curvatures"], denominator)
    m = legendre_pieces(data["modified_G_derivatives"], denominator)
    hp = anchored_primitives(k, h_knots, "h'")
    h = anchored_primitives(hp, h_knots, "h")
    G = anchored_primitives([piece + c * alpha * M for piece in m], g_knots, "G")
    eq_h, eq_g = h_knots.index(1), g_knots.index(1)
    curvatures = (k[eq_h - 1].at(1), k[eq_h].at(0))
    require(sum(curvatures) == 2, "mean one-sided equilibrium curvature normalization failed")

    checks = {}
    for i, piece in enumerate(k):
        checks[f"curvature_{i}"] = piece - numbers["h_convexity"]
    for j, piece in enumerate(m):
        checks[f"modified_G_{j}"] = piece - numbers["modified_G_derivative"]
    equilibrium_orders = {}
    for i, (lo, hi) in enumerate(zip(h_knots, h_knots[1:])):
        for j, (bottom, top) in enumerate(zip(g_knots, g_knots[1:])):
            name = f"joint_{i}_{j}"
            adjoining = i in (eq_h - 1, eq_h) and j in (eq_g - 1, eq_g)
            # Orient both local coordinates outward from equilibrium on its four cells.
            x0, x1 = (1, 0) if adjoining and hi == 1 else (0, 1)
            y0, y1 = (1, 0) if adjoining and top == 1 else (0, 1)
            s = X * ((x1 - x0) * (hi - lo)) + (lo + x0 * (hi - lo))
            r = Y * ((y1 - y0) * (top - bottom)) + (bottom + y0 * (top - bottom))
            H, Hp, multiplier = h[i], hp[i], G[j]
            if x0:
                H, Hp = (reverse_interval(piece) for piece in (H, Hp))
            if y0:
                multiplier = reverse_interval(multiplier)
            H = s * Hp - H
            q, z = s - 1, r - 1
            residual = (s * q * Hp - (alpha * H + multiplier.on_y()) * (s - r)
                        + c * s * q * z - delta * (q * q + z * z))
            if not adjoining:
                checks[f"{name}_rectangle"] = residual
                continue

            order = min((i + j for i, j in residual.terms), default=2)
            require(order >= 2, f"{name}: equilibrium vanishing order below two")
            equilibrium_orders[name] = order
            for triangle in (0, 1):
                # These unit coordinates already contain the signed physical displacements.
                # Substitution and division by rho^2 also retain its rho=0 edge.
                checks[f"{name}_triangle{triangle}"] = Polynomial({
                    (i + j - 2, j if triangle == 0 else i): value
                    for (i, j), value in residual.terms.items()
                })
    n, m_count = len(k), len(m)
    require(len(equilibrium_orders) == 4 and len(checks) == n + m_count + n * m_count + 4,
            "incomplete polynomial family")
    return checks, curvatures, equilibrium_orders


def reverse_interval(piece):
    powers = affine_weights(piece.degrees()[0], 1, 0)
    return Polynomial.univariate([
        sum(value * powers[n][i] for (n, _), value in piece.terms.items() if n >= i)
        for i in range(len(powers))
    ])


def bernstein_weights(degree, lo, hi):
    """Bernstein coefficients of powers of the coordinate on an affine leaf."""
    powers = affine_weights(degree, lo, hi)
    return [
        [sum(powers[n][i] * Fraction(comb(j, i), comb(degree, i))
             for i in range(min(n, j) + 1))
         for n in range(degree + 1)]
        for j in range(degree + 1)
    ]


def bernstein_minimum(poly, degrees, box, cache):
    nx, ny = degrees
    x0, x1, y0, y1 = box
    for key in ((nx, x0, x1), (ny, y0, y1)):
        if key not in cache:
            cache[key] = bernstein_weights(*key)
    x_weights, y_weights = cache[nx, x0, x1], cache[ny, y0, y1]
    # Apply the two basis transforms successively to the exact power coefficients.
    columns = [
        [(i, value) for (i, j), value in poly.terms.items() if j == k]
        for k in range(ny + 1)
    ]
    x_transformed = [
        [sum(value * x_row[i] for i, value in column) for column in columns]
        for x_row in x_weights
    ]
    return min(
        sum(value * weight for value, weight in zip(row, y_row))
        for row in x_transformed
        for y_row in y_weights
    )


def dyadic_depth(lo, hi, where):
    reciprocal_width = 1 / (hi - lo)
    count = reciprocal_width.numerator
    require(reciprocal_width.denominator == 1 and count & (count - 1) == 0
            and (lo * count).denominator == 1, f"{where}: invalid dyadic box")
    return count.bit_length() - 1


def exact_tiling(boxes, one_dimensional, where):
    # For univariate checks the archive encodes the interval as a strip of height 1.
    measure = Fraction(0)
    active = []
    for lo, hi, bottom, top in sorted(boxes):
        active = [(end, low, high) for end, low, high in active if end > lo]
        require(all(top <= low or high <= bottom for _, low, high in active),
                f"{where}: overlapping open interiors")
        active.append((hi, bottom, top))
        measure += hi - lo if one_dimensional else (hi - lo) * (top - bottom)
    require(measure == 1, f"{where}: incomplete cover, total measure {measure}")


def verify_cover(archived, polynomials):
    bounded_list(archived, len(polynomials), len(polynomials), "checks")
    cache = {}
    checked = []
    minimum = None
    for check, (name, poly) in zip(archived, polynomials.items()):
        keys(check, ("name", "degrees", "leaves"), name)
        require(check["name"] == name, f"expected ordered check {name}, got {check['name']!r}")
        degrees = poly.degrees()
        require_same(check["degrees"], degrees, f"{name}.degrees")
        one_dimensional = name.startswith(("curvature_", "modified_G_"))
        leaves = check["leaves"]
        # A complete binary subdivision with N leaves has 2*N-1 visited nodes.
        bounded_list(leaves, 1, (NODE_LIMIT + 1) // 2, f"{name}.leaves")
        boxes, checked_leaves = [], []
        previous_depth = 0
        for index, leaf in enumerate(leaves):
            where = f"{name}.leaves[{index}]"
            keys(leaf, ("box", "minimum", "depth"), where)
            bounded_list(leaf["box"], 4, 4, f"{where}.box")
            box = tuple(rational(value, f"{where}.box") for value in leaf["box"])
            lo, hi, bottom, top = box
            require(0 <= lo < hi <= 1 and 0 <= bottom < top <= 1, f"{where}: invalid box")
            require(not one_dimensional or (bottom, top) == (0, 1),
                    f"{where}: univariate interval must span the dummy axis")
            depth = dyadic_depth(lo, hi, where) + dyadic_depth(bottom, top, where)
            require(previous_depth <= depth <= DEPTH_LIMIT, f"{where}: invalid leaf order or depth")
            require_same(leaf["depth"], depth, f"{where}.depth")
            previous_depth = depth
            claimed = rational(leaf["minimum"], f"{where}.minimum")
            actual = bernstein_minimum(poly, degrees, box, cache)
            require(actual > 0, f"{where}: a Bernstein coefficient is nonpositive")
            require(actual == claimed, f"{where}: Bernstein minimum mismatch")
            minimum = actual if minimum is None else min(minimum, actual)
            boxes.append(box)
            checked_leaves.append({"box": list(map(str, box)), "minimum": str(actual), "depth": depth})
        exact_tiling(boxes, one_dimensional, name)
        checked.append({"name": name, "degrees": degrees, "leaves": checked_leaves})
    return checked, minimum


def replay(directory, expected_dimension):
    data, coefficient_hash = read_json(directory / "coefficients.json")
    numbers, partitions = parse_parameters(data)
    require(data["dimension_bound"] == expected_dimension, f"{directory.name}: dimension mismatch")
    comparisons = signal_checks(expected_dimension, data["radial_calibration"], numbers)
    polynomials, curvatures, equilibrium_orders = check_polynomials(data, numbers, partitions)

    archive, archive_hash = read_json(directory / "subdivision.json")
    keys(archive, ("parameters", "checks"), "subdivision")
    require_same(archive["parameters"], data, "subdivision.parameters")
    checks, minimum = verify_cover(archive["checks"], polynomials)
    leaves = [leaf for check in checks for leaf in check["leaves"]]
    return {
        "certificate": directory.name,
        "alpha_max": str(numbers["alpha"]),
        "dimension_bound": expected_dimension,
        "coefficients_sha256": coefficient_hash,
        "subdivision_sha256": archive_hash,
        "comparisons": comparisons,
        "continuous_domain_checks": len(checks),
        "joint_rectangle_cells": (len(partitions[0]) - 1) * (len(partitions[1]) - 1),
        "subrectangles": len(leaves),
        "maximum_depth": max(leaf["depth"] for leaf in leaves),
        "minimum_bernstein": str(minimum),
        "one_sided_equilibrium_curvatures": list(map(str, curvatures)),
        "equilibrium_orders": equilibrium_orders,
    }, data, checks


def source_hashes(filenames):
    combined, individual = hashlib.sha256(), {}
    for filename in sorted(filenames):
        raw = (ROOT / filename).read_bytes()
        combined.update(filename.encode() + b"\0" + raw)
        individual[filename] = hashlib.sha256(raw).hexdigest()
    return combined.hexdigest(), individual


def compare_reference(reference, result, data, checks, provenance):
    expected = {key: result[key] for key in (
        "certificate", "alpha_max", "dimension_bound", "coefficients_sha256",
        "continuous_domain_checks", "joint_rectangle_cells", "subrectangles", "maximum_depth",
    )}
    # Match the primary receipt's status fields alongside the replayed quantities.
    comparison_statuses = ["smaller_alpha_square_identity"]
    if result["dimension_bound"] == "all":
        comparison_statuses.append("square_identity")
    else:
        comparison_statuses.extend((
            "kernel_recurrence", "kernel_elliptic_identity", "pole_cancellation",
            "point_evaluation_boundary", "interior_dual_identity", "exact_exponential_moments",
            "signal_quadratic_reduction",
        ))
    expected.update(
        provenance, contract_id=CONTRACT_ID, status="algebra-certified", pde_reviewed=False,
        alpha_range="0 < alpha <= alpha_max", parameters=data, checks=checks,
        comparisons={**result["comparisons"], **dict.fromkeys(comparison_statuses, PASSED)},
        normalization=PASSED, segment_continuity=PASSED,
        smaller_alpha_entropy_identity=PASSED, smaller_alpha_gradient_identity=PASSED,
        archived_subdivision={"present": True, "used_for_acceptance": False,
                              "sha256": result["subdivision_sha256"], "matches_recomputed": True},
    )
    require_same(reference, expected, f"arithmetic.{result['certificate']}")


def run(results, receipt):
    family = ROOT / "certificates-piecewise-multidim"
    require({path.name for path in family.iterdir() if path.is_dir()} == set(CERTIFICATES),
            "unexpected certificate directory set")
    # Replay all covers before consulting the reference receipt.
    for name, dimension in CERTIFICATES.items():
        results.append(replay(family / name, dimension))

    reference, receipt["arithmetic_sha256"] = read_json(REFERENCE)
    keys(reference, ("contract_id", "pde_reviewed", "status", "certificates", "failures"), "arithmetic")
    require_same({key: value for key, value in reference.items() if key != "certificates"},
                 {"contract_id": CONTRACT_ID, "pde_reviewed": False, "status": "algebra-certified",
                  "failures": []}, "arithmetic header")
    bounded_list(reference["certificates"], len(CERTIFICATES), len(CERTIFICATES),
                 "arithmetic.certificates")
    own, own_files = source_hashes(
        f"checker_piecewise_multidim/{name}.py"
        for name in ("__init__", "__main__", "core", "inputs", "recipe", "signal"))
    shared, shared_files = source_hashes(
        f"checker/{name}.py" for name in ("__init__", "inputs", "bernstein"))
    provenance = {
        "contract_sha256": hashlib.sha256(CONTRACT.read_bytes()).hexdigest(),
        "checker_sha256": own,
        "checker_sources_sha256": own_files,
        "shared_checker_sha256": shared,
        "shared_sources_sha256": shared_files,
    }
    for archived, (result, data, checks) in zip(reference["certificates"], results):
        compare_reference(archived, result, data, checks, provenance)
        print(f"PASS {result['certificate']}: {result['continuous_domain_checks']} checks, "
              f"{result['subrectangles']} leaves, depth {result['maximum_depth']}")
    receipt.update(provenance, discrepancies_against_arithmetic=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    results = []
    receipt = {"contract_id": CONTRACT_ID, "pde_reviewed": False}
    try:
        run(results, receipt)
    except (OSError, ValueError) as error:
        receipt.update({"independent-stdlib-fraction-replayed": "failed", "reason": str(error)})
        print(f"Replay failed: {error}", file=sys.stderr)
    else:
        receipt["independent-stdlib-fraction-replayed"] = PASSED
        print("All five replays passed with zero discrepancies against arithmetic.json.")
    receipt["certificates"] = [result for result, _, _ in results]
    if args.output:
        args.output.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    return int(receipt["independent-stdlib-fraction-replayed"] != PASSED)


if __name__ == "__main__":
    sys.exit(main())
