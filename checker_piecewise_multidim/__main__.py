"""Run ``python -m checker_piecewise_multidim [directories ...] [--output report.json]``."""
import argparse
import json
from pathlib import Path
import sys

from . import CONTRACT_ID, VerificationError
from .core import verify_directory


def main(argv=None):
    parser = argparse.ArgumentParser(description="Exact multidimensional piecewise entropy checker.")
    parser.add_argument("directories", nargs="*", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    directories = args.directories or sorted(
        path for path in (root/"certificates-piecewise-multidim").glob("*") if path.is_dir())
    if not directories:
        parser.error("no certificate directories found")
    reports, failures = [], []
    for directory in directories:
        print(f"Checking {directory.name}...", flush=True)
        try:
            report = verify_directory(directory)
        except (VerificationError, OSError, ValueError) as exc:
            failures.append({"certificate": str(directory), "status": "not-certified", "reason": str(exc)})
            print(f"NOT CERTIFIED {directory.name}: {exc}", file=sys.stderr, flush=True)
        else:
            reports.append(report)
            print(f"ALGEBRA CERTIFIED {directory.name}: alpha <= {report['alpha_max']}, "
                  f"{report['continuous_domain_checks']} checks, {report['subrectangles']} subrectangles, "
                  f"depth {report['maximum_depth']}", flush=True)
    result = {"contract_id": CONTRACT_ID, "pde_reviewed": False,
              "status": "not-certified" if failures else "algebra-certified",
              "certificates": reports, "failures": failures}
    if args.output:
        try:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
        except OSError as exc:
            print(f"Cannot write report: {exc}", file=sys.stderr)
            return 1
    print("PDE review status: recorded separately.", flush=True)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
