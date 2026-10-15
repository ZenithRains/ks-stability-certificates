# Continuous entropy analytic obstacles

The proof is [continuum-global-obstacles.md](../../../theory/continuum-global-obstacles.md).
This package replays its rational algebra and fixed-rectangle normalized-margin
upper bounds.

| File | Role |
|---|---|
| `verify_global_obstacles.py` | Portable exact replay, optional SciPy diagnostics, and manifest verification |
| `boxes.json` | Five explicit rational comparison rectangles |
| `exact-receipt.json` | Exact polynomial identities, negative-power enclosures, and rational margin bounds |
| `diagnostic-receipt.json` | Optional numerical positive-moment and equilibrium-limit diagnostics |
| `sha256-manifest.json` | SHA256 binding for the proof, verifier, inputs, and receipts |

From the repository root, run the standard-library replay and hash check:

```sh
python3 verification/continuum-20261015/analytic/verify_global_obstacles.py --exact-only
python3 verification/continuum-20261015/analytic/verify_global_obstacles.py --check-manifest
```

The exact replay also runs with `python3 -S`, which disables third-party site
packages. It uses paths relative to the verifier and works from any working
directory.

The optional numerical diagnostic requires SciPy:

```sh
python3 verification/continuum-20261015/analytic/verify_global_obstacles.py --diagnostics
```

Exact acceptance uses `Fraction` coefficient comparisons and integer-power
inequalities. The proof supplies the positive integration and convexity steps.
The numerical diagnostic records quadrature values and error estimates.

All reported upper bounds concern the normalized strict margin on the stated
rectangle. Each parameter's feasibility and the continuous entropy family's
strict parameter ceiling remain separate mathematical questions. The independent
review binds the SHA256 manifest; the manifest covers the publication artifacts
and keeps the review outside its file set.
