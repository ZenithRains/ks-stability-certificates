"""Bounded, data-only schema for piecewise curvature and floor descriptors."""
from fractions import Fraction

from checker import require
from checker.inputs import exact_keys, integer, rational
from . import CONTRACT_ID
from .floor import validate_floor_descriptor

FIELDS = {
    "contract_id", "alpha", "a", "V", "M", "potential_coefficient", "delta",
    "h_convexity", "modified_G_derivative", "denominator", "h_knots",
    "h_curvatures", "signal_knots", "modified_G_derivatives", "floor",
}
RATIONAL_FIELDS = ("alpha", "a", "V", "M", "potential_coefficient", "delta",
                   "h_convexity", "modified_G_derivative")
MAX_KNOTS = 33
MAX_SEGMENT_COEFFICIENTS = 17
MAX_JOINT_CELLS = 1024


def knot_values(data, key):
    return [rational(value, f"{key}[{index}]")
            for index, value in enumerate(data[key])]


def parameters(data):
    exact_keys(data, FIELDS, "coefficients")
    require(type(data["contract_id"]) is str and data["contract_id"] == CONTRACT_ID,
            "contract_id: expected " + CONTRACT_ID)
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
    validate_floor_descriptor(data["floor"])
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


def validate_archive(data):
    """Validate archived data; acceptance regenerates every complete cover."""
    exact_keys(data, {"parameters", "checks"}, "subdivision")
    parameters(data["parameters"])
    checks = data["checks"]
    expected = expected_check_names(data["parameters"])
    require(type(checks) is list and len(checks) == len(expected),
            "subdivision: complete segment-product check count required")
    names = []
    for check in checks:
        exact_keys(check, {"name", "degrees", "leaves"}, "subdivision check")
        require(type(check["name"]) is str, "subdivision: check name must be a string")
        names.append(check["name"])
        degrees = check["degrees"]
        require(type(degrees) is list and len(degrees) == 2,
                "subdivision: expected two polynomial degrees")
        for degree in degrees:
            require(0 <= integer(degree, "subdivision degree") <= 40,
                    "subdivision: polynomial degree exceeds the fixed recipe")
        leaves = check["leaves"]
        require(type(leaves) is list and 1 <= len(leaves) <= 10000,
                "subdivision: bounded nonempty leaf list required")
        for leaf in leaves:
            exact_keys(leaf, {"box", "minimum", "depth"}, "subdivision leaf")
            box = leaf["box"]
            require(type(box) is list and len(box) == 4,
                    "subdivision: each box needs four endpoints")
            a, b, c, d = (rational(value, "subdivision box", max_digits=1000)
                          for value in box)
            require(0 <= a < b <= 1 and 0 <= c < d <= 1,
                    "subdivision: box must be inside the full unit square")
            require(rational(leaf["minimum"], "subdivision minimum", max_digits=1000) >= 0,
                    "subdivision: certified lower bound must be nonnegative")
            require(0 <= integer(leaf["depth"], "subdivision depth") <= 55,
                    "subdivision: unsupported depth")
    require(names == expected, "subdivision: all ordered segment-product checks required")
    return data
