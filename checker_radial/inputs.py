"""Bounded data-only schema for dimension-three and dimension-four calibrations."""

from fractions import Fraction

from checker import require
from checker.inputs import exact_keys, integer, rational, MAX_COEFFICIENTS

FIELDS = {
    "alpha", "a", "V", "M", "lo", "hi", "G", "denominator", "delta",
    "h_convexity", "G_derivative", "dimension_bound", "signal_K", "radial_calibration",
}
RATIONAL_FIELDS = ("alpha", "a", "V", "M", "delta", "h_convexity", "G_derivative", "signal_K")
MAX_RADIAL_COEFFICIENTS = 17
MAX_QUADRATURE_CELLS = 524288


def parameters(data):
    exact_keys(data, FIELDS, "coefficients")
    numbers = {key: rational(data[key], key) for key in RATIONAL_FIELDS}
    require(type(data["dimension_bound"]) is str and data["dimension_bound"] in ("3", "4"),
            "dimension_bound: expected the string '3' or '4'")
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
    for key in ("delta", "h_convexity", "G_derivative"):
        require(numbers[key] > 0, f"{key} must be strictly positive")
    require(numbers["alpha"] < numbers["signal_K"] < 1, "signal_K must satisfy alpha < K < 1")
    calibration = data["radial_calibration"]
    require(type(calibration) is dict, "radial_calibration: expected an object")
    if data["dimension_bound"] == "3":
        exact_keys(calibration, {"kind", "beta", "b"}, "radial_calibration")
        require(calibration["kind"] == "d3-polynomial", "radial_calibration: expected d3-polynomial")
        values = calibration["b"]
        require(type(values) is list and 1 <= len(values) <= MAX_RADIAL_COEFFICIENTS,
                f"radial b: expected 1 to {MAX_RADIAL_COEFFICIENTS} rational coefficients")
        for index, value in enumerate(values):
            rational(value, f"radial b[{index}]")
    else:
        exact_keys(calibration, {"kind", "beta", "b", "c", "steps_per_unit", "tail_start"},
                   "radial_calibration")
        require(calibration["kind"] == "d4-quadratic", "radial_calibration: expected d4-quadratic")
        for key in ("b", "c"):
            value = rational(calibration[key], f"radial {key}")
            require(-100 <= value < 0, f"radial {key}: expected -100 <= value < 0")
        steps = integer(calibration["steps_per_unit"], "steps_per_unit")
        tail = integer(calibration["tail_start"], "tail_start")
        require(32 <= steps <= 32768 and steps & (steps-1) == 0,
                "steps_per_unit: expected a power of two from 32 to 32768")
        require(4 <= tail <= 32 and steps*tail <= MAX_QUADRATURE_CELLS,
                "quadrature: tail or total cell count exceeds supported bounds")
    beta = rational(calibration["beta"], "radial beta")
    require(Fraction(1,2) < beta <= 4, "radial beta: expected 1/2 < beta <= 4")
    return numbers


def validate_archive(data):
    """Validate stored covers as data; acceptance always regenerates the cover."""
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
            a,b,c,d = (rational(v, "subdivision box", max_digits=1000) for v in leaf["box"])
            require(0 <= a < b <= 1 and 0 <= c < d <= 1,
                    "subdivision: box is outside the unit square")
            require(rational(leaf["minimum"], "subdivision minimum", max_digits=1000) >= 0,
                    "subdivision: a claimed minimum is negative")
            require(0 <= integer(leaf["depth"], "subdivision depth") <= 55,
                    "subdivision: invalid depth")
    return data
