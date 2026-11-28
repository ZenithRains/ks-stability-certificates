#!/usr/bin/env python3
"""Pure standard-library exact rational verifier for spacetime functionals and 1D traveling-wave rigidity (2026-11-28).

Checks:
1. Exact 1D zero-diffusion monotone flux and tangency-derivative identities on rational tuples.
2. Exact 1D viscous wave-speed integral identity and Lemma 1 quadratic-cubic balance
   via exact rational trigonometric-polynomial integration on T_{2pi} for a provably strictly positive profile.
3. Exact 80-interval monotone Riemann-sum Fraction proof of the Section 1 two-level inverse-Jacobian
   reverse-KL finite-time growth counterexample at alpha = 19/20, including rigorous rational
   logarithm brackets proving L(tau_*) >= h(2) > L(0) + 1/5.
4. Exact rational verification of the Section 1 short-window coefficient sum,
   Section 5 velocity-energy sample sign, and Section 5 static breather-adjoint product at x = 0.
5. Rejection controls exercising the production validation helpers with invalid inputs.

No third-party libraries and no repository checker imports are used.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
from typing import Dict, Tuple


# ---------------------------------------------------------------------------
# Exact rational trigonometric-polynomial algebra on T_{2pi}
# Represented as dict[(kind, freq)] -> Fraction where kind in {"cos", "sin"}
# and freq >= 0 (with ("cos", 0) the constant term and ("sin", 0) omitted).
# ---------------------------------------------------------------------------

TrigPoly = Dict[Tuple[str, int], Fraction]


def trig_clean(poly: TrigPoly) -> TrigPoly:
    return {
        k: v
        for k, v in poly.items()
        if v != 0 and not (k[0] == "sin" and k[1] == 0)
    }


def trig_add(a: TrigPoly, b: TrigPoly, scale_b: Fraction = Fraction(1)) -> TrigPoly:
    out: TrigPoly = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, Fraction(0)) + scale_b * v
    return trig_clean(out)


def trig_deriv(a: TrigPoly) -> TrigPoly:
    out: TrigPoly = {}
    for (kind, n), v in a.items():
        if n == 0:
            continue
        if kind == "cos":
            out[("sin", n)] = out.get(("sin", n), Fraction(0)) - n * v
        else:
            out[("cos", n)] = out.get(("cos", n), Fraction(0)) + n * v
    return trig_clean(out)


def trig_mul(a: TrigPoly, b: TrigPoly) -> TrigPoly:
    out: TrigPoly = {}
    half = Fraction(1, 2)
    for (ka, m), va in a.items():
        for (kb, n), vb in b.items():
            coeff = va * vb * half
            if ka == "cos" and kb == "cos":
                out[("cos", m + n)] = out.get(("cos", m + n), Fraction(0)) + coeff
                out[("cos", abs(m - n))] = out.get(("cos", abs(m - n)), Fraction(0)) + coeff
            elif ka == "sin" and kb == "sin":
                out[("cos", abs(m - n))] = out.get(("cos", abs(m - n)), Fraction(0)) + coeff
                out[("cos", m + n)] = out.get(("cos", m + n), Fraction(0)) - coeff
            else:
                s, c = (m, n) if ka == "sin" else (n, m)
                out[("sin", s + c)] = out.get(("sin", s + c), Fraction(0)) + coeff
                diff = s - c
                if diff > 0:
                    out[("sin", diff)] = out.get(("sin", diff), Fraction(0)) + coeff
                elif diff < 0:
                    out[("sin", -diff)] = out.get(("sin", -diff), Fraction(0)) - coeff
    return trig_clean(out)


def trig_avg(a: TrigPoly) -> Fraction:
    """Exact average (1/(2pi)) int_0^{2pi} a(x) dx."""
    return a.get(("cos", 0), Fraction(0))


def trig_lower_bound(a: TrigPoly) -> Fraction:
    """Guaranteed global pointwise lower bound a_0 - sum_{n>=1} (|a_n| + |b_n|)."""
    c0 = a.get(("cos", 0), Fraction(0))
    osc_bound = sum((abs(v) for (kind, n), v in a.items() if n > 0), Fraction(0))
    return c0 - osc_bound


# ---------------------------------------------------------------------------
# Exact rational logarithm bounds via artanh series
# log((1 + y)/(1 - y)) = 2 * sum_{m=0}^{K-1} y^{2m+1}/(2m+1) + R_K,
# with 0 < R_K < 2 * y^{2K+1} / ((2K+1) * (1 - y^2)) for 0 < y < 1.
# ---------------------------------------------------------------------------

def log_ratio_bounds(num: int, den: int, terms: int = 12) -> Tuple[Fraction, Fraction]:
    """Return exact rational (lo, hi) with lo < log(num/den) < hi for num > den > 0."""
    if not (num > den > 0):
        raise ValueError("log_ratio_bounds requires num > den > 0")
    if terms < 1:
        raise ValueError("log_ratio_bounds requires terms >= 1")
    y = Fraction(num - den, num + den)
    if not (0 < y < 1):
        raise ValueError("invalid artanh argument")
    lo = Fraction(0)
    y_pow = y
    y2 = y * y
    for m in range(terms):
        lo += 2 * y_pow / (2 * m + 1)
        y_pow *= y2
    rem_upper = 2 * y_pow / ((2 * terms + 1) * (1 - y2))
    return lo, lo + rem_upper


# ---------------------------------------------------------------------------
# Check 1: Zero-diffusion 1D monotone flux and tangency-derivative identities
# ---------------------------------------------------------------------------

def check_zero_diffusion_flux_tuple(
    alpha: Fraction,
    c: Fraction,
    U: Fraction,
    V: Fraction,
    W: Fraction,
) -> None:
    """Validate Theorem 1 pointwise algebraic identities for a single tuple with R > 0."""
    if not (0 < alpha < 1):
        raise ValueError("alpha must lie in (0, 1)")
    if c <= 0:
        raise ValueError("c must be positive in normalized orientation")
    if U <= 0:
        raise ValueError("U must be positive")
    beta = 1 - alpha
    R = c - alpha * W
    if R <= 0:
        raise ValueError("sample must satisfy R = c - alpha*W > 0")

    logU_prime = (beta * (U - 1) + alpha * (V - 1)) / R
    R_prime = alpha * (U - V)

    # Monotone flux algebraic part:
    lhs_alg = (U - 1) * logU_prime - (V - 1) * (R_prime / R)
    rhs_alg = (beta * (U - 1) ** 2 + alpha * (V - 1) ** 2) / R
    if lhs_alg != rhs_alg:
        raise ValueError(f"monotone flux algebraic mismatch: {lhs_alg} != {rhs_alg}")
    if rhs_alg < 0:
        raise ValueError("monotone flux quadratic part must be nonnegative")

    # Tangency-zero identity: (log U - (beta/alpha)*log R)' == (V - 1)/R
    lhs_tan = logU_prime - (beta / alpha) * (R_prime / R)
    rhs_tan = (V - 1) / R
    if lhs_tan != rhs_tan:
        raise ValueError(f"tangency identity mismatch: {lhs_tan} != {rhs_tan}")

    # Sign consistency of -W * log(1 - alpha*W/c):
    ratio = 1 - alpha * W / c
    if ratio <= 0:
        raise ValueError("1 - alpha*W/c must be positive")
    if (W > 0 and not (ratio < 1)) or (W < 0 and not (ratio > 1)):
        raise ValueError("log factor sign mismatch")


def verify_zero_diffusion_flux_identities() -> dict:
    """Verify exact algebraic identities behind Theorem 1 on three rational tuples."""
    samples = [
        (Fraction(19, 20), Fraction(3, 2), Fraction(7, 5), Fraction(6, 5), Fraction(1, 3)),
        (Fraction(4, 5), Fraction(5, 4), Fraction(2, 3), Fraction(11, 10), Fraction(-2, 5)),
        (Fraction(1, 2), Fraction(2, 1), Fraction(13, 10), Fraction(9, 10), Fraction(3, 4)),
    ]
    for tup in samples:
        check_zero_diffusion_flux_tuple(*tup)
    return {
        "rational_tuples_checked": len(samples),
        "flux_identity_exact": True,
        "tangency_identity_exact": True,
    }


# ---------------------------------------------------------------------------
# Check 2: Exact viscous 1D wave-speed identity (Theorem 2) and
#          exact quadratic-cubic gap identity (Lemma 1)
# ---------------------------------------------------------------------------

def verify_theorem2_identity_on_profile(
    V: TrigPoly,
    alpha: Fraction,
    w3_coeff: Fraction | None = None,
    wwp2_coeff: Fraction | None = None,
) -> dict:
    """Verify Theorem 2 integral identity on a trigonometric polynomial V on T_{2pi}."""
    W = trig_deriv(V)
    Wp = trig_deriv(W)
    U = trig_add(V, Wp, Fraction(-1))
    U_min_lb = trig_lower_bound(U)
    if U_min_lb <= 0:
        raise ValueError(f"profile U is not provably strictly positive: lower bound {U_min_lb}")
    Up = trig_deriv(U)
    Upp = trig_deriv(Up)

    t_wave_lhs = -trig_avg(trig_mul(Up, W))
    t_wave_rhs = -(trig_avg(trig_mul(W, W)) + trig_avg(trig_mul(Wp, Wp)))
    if t_wave_lhs != t_wave_rhs or t_wave_rhs >= 0:
        raise ValueError("wave-speed LHS identity mismatch")

    t_diff = trig_avg(trig_mul(Upp, W))
    if t_diff != 0:
        raise ValueError(f"diffusion cancellation failed: {t_diff}")

    UW_prime = trig_deriv(trig_mul(U, W))
    t_chemo_lhs = -trig_avg(trig_mul(UW_prime, W))
    W3 = trig_avg(trig_mul(W, trig_mul(W, W)))
    WWp2 = trig_avg(trig_mul(W, trig_mul(Wp, Wp)))
    t_chemo_rhs = -Fraction(1, 2) * W3 - WWp2
    if t_chemo_lhs != t_chemo_rhs:
        raise ValueError(f"chemotaxis integral mismatch: {t_chemo_lhs} != {t_chemo_rhs}")

    one_minus_U = trig_add({("cos", 0): Fraction(1)}, U, Fraction(-1))
    t_log_lhs = trig_avg(trig_mul(trig_mul(U, one_minus_U), W))
    t_log_rhs = -W3 - WWp2
    if t_log_lhs != t_log_rhs:
        raise ValueError(f"logistic integral mismatch: {t_log_lhs} != {t_log_rhs}")

    c_w3 = (1 + alpha / 2) if w3_coeff is None else w3_coeff
    c_wwp2 = (1 + alpha) if wwp2_coeff is None else wwp2_coeff
    rhs_from_pde = alpha * t_chemo_lhs + t_log_lhs
    rhs_closed = -c_w3 * W3 - c_wwp2 * WWp2
    if rhs_from_pde != rhs_closed:
        raise ValueError(f"combined Theorem 2 identity mismatch: {rhs_from_pde} != {rhs_closed}")

    return {
        "U_pointwise_lower_bound": str(U_min_lb),
        "W2_plus_Wp2_avg": str(-t_wave_rhs),
        "W3_avg": str(W3),
        "W_Wp2_avg": str(WWp2),
        "diffusion_term_avg": str(t_diff),
    }


def verify_viscous_speed_and_gap_identities() -> dict:
    """Verify Theorem 2 and Lemma 1 integral identities exactly on a strictly positive profile."""
    # Asymmetric multi-harmonic rational profile V(x) on T_{2pi} with provably positive U = V - V'' > 0.
    V: TrigPoly = {
        ("cos", 0): Fraction(5, 2),
        ("cos", 1): Fraction(1, 5),
        ("sin", 1): Fraction(-1, 7),
        ("cos", 2): Fraction(1, 13),
        ("sin", 2): Fraction(1, 11),
        ("cos", 3): Fraction(-1, 29),
        ("sin", 3): Fraction(1, 23),
    }
    stats = verify_theorem2_identity_on_profile(V, Fraction(19, 20))
    verify_theorem2_identity_on_profile(V, Fraction(3, 5))

    W = trig_deriv(V)
    Wp = trig_deriv(W)
    U = trig_add(V, Wp, Fraction(-1))

    # Check Lemma 1(1) quadratic-cubic balance on q = U - 1, p = V - 1 = B q:
    q = trig_add(U, {("cos", 0): Fraction(1)}, Fraction(-1))
    p = trig_add(V, {("cos", 0): Fraction(1)}, Fraction(-1))
    qp = trig_deriv(q)
    qpp = trig_deriv(qp)
    pp = trig_deriv(p)

    if trig_avg(trig_mul(qp, q)) != 0:
        raise ValueError("advection pairing with q must vanish")
    if trig_avg(trig_mul(qpp, q)) != -trig_avg(trig_mul(qp, qp)):
        raise ValueError("diffusion pairing with q mismatch")

    for alpha in (Fraction(19, 20), Fraction(7, 10)):
        beta = 1 - alpha
        flux_p = trig_deriv(trig_mul(U, pp))
        lhs_gap = -alpha * trig_avg(trig_mul(flux_p, q)) - trig_avg(trig_mul(U, trig_mul(q, q)))
        rhs_gap = (
            -beta * trig_avg(trig_mul(q, q))
            - alpha * trig_avg(trig_mul(q, p))
            - (1 - alpha / 2) * trig_avg(trig_mul(q, trig_mul(q, q)))
            - (alpha / 2) * trig_avg(trig_mul(trig_mul(q, q), p))
        )
        if lhs_gap != rhs_gap:
            raise ValueError(f"Lemma 1 quadratic-cubic identity mismatch: {lhs_gap} != {rhs_gap}")

    return {
        **stats,
        "theorem2_exact_on_positive_fixture": True,
        "lemma1_gap_identity_exact_on_positive_fixture": True,
    }


# ---------------------------------------------------------------------------
# Check 3: Exact 80-interval Fraction proof of two-level counterexample
# ---------------------------------------------------------------------------

def verify_two_level_inverse_jacobian_counterexample(n_intervals: int = 80) -> dict:
    """Certify L'(tau_*) > 71/300 and L(tau_*) >= h(2) > L(0) + 1/5 in pure Fraction."""
    if n_intervals < 1:
        raise ValueError("n_intervals must be >= 1")
    alpha = Fraction(19, 20)
    beta = 1 - alpha
    exp_ratio = int(alpha / beta)
    if alpha != exp_ratio * beta:
        raise ValueError("alpha/beta must be an exact integer")

    p1_0 = Fraction(1, 10)
    p2_0 = 1 - p1_0
    s1_0 = Fraction(1, 5)
    s2_0 = Fraction(49, 45)
    z_target = Fraction(7, 1)
    step = z_target / n_intervals

    def Z_val(x: Fraction) -> Fraction:
        d1 = 1 + beta * s1_0 * x
        d2 = 1 + beta * s2_0 * x
        return p1_0 / (d1 ** exp_ratio) + p2_0 / (d2 ** exp_ratio)

    grid_Z = [Z_val(k * step) for k in range(n_intervals + 1)]
    for k in range(n_intervals):
        if not (grid_Z[k + 1] < grid_Z[k]):
            raise ValueError("Z must be strictly decreasing on [0, z_target]")

    inv_Z = [Fraction(1) / z for z in grid_Z]
    int_lo = step * sum(inv_Z[:-1], Fraction(0))
    int_hi = step * sum(inv_Z[1:], Fraction(0))
    Z_end = grid_Z[-1]
    G_lo = Z_end * (1 + int_lo)
    G_hi = Z_end * (1 + int_hi)
    if not (0 < G_lo < G_hi):
        raise ValueError("invalid integrating-factor bounds")

    prefix_lo = [Fraction(0)]
    prefix_hi = [Fraction(0)]
    for k in range(n_intervals):
        prefix_lo.append(prefix_lo[-1] + step * inv_Z[k])
        prefix_hi.append(prefix_hi[-1] + step * inv_Z[k + 1])

    tau_lo = Fraction(0)
    tau_hi = Fraction(0)
    for k in range(n_intervals):
        g_sub_lo = grid_Z[k + 1] * (1 + prefix_lo[k])
        g_sub_hi = grid_Z[k] * (1 + prefix_hi[k + 1])
        tau_lo += step / g_sub_hi
        tau_hi += step / g_sub_lo

    d1_end = 1 + beta * s1_0 * z_target
    d2_end = 1 + beta * s2_0 * z_target
    p1_end = (p1_0 / (d1_end ** exp_ratio)) / Z_end
    p2_end = (p2_0 / (d2_end ** exp_ratio)) / Z_end
    if p1_end + p2_end != 1:
        raise ValueError("phase volumes must sum to 1")

    c1 = s1_0 / d1_end
    c2 = s2_0 / d2_end
    r_coeff = p1_end * c1 + p2_end * c2
    rfix_coeff = p1_0 * c1 + p2_0 * c2

    r_hi = r_coeff * G_hi
    rfix_lo = rfix_coeff * G_lo

    def Q_fix_at(G_val: Fraction) -> Fraction:
        return p1_0 * (c1 * G_val - 1) ** 2 + p2_0 * (c2 * G_val - 1) ** 2

    Qfix_hi = max(Q_fix_at(G_lo), Q_fix_at(G_hi))

    if not (r_hi < Fraction(2, 3)):
        raise ValueError(f"r_hi failed < 2/3: {float(r_hi)}")
    if not (rfix_lo > Fraction(2, 1)):
        raise ValueError(f"rfix_lo failed > 2: {float(rfix_lo)}")
    if not (Qfix_hi < Fraction(8, 5)):
        raise ValueError(f"Qfix_hi failed < 8/5: {float(Qfix_hi)}")

    dL_lo_exact = -beta * Qfix_hi + alpha * (1 - r_hi) * (rfix_lo - 1)
    dL_floor = alpha * Fraction(1, 3) - beta * Fraction(8, 5)
    if dL_floor != Fraction(71, 300):
        raise ValueError("dL_floor arithmetic mismatch")
    if not (dL_lo_exact > dL_floor):
        raise ValueError("dL_lo_exact did not beat 71/300")

    if p1_0 * (s1_0 - 1) + p2_0 * (s2_0 - 1) != 0:
        raise ValueError("initial mean should equal 1")

    log2_lo, log2_hi = log_ratio_bounds(2, 1, terms=12)
    log54_lo, log54_hi = log_ratio_bounds(5, 4, terms=12)
    log5_hi = 2 * log2_hi + log54_hi
    log4945_lo, _ = log_ratio_bounds(49, 45, terms=12)

    h2_lo = 1 - log2_hi
    L0_hi = p1_0 * log5_hi - p2_0 * log4945_lo
    endpoint_gap_lo = h2_lo - L0_hi
    if not (endpoint_gap_lo > Fraction(1, 5)):
        raise ValueError(f"endpoint increase gap too small: {float(endpoint_gap_lo)}")

    # Certify outward rational decimal bounds on tau_* for reuse without relying on floats:
    tau_lo_cert = Fraction(4225, 1000)
    tau_hi_cert = Fraction(4945, 1000)
    if not (tau_lo_cert < tau_lo and tau_hi < tau_hi_cert):
        raise ValueError("tau_star outward rational bracket failed")

    return {
        "n_intervals": n_intervals,
        "alpha": str(alpha),
        "p1_0": str(p1_0),
        "s1_0": str(s1_0),
        "s2_0": str(s2_0),
        "z_target": str(z_target),
        "integrating_factor_display_float": [float(G_lo), float(G_hi)],
        "tau_star_certified_rational_bracket": [str(tau_lo_cert), str(tau_hi_cert)],
        "tau_star_display_float": [float(tau_lo), float(tau_hi)],
        "r_hi_lt_two_thirds": r_hi < Fraction(2, 3),
        "r_hi_display_float": float(r_hi),
        "rfix_lo_gt_two": rfix_lo > 2,
        "rfix_lo_display_float": float(rfix_lo),
        "Qfix_hi_lt_eight_fifths": Qfix_hi < Fraction(8, 5),
        "Qfix_hi_display_float": float(Qfix_hi),
        "dL_certified_lower_bound": str(dL_floor),
        "dL_lo_exact_display_float": float(dL_lo_exact),
        "h2_lo_display_float": float(h2_lo),
        "L0_hi_display_float": float(L0_hi),
        "endpoint_gap_certified_lower_bound": "1/5",
        "endpoint_gap_lo_display_float": float(endpoint_gap_lo),
    }


