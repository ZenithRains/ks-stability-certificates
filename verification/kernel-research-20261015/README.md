# Kernel research verification

`one-d-09002-arithmetic.json` records all 11 conditions of the established one-dimensional contract at `alpha=4501/5000`, covering 125 rational Bernstein rectangles. `one-d-09002-review.json` records a separate standard-library `Fraction` reconstruction of each polynomial, cover, bound and provenance hash. The reproduction commands are in [the refinement statement](../../theory/kernel-research-20261015.md).

The AI analytic review inherits the established one-dimensional proof and checks the new strict comparison margins. The reviewers share analytic sources; the rational reconstruction uses its own polynomial implementation. External independent PDE review has status `pending`.

## Radial calibrations

`radial-arithmetic.json` binds the fixed radial coefficients, frozen verifier, shared sources and contract. It records 223 exact Bernstein leaves for `d-le-3-083` and 241 for `d-le-4-0818`. Both archived covers equal their independently regenerated covers.

`radial-d3-083-review.json` and `radial-d4-0818-review.json` contain separate standard-library `Fraction` reconstructions of every joint polynomial and complete cover, as well as the strict comparison and provenance checks. `d3-calibration.json` and `d4-calibration.json` carry the fixed scalar calibrations; their review receipts bind exact moment and outward-integral replays. The [analytic review](../../docs/reviews/radial-calibration-20261015.md) covers the radial identities and kernel boundaries.

Run from the repository root:

```sh
python verification/kernel-research-20261015/review_3d_calibration.py verification/kernel-research-20261015/d3-calibration.json --output verification/kernel-research-20261015/fresh-d3-calibration-review.json
python verification/kernel-research-20261015/review_d4_integral.py verification/kernel-research-20261015/d4-calibration.json --output verification/kernel-research-20261015/fresh-d4-calibration-review.json
python verification/kernel-research-20261015/review_radial_receipt.py certificates-radial/d-le-3-083 --repo . --report verification/kernel-research-20261015/radial-arithmetic.json --output verification/kernel-research-20261015/fresh-d3-review.json
python verification/kernel-research-20261015/review_radial_receipt.py certificates-radial/d-le-4-0818 --repo . --report verification/kernel-research-20261015/radial-arithmetic.json --d4-artifact verification/kernel-research-20261015/d4-calibration.json --d4-review verification/kernel-research-20261015/d4-calibration-review.json --output verification/kernel-research-20261015/fresh-d4-review.json
```

The AI reviewers share analytic sources. Their separate arithmetic implementations and analytic reviews have explicit identities; external independent PDE review remains `pending`.

## One-dimensional 0.901 refinement

`one-d-0901-arithmetic.json` records 11 conditions, 277 exact Bernstein leaves and maximum depth 16. `one-d-0901-review.json` records a complete separate Fraction reconstruction and binds the canonical fresh report and matching archived cover. The [fixed statement](../../theory/one-dimensional-0901.md) records parameters and reproduction commands.

## One-dimensional positive potential

`potential-091-arithmetic.json` records eleven conditions over 196 exact Bernstein rectangles, maximum depth 14, for the new `ks-joint-entropy-potential-1d-v1` contract. `positive-potential-091-review.json` binds the complete separate Fraction reconstruction, canonical source hashes, fresh report and matching archive. The two AI analytic reviews separately derive the reaction sign, one-dimensional cubic cancellation, positive localized energy, elliptic commutator and scaling of both the potential coefficient and signal multiplier.

```sh
python -m checker_potential_1d certificates-potential-1d/one-d-091 --output verification/kernel-research-20261015/fresh-potential.json
python verification/kernel-research-20261015/review_positive_potential_receipt.py certificates-potential-1d/one-d-091 --repo . --report verification/kernel-research-20261015/potential-091-arithmetic.json --output verification/kernel-research-20261015/fresh-potential-review.json
```
