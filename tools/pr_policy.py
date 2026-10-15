"""Check a candidate against the base commit's protected mathematical interface."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


PROTECTED_PREFIXES = ("checker/", "tools/", ".github/workflows/")
PROTECTED_FILES = {"docs/contract.md", "docs/errata.md", "requirements.txt"}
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


def registry_records(registry, context):
    require(type(registry["results"]) is list, f"{context}: results must be a list")
    indexed = {}
    for record in registry["results"]:
        name = record["id"]
        require(type(name) is str and RESULT_ID.fullmatch(name) and name not in indexed,
                f"{context}: invalid/duplicate result ID")
        indexed[name] = record
    return indexed


def snapshot(root):
    result = {}
    for path in root.rglob("*"):
        name = path.relative_to(root).as_posix()
        if any(part in (".git", ".venv", "__pycache__") for part in path.parts):
            continue
        if path.is_file() and (name in PROTECTED_FILES or name.startswith(PROTECTED_PREFIXES)):
            result[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def violations(base, candidate):
    """Compare data against the trusted base; execute no candidate code."""
    base, candidate = Path(base), Path(candidate)
    old, new = snapshot(base), snapshot(candidate)
    changed = sorted(path for path in old.keys() | new.keys() if old.get(path) != new.get(path))
    retained = {path.relative_to(base).as_posix() for path in (base / "certificates").glob("*/*.json")}
    manifest_path = base / "archive/import-manifest.json"
    if manifest_path.is_file():
        retained.add("archive/import-manifest.json")
        for item in load(manifest_path)["files"]:
            name = item["path"]
            require(type(name) is str and (base / name).resolve().is_relative_to(base.resolve()),
                    "trusted import manifest contains an invalid path")
            retained.add(name)
    for name in sorted(retained):
        old_path, new_path = base / name, candidate / name
        if (not new_path.is_file() or not new_path.resolve().is_relative_to(candidate.resolve())
                or old_path.read_bytes() != new_path.read_bytes()):
            changed.append(name + " (retained import/witness changed)")

    old_registry = load(base / "results/registry.json")
    new_registry = load(candidate / "results/registry.json")
    old_fixed = {key: value for key, value in old_registry.items() if key not in ("results", "selected")}
    new_fixed = {key: value for key, value in new_registry.items() if key not in ("results", "selected")}
    if old_fixed != new_fixed:
        changed.append("results/registry.json (fixed registry contract changed)")
    old_records, new_records = registry_records(old_registry, "base"), registry_records(new_registry, "candidate")
    for name, record in old_records.items():
        if name not in new_records or new_records[name] != record:
            changed.append(f"results/registry.json (retained result {name} changed or removed)")
    for name in new_records.keys() - old_records.keys():
        if new_records[name].get("pde_review_status") != "pending":
            changed.append(f"results/registry.json (new result {name} must have PDE review pending)")
    return changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    try:
        changed = violations(args.base, args.candidate)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"Policy check failed: {exc}", file=sys.stderr)
        return 1
    if changed:
        print("Infrastructure review required; acceptance rules changed:", file=sys.stderr)
        print("\n".join(changed), file=sys.stderr)
        print("Keep certificate improvements in a separate PR after reviewing the trusted core.", file=sys.stderr)
        return 1
    print("PASS unchanged trusted core, retained imports/witnesses/results, and new PDE-review states")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
