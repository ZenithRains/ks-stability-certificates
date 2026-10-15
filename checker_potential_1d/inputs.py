"""Strict coefficient schema for the one-dimensional positive-potential contract."""

from checker import require
from checker.inputs import (exact_keys, integer, rational, MAX_COEFFICIENTS)

FIELDS = {
    "alpha", "a", "V", "M", "lo", "hi", "G", "denominator", "delta",
    "h_convexity", "G_derivative", "dimension_bound", "square_S", "square_P", "nonlocal_c",
}
RATIONAL_FIELDS = ("alpha", "a", "V", "M", "delta", "h_convexity", "G_derivative", "square_S", "square_P", "nonlocal_c")


def parameters(data):
    exact_keys(data, FIELDS, "coefficients")
    numbers = {key: rational(data[key], key) for key in RATIONAL_FIELDS}
    require(type(data["dimension_bound"]) is str and data["dimension_bound"] == "1",
            "dimension_bound: only the string '1' is supported")
    denominator = integer(data["denominator"], "denominator")
    require(denominator > 0, "denominator must be positive")
    for key in ("lo", "hi", "G"):
        values = data[key]
        require(type(values) is list and 1 <= len(values) <= MAX_COEFFICIENTS,
                f"{key}: expected 1 to {MAX_COEFFICIENTS} integer coefficients")
        for index, value in enumerate(values):
            integer(value, f"{key}[{index}]")
    require(0 < numbers["alpha"] < 1, "alpha must satisfy 0 < alpha < 1")
    require(0 < numbers["a"] < 1, "a must satisfy 0 < a < 1")
    require(numbers["V"] > 1 and numbers["M"] > 1, "V and M must be greater than 1")
    for key in ("delta", "h_convexity", "G_derivative", "square_S", "square_P"):
        require(numbers[key] > 0, f"{key} must be strictly positive")
    require(numbers["nonlocal_c"] >= 0, "nonlocal_c must be nonnegative")
    return numbers


def validate_archive(data):
    """Validate the historical format without trusting its claimed coverage."""
    exact_keys(data, {"parameters", "checks"}, "subdivision")
    parameters(data["parameters"])
    checks = data["checks"]
    require(type(checks) is list and len(checks) == 11, "subdivision: expected eleven checks")
    names = set()
    for check in checks:
        exact_keys(check, {"name", "degrees", "leaves"}, "subdivision check")
        require(type(check["name"]) is str and check["name"] not in names,
                "subdivision: invalid or duplicate check name")
        names.add(check["name"])
        degrees = check["degrees"]
        require(type(degrees) is list and len(degrees) == 2, "subdivision: invalid degrees")
        for degree in degrees:
            require(0 <= integer(degree, "subdivision degree") <= 132,
                    "subdivision degree is outside supported range")
        leaves = check["leaves"]
        require(type(leaves) is list and 1 <= len(leaves) <= 10000,
                "subdivision: invalid leaf count")
        for leaf in leaves:
            exact_keys(leaf, {"box", "minimum", "depth"}, "subdivision leaf")
            require(type(leaf["box"]) is list and len(leaf["box"]) == 4,
                    "subdivision: a box needs four rational endpoints")
            a, b, c, d = (rational(v, "subdivision box", max_digits=1000) for v in leaf["box"])
            require(0 <= a < b <= 1 and 0 <= c < d <= 1,
                    "subdivision: box is outside the unit square")
            require(rational(leaf["minimum"], "subdivision minimum", max_digits=1000) >= 0,
                    "subdivision: a claimed minimum is negative")
            require(0 <= integer(leaf["depth"], "subdivision depth") <= 55,
                    "subdivision: invalid depth")
    return data
