#!/usr/bin/env python3
"""Reproduce endpoint mass identities and targeted rejection controls.

The frozen verifier supplies acceptance.  The separate historical Fraction
review supplies full-domain reconstruction; this script checks data bindings
and exercises false claims against both implementations.
"""
import argparse
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run without Python optimization.")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    repo = args.repo.resolve()
    sys.path.insert(0, str(repo))
    sys.path.insert(0, str(repo / "verification/one-dimensional-20261015"))
    from checker import VerificationError
    from checker_piecewise_1d.core import verify_data
    from checker_piecewise_1d.inputs import parameters
    from checker_piecewise_1d.floor import floor_and_comparison
    from independent_receipt_review import (
        affine, legendre_sum, uni, validate_cover_and_bounds,
    )

    candidate = args.candidate.resolve()
    data = json.loads((candidate / "coefficients.json").read_text())
    receipt = json.loads(args.receipt.read_text())
    assert receipt["status"] == "algebra-certified" and not receipt["failures"]
    records = [r for r in receipt["certificates"]
               if r["coefficients_sha256"] == digest(candidate / "coefficients.json")]
    assert len(records) == 1
    record = records[0]
    assert record["parameters"] == data and record["certificate"] == candidate.name
    normalization = json.loads((candidate / "global-normalization.json").read_text())

    # Reconstruct each polynomial in the unscaled physical variable and
    # integrate its powers exactly; also check the Legendre zeroth-moment rule.
    denominator = data["denominator"]
    mass = F(data["potential_coefficient"])
    zeroth_mass = mass
    for knots_key, rows_key in (("h_knots", "h_curvatures"),
                                ("signal_knots", "modified_G_derivatives")):
        knots = list(map(F, data[knots_key]))
        for left, right, row in zip(knots, knots[1:], data[rows_key]):
            poly = legendre_sum(row, denominator,
                                -(left + right) / (right - left),
                                F(2) / (right - left))
            mass += sum((v * (right ** (j + 1) - left ** (j + 1)) / (j + 1)
                         for j, v in enumerate(poly)), F(0))
            zeroth_mass += (right - left) * F(row[0], denominator)
    assert mass == zeroth_mass > 0
    normalized_margin = F(data["delta"]) / mass

    def check_normalization(n):
        assert F(n["canonical_N"]) == mass
        assert F(n["canonical_delta"]) == F(data["delta"])
        assert F(n["research_delta"]) == normalized_margin
        assert F(n["global_normalization"]) == 1
        assert F(n["mean_normalization_scale"]) == mass

    check_normalization(normalization)
    controls = []

    def rejected(name, action):
        try:
            action()
        except (VerificationError, AssertionError) as error:
            controls.append({"name": name, "status": "rejected",
                             "reason": str(error) or "independent exact assertion"})
        else:
            raise AssertionError("False claim accepted: " + name)

    bad = deepcopy(data)
    bad["alpha"] = "1"
    rejected("alpha equals one", lambda: parameters(bad))

    bad = deepcopy(data)
    bad["signal_knots"][-1] = str(F(data["V"]) + F(1, 10000))
    rejected("signal endpoint differs from comparison ceiling", lambda: parameters(bad))

    bad = deepcopy(data)
    bad["denominator"] += 1
    rejected("equilibrium curvature normalization changed", lambda: parameters(bad))

    bad = deepcopy(data)
    bad["floor"]["initial_a"] = "999/1000"
    rejected("unproved initial density floor", lambda: floor_and_comparison(bad, parameters(bad)))

    bad = deepcopy(data)
    bad["h_curvatures"][0] = [-denominator]
    rejected("negative curvature on first density interval", lambda: verify_data(bad))

    bad = deepcopy(data)
    bad["delta"] = "1000000"
    rejected("inflated joint dissipation margin", lambda: verify_data(bad))

    left, right = map(F, data["h_knots"][:2])
    curvature = legendre_sum(data["h_curvatures"][0], denominator,
                             -(left + right) / (right - left), F(2) / (right - left))
    local = affine(curvature, left, right - left)
    local[0] -= F(data["h_convexity"])
    poly = uni(local)
    check = next(r for r in record["checks"] if r["name"] == "curvature_0")
    validate_cover_and_bounds(poly, check)
    bad_check = deepcopy(check)
    bad_check["leaves"].pop()
    rejected("omitted complete-cover leaf", lambda: validate_cover_and_bounds(poly, bad_check))
    bad_check = deepcopy(check)
    bad_check["leaves"][0]["minimum"] = str(F(bad_check["leaves"][0]["minimum"]) + 1)
    rejected("fabricated Bernstein lower bound", lambda: validate_cover_and_bounds(poly, bad_check))

    bad_norm = deepcopy(normalization)
    bad_norm["research_delta"] = str(normalized_margin + F(1, 1000000))
    rejected("inflated globally normalized margin", lambda: check_normalization(bad_norm))

    result = {
        "status": "exact mass identities and rejection controls passed",
        "alpha": data["alpha"],
        "coefficients_sha256": digest(candidate / "coefficients.json"),
        "receipt_sha256": digest(args.receipt),
        "review_script_sha256": digest(Path(__file__)),
        "canonical_global_mass": str(mass),
        "normalized_delta": str(normalized_margin),
        "mass_reconstruction": "Exact physical-variable power antiderivatives equal the independent zeroth Legendre coefficient sum",
        "negative_controls": controls,
        "external_independent_PDE_review": "pending",
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print("PASS", data["alpha"], len(controls), "rejection controls; normalized delta", normalized_margin)


if __name__ == "__main__":
    main()
