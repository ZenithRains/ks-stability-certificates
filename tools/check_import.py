"""Check imported byte hashes and source-TeX/integer-data agreement."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        manifest = json.loads((root / "archive/import-manifest.json").read_text())
        for item in manifest["files"]:
            path = (root / item["path"]).resolve()
            require(path.is_relative_to(root), "import path escapes repository")
            raw = path.read_bytes()
            require(hashlib.sha256(raw).hexdigest() == item["sha256"],
                    f"import bytes changed: {item['path']}")
        tex = (root / "theory/refined_stabilization.tex").read_text()
        for label, certificate in (("tab:all-coefficients", "all-d-0781"),
                                   ("tab:d4-coefficients", "d-le-4-0805")):
            marker = "\\label{" + label + "}"
            require(tex.count(marker) == 1, f"unique source table missing: {label}")
            table = tex.split(marker, 1)[1].split("\\end{tabular}", 1)[0]
            rows = []
            for line in table.splitlines():
                if not re.match(r"^\s*\d+\s*&", line):
                    continue
                require(line.rstrip().endswith("\\\\"), f"{label}: unterminated row")
                cells = [cell.strip() for cell in line.rstrip()[:-2].split("&")]
                require(len(cells) == 4, f"{label}: expected four columns")
                cells = ["" if cell == r"\text{--}" else cell for cell in cells]
                require(all(not cell or re.fullmatch(r"-?\d+", cell) for cell in cells),
                        f"{label}: unexpected table cell")
                rows.append(cells)
            data = json.loads((root / "certificates" / certificate / "coefficients.json").read_text())
            require([int(row[0]) for row in rows] == list(range(len(rows))), f"{label}: row indices")
            for column, key in enumerate(("lo", "hi", "G"), 1):
                values = [int(row[column]) for row in rows if row[column]]
                require(values == data[key], f"{label}: TeX/JSON mismatch in {key}")
        print(f"PASS {len(manifest['files'])} imported file hashes and both source-TeX coefficient tables")
        print("PDF visual comparison and full PDE review are outside this check.")
    except (ValueError, KeyError, OSError, IndexError) as exc:
        print(f"Import check failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
