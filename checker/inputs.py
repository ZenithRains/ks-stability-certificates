"""Parse data only; never evaluate expressions or import candidate code."""

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re

from . import VerificationError, require

FIELDS = {
    "alpha", "a", "V", "M", "lo", "hi", "G", "denominator", "delta",
    "h_convexity", "G_derivative", "dimension_bound",
}
RATIONAL_FIELDS = ("alpha", "a", "V", "M", "delta", "h_convexity", "G_derivative")
MAX_INTEGER_DIGITS = 120
MAX_COEFFICIENTS = 65
MAX_FILE_BYTES = 8 * 1024 * 1024
RATIONAL = re.compile(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?\Z")


def exact_keys(value, fields, context):
    require(type(value) is dict, f"{context}: expected a JSON object")
    extra, missing = set(value) - fields, fields - set(value)
    require(not extra and not missing,
            f"{context}: unknown fields {sorted(extra)}; missing fields {sorted(missing)}")


def integer(value, context, *, max_digits=MAX_INTEGER_DIGITS):
    require(type(value) is int, f"{context}: expected a JSON integer, not a float or boolean")
    require(len(str(abs(value))) <= max_digits, f"{context}: integer exceeds {max_digits} digits")
    return value


def rational(value, context, *, max_digits=MAX_INTEGER_DIGITS):
    require(type(value) is str and len(value) <= 2 * max_digits + 2,
            f"{context}: expected a bounded rational string")
    require(RATIONAL.fullmatch(value) is not None,
            f"{context}: expected a canonical integer or numerator/denominator string")
    require(all(len(part.lstrip("-")) <= max_digits for part in value.split("/")),
            f"{context}: rational exceeds {max_digits} digits per integer")
    number = Fraction(value)
    require(str(number) == value, f"{context}: rational must be reduced and canonical")
    return number


def _object_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _forbidden_number(value):
    raise VerificationError(f"JSON floating-point or non-finite number is forbidden: {value}")


def _json_integer(value):
    require(len(value.lstrip("-")) <= MAX_INTEGER_DIGITS,
            f"JSON integer exceeds {MAX_INTEGER_DIGITS} digits")
    return int(value)


def load_json(path):
    path = Path(path)
    require(path.stat().st_size <= MAX_FILE_BYTES, f"{path}: input exceeds size limit")
    raw = path.read_bytes()
    require(len(raw) <= MAX_FILE_BYTES, f"{path}: input exceeds size limit")
    try:
        value = json.loads(raw, object_pairs_hook=_object_pairs, parse_float=_forbidden_number,
                           parse_constant=_forbidden_number, parse_int=_json_integer)
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise VerificationError(f"{path}: invalid JSON: {exc}") from exc
    return value, hashlib.sha256(raw).hexdigest()


def parameters(data):
    exact_keys(data, FIELDS, "coefficients")
    numbers = {key: rational(data[key], key) for key in RATIONAL_FIELDS}
    require(data["dimension_bound"] in ("all", "4") and type(data["dimension_bound"]) is str,
            "dimension_bound: only the strings 'all' and '4' are supported")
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
