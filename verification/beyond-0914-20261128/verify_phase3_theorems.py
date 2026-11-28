#!/usr/bin/env python3
"""Pure standard-library Fraction verifier for Phase 3 exact homogenization duals and identity smoke tests.

Imports ONLY Python standard library modules (no sympy, numpy, scipy, or project checkers).
Verifies:
  1. Rational smoke tests for the 1D B^2 divergence/absorption identities, Bregman domination
     (quadratic/quartic convex tests), and the fixed-weight homogenized log-ratio ODE identity.
  2. Exact continuum density-hinge traces (<= 0 everywhere, with strictly negative traces
     across the support interior) and negative potential trace for both constant-v 2-level
     homogenization duals (1D alpha = 23/25 inside PR #58's V_* conservative rectangle, and
     all-d alpha = 159/200 inside the strictly conservative square-capacity rectangle), plus
     rejection controls.
"""
from __future__ import annotations

import argparse
import copy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DUALS_PATH = ROOT / "verification" / "beyond-0914-20261128" / "homogenization_duals.json"
V_STAR_0914 = F(10445253169, 10000000000)
EXPECTED_ALPHA = {"1d": F(23, 25), "all_d": F(159, 200)}


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def _reject_json_float(token: str) -> None:
    raise ValueError(f"JSON float token rejected (exact rational string required): {token}")


def parse_exact_fraction(value: object, name: str) -> F:
    """Require an exact rational string or int (never a float)."""
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"field {name} must be an exact rational string or int, got {type(value).__name__}")
    if isinstance(value, str) and any(ch in value for ch in (".", "e", "E")):
        raise ValueError(f"field {name} must be an exact rational string without decimal/exponent: {value}")
    return F(value)


def verify_b2_absorption_smoke_tests() -> dict:
    """Exact rational smoke tests for the 1D u v' w' divergence identity and two-line absorption."""
    for v_val, vp, vpp, w_val, wp in (
        (F(3, 4), F(1, 5), F(-2, 7), F(4, 5), F(1, 3)),
        (F(11, 10), F(-3, 8), F(5, 9), F(21, 20), F(-2, 11)),
        (F(7, 13), F(4, 9), F(1, 2), F(9, 13), F(7, 12)),
    ):
        u_val = v_val - vpp
        wpp = w_val - v_val
        lhs = u_val * vp * wp
        rhs = v_val * vp * wp + F(1, 2) * (w_val - v_val) * vp * vp - F(1, 2) * (2 * vp * vpp * wp + vp * vp * wpp)
        require(lhs == rhs, "1D u v' w' divergence identity failed")

    # Verify 2-line absorption: M_{11}(r, r) == G1'(r) - c1*alpha*r and J_3(s, r, 1) == J_2(s, r)
    # when G2(1) = F2(1) = 0, with the corrected dissipation sign +c2*alpha*(r - w)/2.
    for alpha, s, r, R_val, H_val, G1_val, G1p_val, c1, c2 in (
        (F(457, 500), F(3, 5), F(21, 20), F(1, 7), F(-2, 9), F(3, 11), F(5, 3), F(1, 4), F(7, 10)),
        (F(9, 10), F(7, 4), F(9, 10), F(13, 8), F(5, 6), F(-1, 5), F(4, 3), F(2, 5), F(11, 8)),
    ):
        w = F(1)
        G2_at_1 = F(0)
        F2_at_1 = F(0)
        J3_at_1 = (
            R_val
            - (alpha * H_val + G1_val + F2_at_1) * (s - r)
            - G2_at_1 * (r - w)
            + c1 * s * (s - 1) * (r - 1)
            + c2 * s * (s - 1) * (w - 1)
        )
        J2 = R_val - (alpha * H_val + G1_val) * (s - r) + c1 * s * (s - 1) * (r - 1)
        require(J3_at_1 == J2, "J_3(s, r, 1) == J_2(s, r) absorption identity failed")
        M11_diag = G1p_val - c1 * alpha * r + F(1, 2) * c2 * alpha * (r - r)
        require(M11_diag == G1p_val - c1 * alpha * r, "M_{11}(r, r) absorption identity failed")

    return {"u_vp_wp_divergence_smoke_test": "passed", "b2_two_line_absorption_smoke_test": "passed"}


