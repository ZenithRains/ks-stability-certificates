"""Run with ``python -m checker_even_radial_d6_d8 [certificate-directory ...] [--output report.json]``."""

import argparse
import json
from pathlib import Path
import sys

from . import CONTRACT_ID
from .core import verify_directory


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Exact radial calibration and piecewise joint entropy in dimensions six and eight."
    )
    parser.add_argument("directories", nargs="*", type=Path, help="directories containing coefficients.json")
    parser.add_argument("--output", type=Path, help="write the complete machine-readable report")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    directories = args.directories or sorted(
        path for path in (root / "certificates-even-radial-d6-d8").glob("*") if path.is_dir()
    )
    if not directories:
        parser.error("no certificate directories found")
    reports, failures = [], []
    for directory in directories:
        print(f"Checking {directory.name}...", flush=True)
        try:
            report = verify_directory(directory)
        except (OSError, ValueError) as exc:
            failures.append({"certificate": str(directory), "status": "not-certified",
                             "pde_reviewed": False, "reason": str(exc)})
            print(f"NOT CERTIFIED {directory.name}: {exc}", file=sys.stderr, flush=True)
        else:
            reports.append(report)
            print(f"ALGEBRA CERTIFIED {directory.name}: alpha <= {report['alpha_max']}, "
                  f"dimension={report['dimension_bound']}, {report['continuous_domain_checks']} checks, "
                  f"{report['subrectangles']} subrectangles, depth {report['maximum_depth']}", flush=True)
    result = {"contract_id": CONTRACT_ID, "pde_reviewed": False,
              "status": "not-certified" if failures else "algebra-certified",
              "certificates": reports, "failures": failures}
    if args.output:
        try:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        except OSError as exc:
            print(f"Cannot write report: {exc}", file=sys.stderr)
            return 1
    print("PDE review remains pending.", flush=True)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
