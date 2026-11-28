#!/usr/bin/env python3
"""Pure standard-library Fraction fixed-input algebraic smoke checks for the Track A1/A2/C notes.

Imports ONLY Python standard library modules (no sympy, numpy, scipy, or project checkers).
Checks fixed-input exact rational identities for:
  1. Traveling-wave log-density transformation, cubic coefficient partition, sample 1D Holder
     constants, barrier budget sum, and formal log-modulus cancellation formula.
  2. Moving-volume 2-level ODE conservation, PR #74 mean balance, log-ratio contraction,
     r=1 rare-trough invariant, quadratic peak formula, and reverse-KL comparison derivative.
  3. Exact single-mode rational veto coefficients for one-sided signal cones and unbalanced
     Wasserstein free energy with arbitrary mass repair, plus 2 parameter rejection controls.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import json
from pathlib import Path


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def verify_a1_identities() -> dict:
    """Fixed-input exact rational smoke checks for Lemma 1 and Theorems 1-3."""
    for alpha, eps, c, u, v, hp, hpp, vp in (
        (F(19, 20), F(1, 1000), F(1, 5), F(7, 5), F(11, 10), F(-3, 7), F(2, 9), F(1, 4)),
        (F(99, 100), F(1, 50000), F(-2, 3), F(1, 4), F(13, 10), F(5, 11), F(-4, 5), F(-3, 8)),
    ):
        up = u * hp
        upp = u * (hpp + hp * hp)
        vpp = v - u
        pde_over_u = (eps * upp - alpha * (up * vp + u * vpp) + u * (1 - u) + c * up) / u
        log_form = eps * (hpp + hp * hp) + (c - alpha * vp) * hp - ((1 - alpha) * u + alpha * v - 1)
        require(pde_over_u == log_form, "traveling-wave log-density transformation failed")

    for alpha in (F(1, 2), F(925, 1000), F(19, 20), F(99, 100)):
        c1, c2 = 1 - alpha / 2, alpha / 2
        require(c1 > 0 and c2 > 0 and c1 + c2 == 1, "cubic coefficient partition failed")
        delta = (1 - alpha) ** 2 / alpha
        require(delta > 0, "signal gap nonpositive")

    for alpha, a in ((F(925, 1000), F(1, 5)), (F(19, 20), F(1, 10)), (F(99, 100), F(1, 4))):
        beta = 1 - alpha
        M = F(1) / beta
        gamma = min(F(1, 2), beta * a / (2 * alpha * (M - a)))
        A0 = 2 * alpha * (M - a) / (beta * a)
        require(alpha * (M - a) <= F(1, 2) * beta * a * A0, "1D Holder term 1 failed")
        require(alpha * (M - a) * gamma * A0 <= F(1, 2) * beta * a * A0, "1D Holder term 2 failed")

    require(F(1, 8) + F(1, 8) + F(1, 4) == F(1, 2), "barrier budget sum failed")

    for r, e_approx, L, theta, A in (
        (F(1, 10), F(2718, 1000), F(5, 2), F(1, 10), F(7)),
        (F(3, 2), F(2718, 1000), F(6, 5), F(1, 4), F(12)),
    ):
        w = A
        dw_dr = theta * w / (r * (1 + e_approx * r) * L)
        lhs = r * L * dw_dr
        rhs = theta * w / (1 + e_approx * r)
        require(lhs == rhs and rhs < theta * w, "log-modulus cancellation identity failed")

    return {
        "traveling_wave_log_density_smoke_test": "passed",
        "periodic_signal_gap_partition_smoke_test": "passed",
        "holder_1d_sample_algebra": "passed",
        "explicit_barrier_budget_sum": "passed",
        "formal_log_modulus_cancellation": "passed",
    }


def verify_a2_rare_trough_identities() -> dict:
    """Fixed-input exact rational smoke checks for the moving-volume 2-level ODE."""
    for alpha, s1, s2, p in (
        (F(925, 1000), F(1, 5), F(1), F(1, 100)),
        (F(19, 20), F(3, 10), F(6, 5), F(2, 5)),
        (F(99, 100), F(1, 2), F(3, 2), F(3, 4)),
    ):
        beta = 1 - alpha
        r = p * s1 + (1 - p) * s2
        ds1 = s1 * (1 - beta * s1 - alpha * r)
        ds2 = s2 * (1 - beta * s2 - alpha * r)
        dp = alpha * (r - s1) * p
        dq = alpha * (r - s2) * (1 - p)

        require(dp + dq == 0, "phase volume conservation failed")
        dr = p * ds1 + (1 - p) * ds2 + dp * (s1 - s2)
        var_p = p * (1 - p) * (s2 - s1) ** 2
        require(dr == r * (1 - r) - var_p, "exact PR #74 mean balance failed")
        require(ds2 / s2 - ds1 / s1 == -beta * (s2 - s1), "log-ratio contraction failed")

        ds1_r1 = s1 * (1 - beta * s1 - alpha)
        dp_r1 = alpha * (1 - s1) * p
        require(dp_r1 / p - (alpha / beta) * (ds1_r1 / s1) == 0, "rare-trough r=1 invariant failed")

        gamma = alpha / beta
        s_star = alpha / (2 - alpha)
        require(gamma * (1 - s_star) - 2 * s_star == 0, "quadratic peak s_* identity failed")

        for s_test in (F(1, 5), F(1, 2), F(9, 10)):
            deriv = (1 - F(1) / s_test) - (s_test - 1)
            require(deriv == -((1 - s_test) ** 2) / s_test and deriv < 0,
                    "reverse-KL vs quadratic dominance derivative failed")

    return {
        "phase_volume_conservation": "passed",
        "exact_pr74_mean_balance": "passed",
        "moving_volume_log_ratio_contraction": "passed",
        "rare_trough_r1_invariant": "passed",
        "quadratic_peak_formula": "passed",
        "reverse_kl_quad_dominance": "passed",
    }


def verify_track_c_vetoes(alpha: F, lam: F) -> dict:
    """Exact single-mode rational veto coefficients for Track C Propositions 2 and 3."""
    require(0 < alpha < 1 and lam > 0, "invalid parameters")
    eps = F(1) / lam
    g1 = eps + (1 - alpha) + alpha / 2
    require(g1 == eps + 1 - alpha / 2, "g_1 identity failed")

    cone_velocity_coeff = F(1, 2) * (1 - g1)
    require(cone_velocity_coeff == (alpha / 2 - eps) / 2, "cone velocity algebra failed")
    require(cone_velocity_coeff > 0, f"cone veto requires alpha*lam > 2, got coeff={cone_velocity_coeff}")

    second_var_coeff = F(1, 4) * (eps - alpha / 2)
    initial_df_coeff = F(1, 2) * g1 * (alpha / 2 - eps)
    require(second_var_coeff < 0 and initial_df_coeff > 0, "Wasserstein free-energy veto failed")
    require(initial_df_coeff == -2 * g1 * second_var_coeff, "Wasserstein derivative relation failed")

    return {
        "alpha": str(alpha),
        "lambda": str(lam),
        "g_1": str(g1),
        "cone_outward_velocity_coeff": str(cone_velocity_coeff),
        "wasserstein_second_var_coeff": str(second_var_coeff),
        "wasserstein_initial_growth_coeff": str(initial_df_coeff),
    }


def run_rejection_controls() -> dict:
    """Confirm out-of-range parameters are rejected by Track C veto checks."""
    passed = 0
    try:
        verify_track_c_vetoes(F(19, 20), F(2))
        raise AssertionError("alpha*lam <= 2 not rejected by Track C veto")
    except ValueError as exc:
        require("alpha*lam > 2" in str(exc), f"unexpected error: {exc}")
        passed += 1

    try:
        verify_track_c_vetoes(F(1), F(100))
        raise AssertionError("alpha=1 not rejected")
    except ValueError as exc:
        require("invalid parameters" in str(exc), f"unexpected error: {exc}")
        passed += 1

    return {"rejection_controls_passed": passed, "total_controls": 2}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    controls = run_rejection_controls()
    receipt = {
        "status": "exact-algebraic-smoke-checks",
        "pde_reviewed": False,
        "a1_rigidity_smoke_checks": verify_a1_identities(),
        "a2_rare_trough_smoke_checks": verify_a2_rare_trough_identities(),
        "track_c_vetoes": {
            "alpha_0925_lam_100": verify_track_c_vetoes(F(37, 40), F(100)),
            "alpha_095_lam_100": verify_track_c_vetoes(F(19, 20), F(100)),
        },
        "controls": controls,
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(
        f"PASS dynamics-beyond-static exact algebraic smoke checks "
        f"(A1, A2, Track C vetoes, {controls['rejection_controls_passed']}/{controls['total_controls']} controls)."
    )


if __name__ == "__main__":
    main()