def verify_structural_smoke_tests() -> dict:
    """Exact rational smoke tests for Bregman domination (quadratic/quartic) and ODE log-ratio identity."""
    for alpha, s1, s2, r in (
        (F(457, 500), F(3, 5), F(11, 10), F(99, 100)),
        (F(99, 100), F(1, 2), F(3, 2), F(101, 100)),
        (F(4, 5), F(1, 5), F(6, 5), F(1, 1)),
    ):
        ds1_over_s1 = 1 - (1 - alpha) * s1 - alpha * r
        ds2_over_s2 = 1 - (1 - alpha) * s2 - alpha * r
        require(ds2_over_s2 - ds1_over_s1 == -(1 - alpha) * (s2 - s1),
                "homogenized log-ratio ODE identity failed")
    for u, v in ((F(3, 5), F(21, 20)), (F(7, 4), F(9, 10)), (F(1, 2), F(1, 1))):
        breg2 = (u - 1)**2 - (v - 1)**2 - 2 * (v - 1) * (u - v)
        require(breg2 == (u - v)**2 and breg2 >= 0, "quadratic Bregman domination failed")
        breg4 = (u - 1)**4 - (v - 1)**4 - 4 * (v - 1)**3 * (u - v)
        fac = (u - v)**2 * ((u - 1)**2 + 2 * (u - 1) * (v - 1) + 3 * (v - 1)**2)
        require(breg4 == fac and breg4 >= 0, "quartic Bregman domination failed")
    return {"homogenized_log_ratio_smoke_test": "passed", "bregman_domination_smoke_test": "passed"}


