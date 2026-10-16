#!/usr/bin/env python3
"""Independent exact polynomial audit of the rectangle transport expansion."""

from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
import json

NAMES = ("lambda", "gamma", "alpha", "q", "z", "p", "U", "T", "c")
ZERO = (0,) * len(NAMES)


class Polynomial:
    def __init__(self, value=0):
        if isinstance(value, Polynomial):
            self.terms = value.terms.copy()
        elif isinstance(value, dict):
            self.terms = {k: F(v) for k, v in value.items() if v}
        else:
            self.terms = {ZERO: F(value)} if value else {}

    def __add__(self, other):
        result = self.terms.copy()
        for monomial, coefficient in Polynomial(other).terms.items():
            result[monomial] = result.get(monomial, 0) + coefficient
        return Polynomial(result)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({k: -v for k, v in self.terms.items()})

    def __sub__(self, other):
        return self + -Polynomial(other)

    def __rsub__(self, other):
        return Polynomial(other) + -self

    def __mul__(self, other):
        result = {}
        for left, a in self.terms.items():
            for right, b in Polynomial(other).terms.items():
                exponent = tuple(x + y for x, y in zip(left, right))
                result[exponent] = result.get(exponent, 0) + a * b
        return Polynomial(result)

    __rmul__ = __mul__

    def derivative(self, variable):
        index = NAMES.index(variable)
        result = {}
        for monomial, coefficient in self.terms.items():
            power = monomial[index]
            if power:
                exponent = list(monomial)
                exponent[index] -= 1
                result[tuple(exponent)] = coefficient * power
        return Polynomial(result)


variables = []
for i in range(len(NAMES)):
    exponent = list(ZERO)
    exponent[i] = 1
    variables.append(Polynomial({tuple(exponent): 1}))
l, g, alpha, q, z, p, U, T, c = variables
h = q * p - U
new_s, new_r = 1 + l * q, 1 + g * z
new_h = l * h
new_G = T + F(1, 2) * c * alpha * (new_r * new_r - 1)
direct = (new_s * (new_s - 1) * p
          - (alpha * (new_s * p - new_h) + new_G) * (new_s - new_r)
          + c * new_s * (new_s - 1) * (new_r - 1))
B = alpha * p + alpha * l * U + T + c * alpha * g * z + F(1, 2) * c * alpha * g * g * z * z
expanded = (l * q * p + l * l * q * q * p - B * (l * q - g * z)
            + c * g * l * q * z + c * g * l * l * q * q * z)
assert not (direct - expanded).terms

derivatives = {
    "lambda": (q * p + 2 * l * q * q * p - alpha * U * (l * q - g * z)
               - B * q + c * g * q * z + 2 * c * g * l * q * q * z),
    "gamma": (-c * alpha * (z + g * z * z) * (l * q - g * z)
              + B * z + c * l * q * z + c * l * l * q * q * z),
    "alpha": -(p + l * U + c * g * z + F(1, 2) * c * g * g * z * z) * (l * q - g * z),
}
for name, formula in derivatives.items():
    assert not (expanded.derivative(name) - formula).terms
parser = argparse.ArgumentParser()
parser.add_argument('--output', type=Path,
                    default=Path(__file__).resolve().with_name('exact-stability-identities.json'))
args = parser.parse_args()
receipt = {"status": "PASS", "arithmetic": "Fraction polynomial coefficients",
           "transport_identity": True, "derivatives": list(derivatives),
           "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
args.output.write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt, indent=2))
