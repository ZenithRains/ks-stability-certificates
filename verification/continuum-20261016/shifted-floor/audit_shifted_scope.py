#!/usr/bin/env python3
"""Compare an archived positive dual support with a new comparison rectangle.

This is a support-containment audit. The historical dual's kernel inequalities
are verified by its own frozen replay, independently of this comparison.
"""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("old_dual", type=Path)
    parser.add_argument("new_descriptor", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    old_raw, new_raw = args.old_dual.read_bytes(), args.new_descriptor.read_bytes()
    old, new = json.loads(old_raw), json.loads(new_raw)
    require(old["schema"] == "continuous-entropy-mass-dual-v1", "unexpected historical schema")
    require(new["schema"] == "shifted-positive-floor-research-v1", "unexpected new schema")
    require(F(old["alpha"]) == F(new["alpha"]), "parameter endpoints differ")
    a, V, M = (F(new["target"][k]) for k in ("a", "V", "M"))
    states = [(i, F(s["s"]), F(s["r"])) for i, s in enumerate(old["states"])
              if F(s["D_weight"]) > 0]
    require(bool(states), "historical support has no positive weights")
    s_min, r_max = min(s for _, s, _ in states), max(r for _, _, r in states)
    excluded = [(i, s, r) for i, s, r in states if not (a <= s <= M and a <= r <= V)]
    require(a > s_min and V < r_max and bool(excluded), "expected support exclusion was not established")
    result = {
        "status": "archived positive dual support is not contained in the new rectangle",
        "alpha": old["alpha"], "historical_positive_support_count": len(states),
        "excluded_support_count": len(excluded), "historical_minimum_density": str(s_min),
        "historical_maximum_signal": str(r_max), "new_rectangle": new["target"],
        "new_floor_minus_old_support_minimum": str(a - s_min),
        "old_support_signal_maximum_minus_new_ceiling": str(r_max - V),
        "excluded_states": [{"index": i, "s": str(s), "r": str(r)} for i, s, r in excluded],
        "consequence": "The archived zero upper bound applies to rectangles containing its support. Its support does not establish a zero upper bound on this new rectangle.",
        "old_dual_sha256": hashlib.sha256(old_raw).hexdigest(),
        "new_descriptor_sha256": hashlib.sha256(new_raw).hexdigest(),
        "scope_replay_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    text = json.dumps(result, sort_keys=True, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
        print(json.dumps({"status": result["status"], "excluded_support_count": len(excluded)}))
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