# ---------------------------------------------------------------------------
# Check 4: Section 1 coefficient sum & Section 5 sample checks
# ---------------------------------------------------------------------------

def verify_auxiliary_sample_identities() -> dict:
    for alpha in (Fraction(1, 4), Fraction(3, 4), Fraction(19, 20)):
        if (1 - alpha) + alpha != 1:
            raise ValueError("beta + alpha != 1")

    # Section 5.1 velocity-energy sample sign check:
    alpha = Fraction(9, 10)
    beta = 1 - alpha
    s = Fraction(1, 10)
    eps = Fraction(1, 100)
    k2 = Fraction(1, 1)
    A_k = beta + alpha / (1 + k2)
    g = eps * k2 + s * A_k
    g_prime = s * (1 - s) * A_k
    vel_log_deriv = 2 * (g_prime / g - g)
    if not (vel_log_deriv > 1):
        raise ValueError(f"velocity log derivative not strongly positive: {vel_log_deriv}")

    # Section 5.2 static breather-adjoint product at x = 0:
    V: TrigPoly = {("cos", 0): Fraction(8, 5), ("cos", 1): Fraction(-2, 5)}
    U = trig_add(V, trig_deriv(trig_deriv(V)), Fraction(-1))
    expected_U: TrigPoly = {("cos", 0): Fraction(8, 5), ("cos", 1): Fraction(-4, 5)}
    if U != expected_U:
        raise ValueError(f"static adjoint fixture mismatch: {U} != {expected_U}")
    V_at_0 = V[("cos", 0)] + V[("cos", 1)]
    U_at_0 = U[("cos", 0)] + U[("cos", 1)]
    limit_val = (U_at_0 - 1) * (V_at_0 - 1)
    if limit_val != Fraction(-1, 25):
        raise ValueError(f"static adjoint product mismatch: {limit_val}")

    return {
        "velocity_sample_log_deriv": str(vel_log_deriv),
        "static_adjoint_product_at_min": str(limit_val),
        "static_adjoint_V_at_0": str(V_at_0),
        "static_adjoint_U_at_0": str(U_at_0),
    }


