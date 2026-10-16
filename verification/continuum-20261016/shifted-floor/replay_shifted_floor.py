#!/usr/bin/env python3
"""Independent rational-interval replay of shifted positive floor tests.

This research replay checks scalar comparison boxes. It accepts no entropy
coefficients and changes no existing coefficient checker or contract.

All arithmetic uses Python's standard library. Interval endpoints are rounded
outwards to a fixed dyadic grid after each arithmetic operation. Square roots
use integer square roots; exponentials use a positive Taylor sum and a proved
geometric tail bound. The interval precision and Taylor truncation are fixed
in this source; the mathematical test parameters come from the descriptor.
"""
import argparse
import copy
from fractions import Fraction as F
import hashlib
import json
from math import isqrt
from pathlib import Path
import re
import sys

BITS = 160
GRID = 1 << BITS
EXP_TERMS = 160
SCHEMA = "shifted-positive-floor-research-v1"


class Rejected(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Rejected(message)


def keys(data, expected, context):
    require(type(data) is dict and set(data) == set(expected),
            context + ": unexpected or missing fields")


def rational(value, context):
    require(type(value) is str and re.fullmatch(r"-?[0-9]+(?:/[1-9][0-9]*)?", value),
            context + ": expected a rational string")
    require(len(value) <= 160, context + ": rational string too long")
    result = F(value)
    require(result.numerator.bit_length() <= 256 and result.denominator.bit_length() <= 256,
            context + ": rational size limit exceeded")
    return result


def down(value):
    return F((value.numerator * GRID) // value.denominator, GRID)


def up(value):
    return -down(-value)


class Interval:
    def __init__(self, lo, hi=None):
        lo, hi = F(lo), F(lo if hi is None else hi)
        require(lo <= hi, "interval endpoints are reversed")
        self.lo, self.hi = down(lo), up(hi)

    @staticmethod
    def cast(value):
        return value if isinstance(value, Interval) else Interval(value)

    def __add__(self, other):
        other = self.cast(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) - self

    def __mul__(self, other):
        other = self.cast(other)
        products = [x * y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def reciprocal(self):
        require(not self.lo <= 0 <= self.hi, "interval division crosses zero")
        return Interval(1 / self.hi, 1 / self.lo)

    def __truediv__(self, other):
        return self * self.cast(other).reciprocal()

    def __rtruediv__(self, other):
        return self.cast(other) / self

    def square(self):
        lower = 0 if self.lo <= 0 <= self.hi else min(self.lo ** 2, self.hi ** 2)
        return Interval(lower, max(self.lo ** 2, self.hi ** 2))

    def strings(self):
        return {"lower": str(self.lo), "upper": str(self.hi)}


def sqrt_rational(value):
    require(value >= 0, "negative square-root argument")
    scaled = (value.numerator * GRID * GRID) // value.denominator
    integer = isqrt(scaled)
    lo = F(integer, GRID)
    hi = lo if lo * lo == value else F(integer + 1, GRID)
    require(lo * lo <= value <= hi * hi, "square-root enclosure identity failed")
    return Interval(lo, hi)


def exp_positive(value):
    """Enclose exp(x) for 0<=x<=40 by positive terms and a geometric tail."""
    value = Interval.cast(value)
    require(0 <= value.lo <= value.hi <= 40, "positive exponential argument outside [0,40]")
    total = term = Interval(1)
    for n in range(1, EXP_TERMS + 1):
        term = term * value / n
        total = total + term
    next_term = term * value / (EXP_TERMS + 1)
    ratio = value.hi / (EXP_TERMS + 2)
    require(ratio < 1, "exponential tail ratio must be below one")
    tail_upper = next_term.hi / (1 - ratio)
    return Interval(total.lo, total.hi + tail_upper)


def exp_negative(value):
    return exp_positive(value).reciprocal()


def calibration(S, P, R, A, B):
    """Enclose the adjoint boundary coefficient C and weighted norm N."""
    root = sqrt_rational(S * S - 4 * P)
    p, q = (S - root) / 2, (S + root) / 2
    require(0 < p.lo and p.hi < q.lo and q.hi < 1,
            "the two roots must satisfy 0 < p < q < 1")
    t1 = F(2) * A / (1 + S + P)
    t2 = F(3) * B / (4 + 2 * S + P)
    X = ((q + 1) * t1 + (q + 2) * t2 - (A + B)) / (q - p)
    Y = ((A + B) - (p + 1) * t1 - (p + 2) * t2) / (q - p)
    C = -q * X * exp_negative(p * R) - p * Y * exp_negative(q * R)
    first = X.square() * (1 - exp_negative((1 + 2 * p) * R)) / (1 + 2 * p)
    middle = 2 * X * Y * (1 - exp_negative(Interval((1 + S) * R))) / (1 + S)
    last = Y.square() * (1 - exp_negative((1 + 2 * q) * R)) / (1 + 2 * q)
    tail = t1 * t1 + t1 * t2 + t2 * t2 / 3
    N = exp_positive(Interval(R)) * (first + middle + last + tail)
    I = A + B / 2
    require(I > 0 and N.lo > 0, "mass and squared norm must be positive")
    # The two interface identities are checked independently using interval
    # expressions of the equations, in addition to the explicit solution.
    continuity = X + Y - (t1 + t2)
    flux = p * X + q * Y - (A + B - t1 - 2 * t2)
    require(continuity.lo <= 0 <= continuity.hi and flux.lo <= 0 <= flux.hi,
            "adjoint interface enclosure failed")
    # Applying the adjoint identity to f=1 gives I+C=P int psi.
    moment = X * (1 - exp_negative(p * R)) / p
    moment += Y * (1 - exp_negative(q * R)) / q
    moment += t1 + t2 / 2
    constant_gap = I + C - P * moment
    require(constant_gap.lo <= 0 <= constant_gap.hi,
            "constant-profile identity enclosure failed")
    return {"I": I, "C": C, "N": N, "p": p, "q": q, "X": X, "Y": Y,
            "t1": t1, "t2": t2, "constant_gap": constant_gap}


def replay(data):
    keys(data, {"schema", "alpha", "square_S", "square_P", "initial_a",
                "shift_R", "weight_A", "weight_B", "stages", "target"}, "descriptor")
    require(data["schema"] == SCHEMA, "unsupported schema")
    names = ("alpha", "square_S", "square_P", "initial_a", "shift_R", "weight_A", "weight_B")
    alpha, S, P, initial_a, R, A, B = [rational(data[n], n) for n in names]
    require(0 < alpha < 1 and 0 < S < 1 and 0 < P < F(1, 4), "invalid square parameters")
    require(0 < initial_a < 1, "initial floor outside (0,1)")
    require(0 < R <= 12 and 0 <= A <= 32 and 0 <= B <= 32 and A + B > 0,
            "shifted test requires 0<R<=12 and nonzero nonnegative weights <=32")
    c1 = 2 - alpha / 2 - (S * S + S - 2 * P)
    c0 = alpha / 2 - (P * P + (1 + S) * P)
    K = 1 - alpha / 2 + P * (1 + S)
    require(c1 >= 0 and c0 >= 0, "negative square remainder")
    require(alpha < K < 1, "square coefficient must satisfy alpha<K<1")
    denominator = 1 - (1 - alpha) * initial_a
    initial_margin = K - alpha / denominator
    require(denominator > 0 and initial_margin > 0, "initial raw comparison failed")
    values = calibration(S, P, R, A, B)
    I, C, N = values["I"], values["C"].lo, values["N"].hi
    compatibility = (1 - K) * N - max(F(0), I + C) ** 2
    require(compatibility >= 0, "smaller-alpha compatibility failed")
    raw_stages = data["stages"]
    require(type(raw_stages) is list and 1 <= len(raw_stages) <= 32, "invalid number of stages")
    floor, last_V, stages = initial_a, None, []
    for index, stage in enumerate(raw_stages):
        context = "stage " + str(index)
        keys(stage, {"V", "a_out"}, context)
        V, a_out = [rational(stage[n], context + "." + n) for n in ("V", "a_out")]
        require(V > 1 and floor < a_out < 1, context + ": endpoints do not raise the floor")
        shift = floor * I + C * V
        positive_shift = max(F(0), shift)
        signal = K * V * V + positive_shift ** 2 / N - V
        derivative = 2 * K * V - 1 + (2 * C * shift / N if shift > 0 else 0)
        density = (1 - alpha * V) / (1 - alpha) - a_out
        require(signal > 0, context + ": signal margin failed")
        require(derivative > 0, context + ": derivative margin failed")
        require(density > 0, context + ": density margin failed")
        stages.append({"stage": index, "a_in": str(floor), "V": str(V), "a_out": str(a_out),
                       "signal_margin": str(signal), "derivative_margin": str(derivative),
                       "density_margin": str(density)})
        floor, last_V = a_out, V
    keys(data["target"], {"a", "V", "M"}, "target")
    a, V, M = [rational(data["target"][n], "target." + n) for n in ("a", "V", "M")]
    require(a == floor and V == last_V, "terminal box mismatch")
    upper_margin = M - (1 - alpha * a) / (1 - alpha)
    require(M >= V and upper_margin > 0, "upper-density comparison failed")
    return {"status": "rational-interval-certified scalar comparison box",
            "scope": "one-dimensional normalized model; every lambda>0; positive bounded global classical solutions",
            "parameter_interval": "0<alpha<=" + str(alpha),
            "entropy_coefficient_acceptance": "not part of this research replay",
            "precision_bits": BITS, "exponential_terms": EXP_TERMS,
            "square_coefficient": str(K), "gradient_remainder": str(c1), "signal_remainder": str(c0),
            "initial_margin": str(initial_margin), "I": str(I),
            "C": values["C"].strings(), "N": values["N"].strings(),
            "p": values["p"].strings(), "q": values["q"].strings(),
            "constant_identity_residual": values["constant_gap"].strings(),
            "smaller_alpha_compatibility_margin": str(compatibility),
            "stages": stages, "terminal_box": data["target"], "upper_density_margin": str(upper_margin)}


def self_tests(data):
    replay(data)
    controls = []
    def reject(label, mutation):
        changed = copy.deepcopy(data)
        mutation(changed)
        try:
            replay(changed)
        except Rejected as exc:
            controls.append({"control": label, "status": "rejected", "reason": str(exc)})
            return
        raise AssertionError("control was accepted: " + label)
    reject("negative test weight", lambda d: d.update(weight_B="-1"))
    reject("zero shift", lambda d: d.update(shift_R="0"))
    reject("zero test", lambda d: d.update(weight_A="0", weight_B="0"))
    reject("unknown claimed boundary coefficient", lambda d: d.update(claimed_C="0"))
    reject("invalid square remainder", lambda d: d.update(square_P="6/25"))
    reject("invalid initial floor", lambda d: d.update(initial_a="9/10"))
    reject("lowered signal barrier", lambda d: d["stages"][0].update(V=str(F(d["stages"][0]["V"]) - F(1, 100000))))
    reject("raised density floor", lambda d: d["stages"][0].update(a_out=str(F(d["stages"][0]["a_out"]) + F(1, 1000000))))
    reject("terminal mismatch", lambda d: d["target"].update(a="1/2"))
    reject("invalid upper-density barrier", lambda d: d["target"].update(M="1"))
    for value in [F(0), F(1, 4), F(2), F(19, 7)]:
        s = sqrt_rational(value)
        require(s.lo ** 2 <= value <= s.hi ** 2, "sqrt control failed")
    # Elementary rigorous bounds for exp(1), plus its reciprocal identity.
    e = exp_positive(Interval(1))
    require(F(2718, 1000) < e.lo < e.hi < F(2719, 1000), "exp(1) bounds failed")
    inv = exp_negative(Interval(1))
    prod = e * inv
    require(prod.lo <= 1 <= prod.hi, "exponential reciprocal control failed")
    return {"status": "passed", "rejection_controls": controls,
            "elementary_interval_controls": 6}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("descriptor", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    raw = args.descriptor.read_bytes()
    require(len(raw) <= 65536, "descriptor is too large")
    data = json.loads(raw)
    receipt = replay(data)
    receipt["descriptor_sha256"] = hashlib.sha256(raw).hexdigest()
    receipt["replay_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    if args.self_test:
        receipt["controls"] = self_tests(data)
    output = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(output)
        print(json.dumps({"status": receipt["status"], "terminal_box": receipt["terminal_box"],
                          "stages": len(receipt["stages"]), "receipt": str(args.output)}, sort_keys=True))
    else:
        sys.stdout.write(output)


if __name__ == "__main__":
    try:
        main()
    except (Rejected, ValueError, KeyError, TypeError, OverflowError) as exc:
        print("REJECTED: " + str(exc), file=sys.stderr)
        sys.exit(1)