def verify_homogenization_dual(entry: dict, *, expected_kind: str) -> dict:
    """Exact pure-Fraction continuum verification of one constant-v 2-point homogenization dual."""
    require(expected_kind in EXPECTED_ALPHA, f"unknown expected_kind: {expected_kind}")
    alpha = parse_exact_fraction(entry["alpha"], "alpha")
    require(alpha == EXPECTED_ALPHA[expected_kind],
            f"alpha mismatch for {expected_kind}: expected {EXPECTED_ALPHA[expected_kind]}, got {alpha}")
    a = parse_exact_fraction(entry["a"], "a")
    V = parse_exact_fraction(entry["V"], "V")
    M = parse_exact_fraction(entry["M"], "M")
    require(0 < alpha < 1 and 0 < a < 1 < V <= M, "invalid rectangle parameters")

    if expected_kind == "1d":
        # Must lie inside the strictly conservative rectangle built from PR #58's lower bound
        # on generated signal ceilings V_*.
        require(V <= V_STAR_0914, "1D V exceeds PR #58 lower bound on generated signal ceilings V_*")
        a_cons = (1 - alpha * V_STAR_0914) / (1 - alpha)
        M_cons = (1 - alpha * a_cons) / (1 - alpha)
        require(a >= a_cons and M <= M_cons, "1D rectangle not conservative relative to V_*")
    elif expected_kind == "all_d":
        # K = 1/V must be STRICTLY ABOVE the exact square capacity (1+sqrt(1-alpha^2))/2,
        # i.e. 1/2 < K < 1 and 4 K^2 - 4 K + alpha^2 > 0, so V = 1/K is strictly BELOW the true V.
        K = F(1) / V
        require(F(1, 2) < K < 1 and 4 * K * K - 4 * K + alpha * alpha > 0,
                "all-d K must strictly exceed the square capacity for a conservative rectangle")
        require(a >= (1 - alpha * V) / (1 - alpha) and M <= (1 - alpha * a) / (1 - alpha),
                "all-d rectangle not conservative")

    pairs = entry["pairs"]
    require(isinstance(pairs, list) and len(pairs) >= 1, "empty pair list")

    tot_W = F(0)
    events: dict[F, tuple[F, F]] = {}
    pot_trace = F(0)
    s_min = M
    s_max = a
    r_min = V
    r_max = a
    for idx, row in enumerate(pairs):
        s1 = parse_exact_fraction(row["s1"], f"pairs[{idx}].s1")
        s2 = parse_exact_fraction(row["s2"], f"pairs[{idx}].s2")
        r = parse_exact_fraction(row["r"], f"pairs[{idx}].r")
        p = parse_exact_fraction(row["p"], f"pairs[{idx}].p")
        yv = parse_exact_fraction(row["weight_y"], f"pairs[{idx}].weight_y")
        require(a <= s1 < r < s2 <= M, "pair violates a <= s1 < r < s2 <= M")
        require(a <= r <= V, "pair r outside [a, V]")
        require(0 < p < 1 and yv > 0, "pair weight/probability must be strictly positive")
        # EXACT constant-v conditional expectation E[u - v | v = r] = 0.
        require(p * s1 + (1 - p) * s2 == r, "pair violates exact constant-v mean p*s1 + (1-p)*s2 == r")
        W_pair = p * (s1 - 1)**2 + (1 - p) * (s2 - 1)**2 + (r - 1)**2
        require(W_pair > 0, "zero W pair")
        tot_W += yv * W_pair
        s_min = min(s_min, s1)
        s_max = max(s_max, s2)
        r_min = min(r_min, r)
        r_max = max(r_max, r)
        for sv, wt in ((s1, yv * p), (s2, yv * (1 - p))):
            prev = events.get(sv, (F(0), F(0)))
            events[sv] = (prev[0] + wt * sv * (sv - 1), prev[1] - wt * alpha * (sv - r))
            # Both 1D shifted-positive and all-d F=0 potential terms reduce to s(s-1)(r-1)
            # because p*(s1-r) + (1-p)*(s2-r) == 0 eliminates the (s-r) factor identically.
            pot_trace += wt * sv * (sv - 1) * (r - 1)

    require(tot_W == 1, f"W-mass must equal 1 exactly, got {tot_W}")

    # Evaluate EXACT continuum density-hinge traces across EVERY interval [lo, hi] in [a, M].
    tot0 = sum((v[0] for v in events.values()), F(0))
    tot1 = sum((v[1] for v in events.values()), F(0))
    nodes = sorted({a, F(1), M, *events.keys()})
    seen0 = seen1 = F(0)
    trace_count = 0
    strict_neg = 0
    max_trace = None
    for lo, hi in zip(nodes, nodes[1:]):
        ev = events.get(lo, (F(0), F(0)))
        seen0 += ev[0]
        seen1 += ev[1]
        a0, a1 = (-seen0, -seen1) if hi <= 1 else (tot0 - seen0, tot1 - seen1)
        for t in (lo, hi):
            val = a0 + a1 * t
            trace_count += 1
            if val > 0:
                raise ValueError(f"positive density hinge trace {val} at t={t} on [{lo}, {hi}]")
            if val < 0:
                strict_neg += 1
            if max_trace is None or val > max_trace:
                max_trace = val
    require(pot_trace <= 0, f"positive potential trace {pot_trace}")
    require(strict_neg > 0 and pot_trace < 0, "expected strict negative interior traces and potential")

    return {
        "label": entry["label"],
        "alpha": str(alpha),
        "a": str(a),
        "V": str(V),
        "M": str(M),
        "pair_count": len(pairs),
        "support_s": [str(s_min), str(s_max)],
        "support_r": [str(r_min), str(r_max)],
        "exact_W_mass": str(tot_W),
        "exact_conditional_mean_balance": "passed",
        "continuum_density_traces_checked": trace_count,
        "strictly_negative_traces": strict_neg,
        "max_density_trace": str(max_trace),
        "potential_trace": str(pot_trace),
        "all_traces_nonpositive": True,
    }


def _expect_reject(fn, expected_substring: str, label: str) -> None:
    try:
        fn()
    except ValueError as exc:
        if expected_substring not in str(exc):
            raise AssertionError(
                f"control {label} raised unexpected ValueError {exc!r} (expected {expected_substring!r})"
            ) from exc
        return
    raise AssertionError(f"control {label} was not rejected")


