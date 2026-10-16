#!/usr/bin/env python3
"""Exact polynomial checks for the three-level generator construction.

Only the finite algebra is checked here. Smooth approximation, the elliptic
high-frequency limit, and the PDE identities are analytic arguments in the note.
The implementation uses Python standard-library rational arithmetic.
"""

from fractions import Fraction
import hashlib
import json
from pathlib import Path


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return tuple(p)


def add(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0)
                 + (q[i] if i < len(q) else 0) for i in range(n)])


def mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return trim(out)


class RationalFunction:
    def __init__(self, numerator, denominator=(1,)):
        if not isinstance(numerator, (list, tuple)):
            numerator = (numerator,)
        self.n = trim(map(Fraction, numerator))
        self.d = trim(map(Fraction, denominator))
        assert self.d != (0,)

    @staticmethod
    def convert(other):
        return other if isinstance(other, RationalFunction) else RationalFunction(other)

    def __add__(self, other):
        other = self.convert(other)
        return RationalFunction(add(mul(self.n, other.d), mul(other.n, self.d)),
                                mul(self.d, other.d))

    __radd__ = __add__

    def __neg__(self):
        return RationalFunction(tuple(-x for x in self.n), self.d)

    def __sub__(self, other):
        return self + -self.convert(other)

    def __rsub__(self, other):
        return self.convert(other) + -self

    def __mul__(self, other):
        other = self.convert(other)
        return RationalFunction(mul(self.n, other.n), mul(self.d, other.d))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.convert(other)
        return RationalFunction(mul(self.n, other.d), mul(self.d, other.n))

    def __rtruediv__(self, other):
        return self.convert(other) / self

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        out = RationalFunction(1)
        for _ in range(exponent):
            out *= self
        return out

    def equals(self, other):
        return (self - other).n == (0,)


a = RationalFunction((0, 1))
b = 2 / (2 - a)
p0 = (2 - a) / 4
p1 = 2 * a / (2 + a)
p2 = (2 - a) ** 2 / (4 * (2 + a))
A = p1 / 2 + p2 * b
B = p1 / 4 + p2 * b ** 2
T = p1 / 8 + p2 * b ** 3
Ap, Bp, Tp = p2, 2 * p2 * b, 3 * p2 * b ** 2
s = A / B
m = A ** 2 / B
sp = (Ap * B - A * Bp) / B ** 2
mp = (2 * A * Ap * B - A ** 2 * Bp) / B ** 2
H = m - (1 - a / 2) * s ** 3 * T - a / 2 * m ** 2
Hp = mp - (1 - a / 2) * (3 * s ** 2 * sp * T + s ** 3 * Tp) - a * m * mp

checks = {
    "weights_sum_to_one": (p0 + p1 + p2).equals(1),
    "first_unscaled_moment": A.equals(Fraction(1, 2)),
    "second_unscaled_moment": B.equals(Fraction(1, 2)),
    "amplitude_scaling": s.equals(1),
    "mean_after_scaling": m.equals(Fraction(1, 2)),
    "third_unscaled_moment": T.equals((4 - a) / (4 * (2 - a))),
    "limiting_generator_zero": H.equals(0),
    "limiting_generator_transversality": Hp.equals(-a * (2 - a) ** 2 / (16 * (2 + a))),
}
assert all(checks.values()), checks

alpha = Fraction(457, 500)
mean = Fraction(19, 20)
levels = (Fraction(53, 100), Fraction(21, 20), Fraction(53, 50), Fraction(6))
weights = (Fraction(6436075, 31484226), Fraction(22501, 107514),
           Fraction(641075, 1093602), Fraction(98759, 1117393002))
AA = sum(w * x for w, x in zip(weights, levels))
BB = sum(w * x ** 2 for w, x in zip(weights, levels))
TT = sum(w * x ** 3 for w, x in zip(weights, levels))
AAp = weights[-1]
BBp = 2 * weights[-1] * levels[-1]
TTp = 3 * weights[-1] * levels[-1] ** 2
ssp = (AAp * BB - AA * BBp) / BB ** 2
mmp = (2 * AA * AAp * BB - AA ** 2 * BBp) / BB ** 2
HHp = mmp - (1 - alpha / 2) * (3 * ssp * TT + TTp) - alpha * mean * mmp


def log_bounds(x, count=32):
    z = (x - 1) / (x + 1)
    assert abs(z) < 1
    partial = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(count)),
                      Fraction(0))
    remainder = 2 * abs(z) ** (2 * count + 1) / ((2 * count + 1) * (1 - z ** 2))
    return partial - remainder, partial + remainder


C_lower = Fraction(0)
C_upper = Fraction(0)
for w, x in zip(weights, levels):
    coefficient = w * (x - mean)
    lo, hi = log_bounds(x)
    C_lower += coefficient * (lo if coefficient >= 0 else hi)
    C_upper += coefficient * (hi if coefficient >= 0 else lo)
R_lower = alpha * C_lower - (1 - mean)
R_upper = alpha * C_upper - (1 - mean)

checks.update({
    "bounded_floor_weights": all(w > 0 for w in weights) and sum(weights) == 1,
    "bounded_floor_first_second_moments": AA == BB == mean,
    "bounded_floor_third_moment": TT == mean * (1 - alpha * mean / 2) / (1 - alpha / 2),
    "bounded_floor_transversality": HHp == -Fraction(43355201, 11880840000),
    "bounded_floor_reaction_gap": R_lower > Fraction(49, 10000),
})
assert all(checks.values()), checks

root = Path(__file__).resolve().parent
receipt = {
    "status": "all exact rational-function identities passed",
    "checks": checks,
    "scope": "Finite algebra only; the analytic construction requires its written proof.",
    "bounded_floor_reaction_gap_bounds": {
        "lower": str(R_lower), "upper": str(R_upper),
        "certified_lower_bound": "49/10000",
    },
    "sha256": {
        name: hashlib.sha256((root / name).read_bytes()).hexdigest()
        for name in ("verify_generator_algebra.py", "mean-variance-generator-obstruction.md")
    },
}
(root / "generator-algebra-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
print(receipt["status"])
print(f"{len(checks)} rational-function and rational-logarithm checks; no floating-point arithmetic")