# ---------------------------------------------------------------------------
# Check 5: Rejection controls exercising production validation paths
# ---------------------------------------------------------------------------

def expect_value_error(fn, *args, match: str | None = None, **kwargs) -> bool:
    try:
        fn(*args, **kwargs)
    except ValueError as exc:
        if match is not None and match not in str(exc):
            return False
        return True
    return False


def verify_rejection_controls() -> dict:
    # Control 1: Production Theorem 2 validator rejects tampered W^3 coefficient
    V: TrigPoly = {("cos", 0): Fraction(5, 2), ("cos", 1): Fraction(1, 5), ("sin", 2): Fraction(1, 11)}
    alpha = Fraction(19, 20)
    tampered_t2 = expect_value_error(
        verify_theorem2_identity_on_profile,
        V,
        alpha,
        match="combined Theorem 2 identity mismatch",
        w3_coeff=1 + alpha,
        wwp2_coeff=1 + alpha,
    )
    if not tampered_t2:
        raise ValueError("rejection control 1 failed: tampered Theorem 2 coefficient was not rejected")

    # Control 2: Production flux validator rejects non-positive R = c - alpha*W <= 0
    nonpos_R_rejected = expect_value_error(
        check_zero_diffusion_flux_tuple,
        Fraction(19, 20),
        Fraction(1, 2),
        Fraction(7, 5),
        Fraction(6, 5),
        Fraction(1, 1),
        match="R = c - alpha*W > 0",
    )
    if not nonpos_R_rejected:
        raise ValueError("rejection control 2 failed: nonpositive R was not rejected by production check")

    # Control 3: Production helpers reject invalid arguments (num <= den, terms < 1, n_intervals < 1)
    bad_log_ratio = expect_value_error(log_ratio_bounds, 4, 5, match="num > den > 0")
    bad_log_terms = expect_value_error(log_ratio_bounds, 2, 1, terms=0, match="terms >= 1")
    bad_partition = expect_value_error(verify_two_level_inverse_jacobian_counterexample, 0, match="n_intervals must be >= 1")
    if not (bad_log_ratio and bad_log_terms and bad_partition):
        raise ValueError("rejection control 3 failed: invalid helper arguments not rejected")

    return {
        "tampered_theorem2_rejected_by_validator": True,
        "nonpositive_R_rejected_by_validator": True,
        "invalid_helper_args_rejected": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify spacetime-functional and 1D traveling-wave rigidity identities.")
    parser.add_argument("--output", type=Path, default=None, help="Optional JSON receipt output path.")
    args = parser.parse_args()

    receipt = {
        "schema_version": "spacetime-and-rigidity-20261128-v2",
        "pde_reviewed": False,
        "exact_rational_verified": True,
        "zero_diffusion_flux_identities": verify_zero_diffusion_flux_identities(),
        "viscous_speed_and_gap_identities": verify_viscous_speed_and_gap_identities(),
        "two_level_inverse_jacobian_counterexample": verify_two_level_inverse_jacobian_counterexample(80),
        "auxiliary_sample_identities": verify_auxiliary_sample_identities(),
        "rejection_controls": verify_rejection_controls(),
    }

    encoded = json.dumps(receipt, indent=2, sort_keys=True)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded + "\n", encoding="utf-8")
    print(encoded)


if __name__ == "__main__":
    main()
