"""Strict data-only schema for even radial calibrations and entropy witnesses."""

import json

from checker import require
from checker.inputs import rational as parse_rational

from . import CONTRACT_ID

RATIONAL_FIELDS = ("alpha", "a", "V", "M", "signal_K", "potential_coefficient",
                   "delta", "h_convexity", "modified_G_derivative")
FIELDS = set(RATIONAL_FIELDS) | {
    "contract_id", "dimension_bound", "radial_calibration", "denominator",
    "h_knots", "h_curvatures", "signal_knots", "modified_G_derivatives",
}
RADIAL_FIELDS = {"kind", "beta", "g", "s", "steps_per_unit", "tail_start"}
CALIBRATION_KIND = "even-jensen-polynomial"
DIMENSION_BOUNDS = ("2", "4")


def _exact_keys(value, fields, context):
    require(type(value) is dict and value.keys() == fields,
            f"{context}: expected exactly {', '.join(sorted(fields))}")


def _integer(value, context):
    require(type(value) is int, f"{context}: expected a JSON integer")
    require(abs(value) < 10**120, f"{context}: integer exceeds 120 digits")
    return value


def knot_values(data, key):
    return [parse_rational(value, f"{key}[{index}]")
            for index, value in enumerate(data[key])]


def radial_parameters(calibration):
    _exact_keys(calibration, RADIAL_FIELDS, "radial_calibration")
    require(type(calibration["kind"]) is str and calibration["kind"] == CALIBRATION_KIND,
            f"radial_calibration: expected {CALIBRATION_KIND}")
    beta = parse_rational(calibration["beta"], "radial beta")
    require(1 < 2 * beta and beta <= 12, "radial beta: expected 1/2 < beta <= 12")
    polynomials = []
    for key in ("g", "s"):
        values = calibration[key]
        require(type(values) is list and 1 <= len(values) <= 25,
                f"radial {key}: expected 1 to 25 rational coefficients")
        polynomials.append([parse_rational(value, f"radial {key}[{index}]")
                            for index, value in enumerate(values)])
    g, s = polynomials
    require(g[0] == 1, "radial g[0]: must equal one")
    steps = _integer(calibration["steps_per_unit"], "radial steps_per_unit")
    tail = _integer(calibration["tail_start"], "radial tail_start")
    require(32 <= steps <= 32768 and (steps & (steps - 1)) == 0,
            "radial steps_per_unit: expected a power of two between 32 and 32768")
    require(4 <= tail <= 32, "radial tail_start: expected an integer between 4 and 32")
    require(steps * tail <= 524288, "radial steps_per_unit * tail_start exceeds 524288")
    return beta, g, s, steps, tail


def parameters(data):
    _exact_keys(data, FIELDS, "coefficients")
    require(type(data["contract_id"]) is str and data["contract_id"] == CONTRACT_ID,
            f"contract_id: expected {CONTRACT_ID}")
    dimension = data["dimension_bound"]
    require(type(dimension) is str and dimension in DIMENSION_BOUNDS,
            "dimension_bound: expected the string '2' or '4'")
    numbers = {key: parse_rational(data[key], key) for key in RATIONAL_FIELDS}
    alpha, a, V, M = (numbers[key] for key in ("alpha", "a", "V", "M"))
    require(0 < alpha < 1, "alpha must lie strictly between zero and one")
    require(0 < a < 1 < min(V, M), "rectangle requires 0 < a < 1 < V,M")
    require(alpha < numbers["signal_K"] < 1, "signal_K must satisfy alpha < K < 1")
    require(numbers["potential_coefficient"] >= 0, "potential_coefficient must be nonnegative")
    for key in ("delta", "h_convexity", "modified_G_derivative"):
        require(numbers[key] > 0, f"{key}: margin must be positive")
    denominator = _integer(data["denominator"], "denominator")
    require(denominator >= 1, "denominator must be positive")

    for knot_key, row_key, upper, limit in (
            ("h_knots", "h_curvatures", M, 33),
            ("signal_knots", "modified_G_derivatives", V, 21)):
        knots = data[knot_key]
        require(type(knots) is list and 2 <= len(knots) <= limit,
                f"{knot_key}: expected 2 to {limit} rational knots")
        nodes = knot_values(data, knot_key)
        require(nodes[0] == a and nodes[-1] == upper,
                f"{knot_key}: endpoints must match the complete rectangle")
        require(1 in nodes and all(left < right for left, right in zip(nodes, nodes[1:])),
                f"{knot_key}: knots must increase strictly and contain one")
        rows = data[row_key]
        require(type(rows) is list and len(rows) == len(nodes) - 1,
                f"{row_key}: expected one coefficient row per segment")
        for index, values in enumerate(rows):
            context = f"{row_key}[{index}]"
            require(type(values) is list and 1 <= len(values) <= 17,
                    f"{context}: expected 1 to 17 integer coefficients")
            for j, value in enumerate(values):
                _integer(value, f"{context}[{j}]")

    equilibrium = knot_values(data, "h_knots").index(1)
    left = sum(data["h_curvatures"][equilibrium - 1])
    right = sum((-1)**j * value for j, value in enumerate(data["h_curvatures"][equilibrium]))
    require(left + right == 2 * denominator, "mean equilibrium curvature normalization failed")
    radial_parameters(data["radial_calibration"])
    return numbers


def expected_check_names(data):
    h_nodes = knot_values(data, "h_knots")
    g_nodes = knot_values(data, "signal_knots")
    names = [f"curvature_{i}" for i in range(len(h_nodes) - 1)]
    names += [f"modified_G_{j}" for j in range(len(g_nodes) - 1)]
    for i, (left, right) in enumerate(zip(h_nodes, h_nodes[1:])):
        for j, (lower, upper) in enumerate(zip(g_nodes, g_nodes[1:])):
            if 1 in (left, right) and 1 in (lower, upper):
                names.extend(f"joint_{i}_{j}_triangle{t}" for t in (0, 1))
            else:
                names.append(f"joint_{i}_{j}_rectangle")
    return names


def validate_archive(data, generated):
    """Match the regenerated ordered cover, including every JSON value's type."""
    _exact_keys(data, {"parameters", "checks"}, "subdivision")
    require(data == generated, "subdivision: archive differs from the recomputed cover")
    # Python equality treats booleans and integers as equal.
    require(json.dumps(data, sort_keys=True) == json.dumps(generated, sort_keys=True),
            "subdivision: archive types differ from the recomputed cover")