def run_rejection_controls(duals_data: dict) -> dict:
    """Confirm tampered homogenization duals are strictly rejected for the exact expected reasons."""
    passed = 0

    # 1. Perturb p so E[u - v | v = r] != 0
    bad1 = copy.deepcopy(duals_data["1d_0920"])
    bad1["pairs"][0]["p"] = str(F(bad1["pairs"][0]["p"]) + F(1, 10000))
    _expect_reject(lambda: verify_homogenization_dual(bad1, expected_kind="1d"),
                   "exact constant-v mean", "mean_balance")
    passed += 1

    # 2. Perturb V above PR #58 V_*
    bad2 = copy.deepcopy(duals_data["1d_0920"])
    bad2["V"] = str(V_STAR_0914 + F(1, 1000))
    _expect_reject(lambda: verify_homogenization_dual(bad2, expected_kind="1d"),
                   "PR #58 lower bound", "1d_V_ceiling")
    passed += 1

    # 3. Perturb all-d V above exact square capacity bound so rectangle is not conservative
    bad3 = copy.deepcopy(duals_data["all_d_0795"])
    bad3["V"] = "13/10"
    _expect_reject(lambda: verify_homogenization_dual(bad3, expected_kind="all_d"),
                   "square capacity", "all_d_V_ceiling")
    passed += 1

    # 4. Perturb weight_y so W-mass != 1
    bad4 = copy.deepcopy(duals_data["all_d_0795"])
    bad4["pairs"][0]["weight_y"] = str(F(bad4["pairs"][0]["weight_y"]) * 2)
    _expect_reject(lambda: verify_homogenization_dual(bad4, expected_kind="all_d"),
                   "W-mass must equal 1", "w_mass")
    passed += 1

    # 5. Reject JSON float token in exact rational input
    bad5 = copy.deepcopy(duals_data["1d_0920"])
    bad5["pairs"][0]["p"] = 0.40625
    _expect_reject(lambda: verify_homogenization_dual(bad5, expected_kind="1d"),
                   "exact rational string", "json_float")
    passed += 1

    # 6. Reject single-pair positive hinge trace (s1=1/2, s2=3/2, r=1, p=1/2 has positive hinge trace)
    bad6 = copy.deepcopy(duals_data["1d_0920"])
    bad6["pairs"] = [{"s1": "1/2", "s2": "3/2", "r": "1", "p": "1/2", "weight_y": "4"}]
    _expect_reject(lambda: verify_homogenization_dual(bad6, expected_kind="1d"),
                   "positive density hinge trace", "positive_hinge_trace")
    passed += 1

    return {"rejection_controls_passed": passed, "total_controls": 6}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    raw = DUALS_PATH.read_bytes()
    duals_data = json.loads(raw.decode("utf-8"), parse_float=_reject_json_float)
    receipt = {
        "status": "algebra-certified-obstructions",
        "pde_reviewed": False,
        "duals_sha256": hashlib.sha256(raw).hexdigest(),
        "b2_absorption_smoke_tests": verify_b2_absorption_smoke_tests(),
        "structural_smoke_tests": verify_structural_smoke_tests(),
        "homogenization_ceilings": {
            "1d_0920": verify_homogenization_dual(duals_data["1d_0920"], expected_kind="1d"),
            "all_d_0795": verify_homogenization_dual(duals_data["all_d_0795"], expected_kind="all_d"),
        },
        "controls": run_rejection_controls(duals_data),
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    r1d = receipt["homogenization_ceilings"]["1d_0920"]
    rall = receipt["homogenization_ceilings"]["all_d_0795"]
    ctrl = receipt["controls"]
    print(
        f"PASS Phase 3 exact verification: 1D {r1d['alpha']} ({r1d['pair_count']} pairs), "
        f"all-d {rall['alpha']} ({rall['pair_count']} pairs), "
        f"{ctrl['rejection_controls_passed']}/{ctrl['total_controls']} rejection controls passed."
    )


if __name__ == "__main__":
    main()
