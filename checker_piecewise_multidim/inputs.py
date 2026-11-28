"""Bounded data-only schema for piecewise entropy and signal witnesses."""
from fractions import Fraction
import json

from checker import require
from checker.inputs import exact_keys, integer, rational
from . import CONTRACT_ID

FIELDS = {
    "contract_id", "dimension_bound", "alpha", "a", "V", "M", "signal_K",
    "radial_calibration", "potential_coefficient", "delta",
    "h_convexity", "modified_G_derivative", "denominator", "h_knots",
    "h_curvatures", "signal_knots", "modified_G_derivatives",
}
RATIONAL_FIELDS = ("alpha", "a", "V", "M", "signal_K", "potential_coefficient",
                   "delta", "h_convexity", "modified_G_derivative")
DIMENSION_BOUNDS = ("all", "3", "5", "7", "9")
MAX_KNOTS = 33
MAX_SEGMENT_COEFFICIENTS = 17
MAX_JOINT_CELLS = 1024
MAX_RADIAL_COEFFICIENTS = 17


def knot_values(data, key):
    return [rational(value, f"{key}[{index}]")
            for index, value in enumerate(data[key])]


def validate_radial_descriptor(dimension, calibration):
    if dimension == "all":
        require(calibration is None, "radial_calibration: expected null for dimension_bound all")
        return
    exact_keys(calibration, {"kind", "beta", "g", "b"}, "radial_calibration")
    require(calibration["kind"] == "generalized-odd-polynomial",
            "radial_calibration: expected generalized-odd-polynomial")
    beta = rational(calibration["beta"], "radial beta")
    require(Fraction(1, 2) < beta <= 12, "radial beta: expected 1/2 < beta <= 12")
    for key in ("g", "b"):
        values = calibration[key]
        require(type(values) is list and 1 <= len(values) <= MAX_RADIAL_COEFFICIENTS,
                f"radial {key}: expected 1 to {MAX_RADIAL_COEFFICIENTS} rational coefficients")
        for index, value in enumerate(values):
            rational(value, f"radial {key}[{index}]")
    require(calibration["g"][0] == "1", "radial g[0]: must equal one")


def parameters(data):
    exact_keys(data, FIELDS, "coefficients")
    require(type(data["contract_id"]) is str and data["contract_id"] == CONTRACT_ID,
            "contract_id: expected " + CONTRACT_ID)
    dimension = data["dimension_bound"]
    require(type(dimension) is str and dimension in DIMENSION_BOUNDS,
            "dimension_bound: expected one of 'all', '3', '5', '7', '9'")
    numbers = {key: rational(data[key], key) for key in RATIONAL_FIELDS}
    alpha, a, V, M = (numbers[key] for key in ("alpha", "a", "V", "M"))
    require(0 < alpha < 1, "alpha must lie strictly between zero and one")
    require(0 < a < 1 < min(V, M), "rectangle requires 0 < a < 1 < V,M")
    require(numbers["potential_coefficient"] >= 0,
            "potential_coefficient must be nonnegative")
    require(min(numbers[key] for key in
                ("delta", "h_convexity", "modified_G_derivative")) > 0,
            "all dissipation and shape margins must be positive")
    denominator = integer(data["denominator"], "denominator")
    require(0 < denominator <= 10**24,
            "denominator must be a positive integer at most 10^24")
    for knot_key, coefficient_key, upper in (
            ("h_knots", "h_curvatures", M),
            ("signal_knots", "modified_G_derivatives", V)):
        knots = data[knot_key]
        require(type(knots) is list and 3 <= len(knots) <= MAX_KNOTS,
                f"{knot_key}: expected three to {MAX_KNOTS} rational knots")
        nodes = knot_values(data, knot_key)
        require(nodes[0] == a and nodes[-1] == upper,
                f"{knot_key}: endpoints must match the complete rectangle")
        require(Fraction(1) in nodes and all(left < right for left, right
                                            in zip(nodes, nodes[1:])),
                f"{knot_key}: knots must increase strictly and contain one")
        rows = data[coefficient_key]
        require(type(rows) is list and len(rows) == len(nodes)-1,
                f"{coefficient_key}: one coefficient row per complete segment")
        for index, values in enumerate(rows):
            context = f"{coefficient_key}[{index}]"
            require(type(values) is list
                    and 1 <= len(values) <= MAX_SEGMENT_COEFFICIENTS,
                    context + ": expected one to seventeen integer coefficients")
            for j, value in enumerate(values):
                integer(value, f"{context}[{j}]")
    require(len(data["h_curvatures"]) * len(data["modified_G_derivatives"])
            <= MAX_JOINT_CELLS, "joint rectangle cell count exceeds 1024")
    equilibrium = knot_values(data, "h_knots").index(Fraction(1))
    left = sum(data["h_curvatures"][equilibrium-1])
    right = sum(value * (-1)**j for j, value
                in enumerate(data["h_curvatures"][equilibrium]))
    require(left + right == 2 * denominator,
            "normalization: mean one-sided equilibrium curvature must equal one")
    require(alpha < numbers["signal_K"] < 1, "signal_K must satisfy alpha < K < 1")
    validate_radial_descriptor(dimension, data["radial_calibration"])
    return numbers


def expected_check_names(data):
    h_nodes = knot_values(data, "h_knots")
    g_nodes = knot_values(data, "signal_knots")
    names = [f"curvature_{i}" for i in range(len(h_nodes)-1)]
    names += [f"modified_G_{j}" for j in range(len(g_nodes)-1)]
    for i, (left, right) in enumerate(zip(h_nodes, h_nodes[1:])):
        for j, (lower, upper) in enumerate(zip(g_nodes, g_nodes[1:])):
            if Fraction(1) in (left, right) and Fraction(1) in (lower, upper):
                names.extend(f"joint_{i}_{j}_triangle{t}" for t in (0, 1))
            else:
                names.append(f"joint_{i}_{j}_rectangle")
    return names


def validate_archive(data, generated):
    """Require the same complete, typed JSON data as the newly generated cover."""
    exact_keys(data, {"parameters", "checks"}, "subdivision")
    require(data == generated, "subdivision: archive differs from the recomputed cover")
    # Python equality treats bool and int as equal. JSON preserves their types.
    require(json.dumps(data, sort_keys=True) == json.dumps(generated, sort_keys=True),
            "subdivision: archive types differ from the recomputed cover")
