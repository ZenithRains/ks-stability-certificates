#!/usr/bin/env python3
"""Exact algebra and a rigorous L=2*pi resolvent norm bound.

This program checks finite identities and the infinite-series remainder.
The analytic PDE implication is proved in periodic-mass-window-entry.md.
"""

from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


def add(*polynomials):
    result = {}
    for poly in polynomials:
        for monomial, coefficient in poly.items():
            result[monomial] = result.get(monomial, F(0)) + coefficient
    return {key: value for key, value in result.items() if value}


def scale(c, poly):
    return {key: c * value for key, value in poly.items()}


def convolution(a, b, k):
    return sum((c * b.get(k-j, F(0)) for j, c in a.items()), F(0))


def full_pde_mode(u, k, alpha, epsilon):
    """Exact even real Fourier coefficients; v_j=u_j/(1+j*j)."""
    v = {j: c / (1+j*j) for j, c in u.items()}
    taxis = alpha*k*sum(
        (j*c*u.get(k-j, F(0)) for j, c in v.items()), F(0)
    )
    return (-epsilon*k*k*u.get(k, F(0)) + taxis
            + u.get(k, F(0)) - convolution(u, u, k))


def main():
    # Independent variables: mean m and second moment s2.
    one = {"1": F(1)}
    mean = {"m": F(1)}
    second = {"s2": F(1)}
    h = add(one, scale(-1, mean))
    h_prime = add(second, scale(-1, mean))
    squared_error = add(second, scale(-2, mean), one)
    assert not add(h_prime, h, scale(-1, squared_error))

    fixtures = [
        {0: F(3, 4), 1: F(1, 16), -1: F(1, 16)},
        {0: F(5, 4), 1: F(1, 16), -1: F(1, 16),
         2: F(-1, 32), -2: F(-1, 32)},
        {0: F(1), 3: F(1, 64), -3: F(1, 64),
         7: F(-1, 128), -7: F(-1, 128)},
    ]
    parameter_pairs = [(F(0), F(1)), (F(457, 500), F(1, 3000)),
                       (F(1), F(1, 100))]
    for u in fixtures:
        m = u[0]
        q = dict(u)
        q[0] = m-1
        Q = convolution(q, q, 0)
        assert m > sum((abs(c) for j, c in u.items() if j), F(0))
        for alpha, epsilon in parameter_pairs:
            assert full_pde_mode(u, 0, alpha, epsilon) == 1-m-Q

    # S = 1+2 sum_{k>=1}(1+k^2)^(-2).
    # The decreasing tail is at most 2 int_N^infty x^(-4) dx.
    N = 32
    lower = F(1) + 2*sum((F(1, (1+k*k)**2)
                         for k in range(1, N+1)), F(0))
    upper = lower + F(2, 3*N**3)
    assert F(8, 5) < lower < upper < F(13, 8)
    assert F(8, 13)*upper < 1

    root = Path(__file__).resolve().parent
    proof = root / "periodic-mass-window-entry.md"
    receipt = {
        "status": "passed",
        "scalar_polynomial_identity": "h_prime+h-Q=0",
        "exact_fourier_fixture_checks": len(fixtures)*len(parameter_pairs),
        "series_cutoff": N,
        "S_lower": str(lower),
        "S_upper": str(upper),
        "certified_simple_bounds": "8/5 < S < 13/8",
        "rational_mean_square_coefficient": "8/13",
        "proof_sha256": hashlib.sha256(proof.read_bytes()).hexdigest(),
        "scope": "Finite algebra and rational infinite-series bound; PDE proof separate.",
    }
    (root / "mass-window-receipt.json").write_text(
        json.dumps(receipt, indent=2)+"\n"
    )
    print(json.dumps({"status": receipt["status"],
                      "exact_fourier_fixture_checks": 9,
                      "certified_simple_bounds": receipt["certified_simple_bounds"]}))


if __name__ == "__main__":
    main()
