"""Validate result/track/provenance bindings and generate the README table.

This checks metadata consistency. It never promotes a PDE-review status or
replaces a fresh run of the exact checker.
"""

import argparse
from decimal import Decimal
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import sys


CONTRACT = "ks-joint-entropy-v1"
START, END = "<!-- RESULTS:BEGIN -->", "<!-- RESULTS:END -->"
RESULT_ID = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?\Z")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def pairs(items):
    result = {}
    for key, value in items:
        require(key not in result, f"duplicate JSON key: {key}")
        result[key] = value
    return result


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=pairs)


def safe_file(root, name):
    require(type(name) is str, "file path must be a string")
    path = root / name
    resolved = path.resolve()
    require(resolved.is_relative_to(root.resolve()), "file path escapes repository")
    require(path.is_file(), f"missing file: {name}")
    return path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def receipt_index(receipt, context):
    require(receipt["contract_id"] == CONTRACT and receipt["status"] == "algebra-certified",
            f"{context}: arithmetic receipt failed or has wrong contract")
    require(receipt["pde_reviewed"] is False, f"{context}: arithmetic receipt claims PDE review")
    require(receipt.get("failures") == [], f"{context}: arithmetic receipt contains failures")
    require(type(receipt["certificates"]) is list, f"{context}: certificate list missing")
    indexed = {}
    for item in receipt["certificates"]:
        name = item["certificate"]
        require(type(name) is str and RESULT_ID.fullmatch(name) and name not in indexed,
                f"{context}: duplicate/invalid certificate ID")
        require(item["contract_id"] == CONTRACT and item["status"] == "algebra-certified",
                f"{context}: {name}: item is not algebra-certified under this contract")
        require(item["pde_reviewed"] is False, f"{context}: {name}: item claims PDE review")
        indexed[name] = item
    return indexed


def match_receipt(indexed, record, contract_hash, context):
    name = record["id"]
    require(name in indexed, f"{name}: missing from {context}")
    item = indexed[name]
    require(item["dimension_bound"] == record["track"] and item["alpha_max"] == record["alpha_max"],
            f"{name}: {context} scope mismatch")
    require(item["coefficients_sha256"] == record["coefficients_sha256"],
            f"{name}: {context} witness mismatch")
    require(item["contract_sha256"] == contract_hash, f"{name}: {context} contract mismatch")
    require(item["status"] == record["arithmetic_status"], f"{name}: {context} status mismatch")


def validate(root, fresh_report=None):
    root = Path(root)
    registry = load(root / "results/registry.json")
    require(registry["schema_version"] == 1, "unsupported registry schema")
    require(registry["contract_id"] == CONTRACT, "registry contract mismatch")
    contract_hash = sha(root / "docs/contract.md")
    require(registry["contract_sha256"] == contract_hash, "registry contract hash mismatch")
    fresh = None if fresh_report is None else receipt_index(load(Path(fresh_report)), "fresh report")
    records = {}
    for record in registry["results"]:
        name = record["id"]
        require(type(name) is str and RESULT_ID.fullmatch(name) and name not in records,
                "duplicate/invalid result ID")
        require(record["track"] in ("all", "4"), f"{name}: unknown track")
        require(record["contract_id"] == CONTRACT, f"{name}: contract mismatch")
        require(record["arithmetic_status"] in ("pending", "algebra-certified", "failed"),
                f"{name}: invalid arithmetic status")
        require(record["pde_review_status"] in ("pending", "gap found", "reviewed"),
                f"{name}: invalid PDE-review status")
        require(record["lambda_range"] == "lambda > 0", f"{name}: lambda scope changed")
        require(record["initial_data"] == "BUC(R^d), positive spatial infimum",
                f"{name}: initial-data scope changed")
        require(record["solution_class"] == "global bounded classical solution",
                f"{name}: solution scope changed")
        require(record["coefficient_path"] == f"certificates/{name}/coefficients.json",
                f"{name}: coefficient_path must be certificates/{{id}}/coefficients.json")
        coefficient_path = safe_file(root, record["coefficient_path"])
        coefficient = load(coefficient_path)
        require(coefficient["dimension_bound"] == record["track"], f"{name}: dimension mismatch")
        require(coefficient["alpha"] == record["alpha_max"], f"{name}: alpha mismatch")
        require(sha(coefficient_path) == record["coefficients_sha256"], f"{name}: witness hash mismatch")
        safe_file(root, record["pde_review_record"])
        if record["arithmetic_status"] == "algebra-certified":
            receipt = load(safe_file(root, record["receipt_path"]))
            match_receipt(receipt_index(receipt, "retained receipt"), record, contract_hash, "retained receipt")
        if fresh is not None:
            match_receipt(fresh, record, contract_hash, "fresh report")
        records[name] = record
    require(set(registry["selected"]) == {"all", "4"}, "selected tracks mismatch")
    selected = []
    for track in ("all", "4"):
        name = registry["selected"][track]
        require(name in records and records[name]["track"] == track, "selected result has wrong track")
        selected.append(records[name])
    return selected


def table(records):
    rows = ["| Track | Exact endpoint | Decimal | Arithmetic | PDE review |",
            "| --- | --- | --- | --- | --- |"]
    for record in records:
        alpha = Fraction(record["alpha_max"])
        decimal = format(Decimal(alpha.numerator) / Decimal(alpha.denominator), ".12g")
        label = "All dimensions" if record["track"] == "all" else "Dimensions 1–4"
        rows.append(f"| {label} | {alpha} | {decimal} | {record['arithmetic_status']} | {record['pde_review_status']} |")
    return "\n".join(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--fresh-report", type=Path,
                        help="bind every record to this invocation's trusted checker report")
    args = parser.parse_args()
    try:
        records = validate(args.root, args.fresh_report)
        readme = args.root / "README.md"
        text = readme.read_text(encoding="utf-8")
        require(text.count(START) == text.count(END) == 1, "README table markers invalid")
        before, rest = text.split(START)
        _, after = rest.split(END)
        generated = before + START + "\n" + table(records) + "\n" + END + after
        if args.check:
            require(text == generated, "README table is stale; run python tools/project_status.py")
        else:
            readme.write_text(generated, encoding="utf-8")
        if args.fresh_report:
            print("PASS result tracks, witness/contract hashes, fresh arithmetic report, and README table")
        else:
            print("PASS metadata consistency only: retained receipts and README table; no fresh arithmetic check")
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"Metadata check failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
