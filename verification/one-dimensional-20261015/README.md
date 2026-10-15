# One-dimensional kernel-square evidence

`arithmetic.json` records the `ks-joint-entropy-1d-v1` acceptance of $\alpha=9/10$, with 11 continuous-domain conditions, 119 exact Bernstein subrectangles and maximum depth 10. It binds the coefficient bytes, own verifier sources, imported shared sources and contract.

`one-d-090-review.json` records independent `Fraction` reconstruction of the same polynomials and covers. `independent_1d_receipt_review.py` checks the one-dimensional square comparisons and provenance; its sibling `independent_receipt_review.py` supplies independent polynomial and Bernstein routines. These programs import the Python standard library.

`signal-rational-checks.json` records exact signal-square examples through $\alpha=9531/10000$. The [stabilization witness](../../theory/one-dimensional-090.md) closes the full entropy argument through $\alpha=9/10$.

`infrastructure-review.json` records the AI analytic/code review of the verifier and trusted-base workflow. The [analytic witness review](../../docs/reviews/one-dimensional-090-20261015.md) gives the full proof chain and reviewer identity. External independent mathematical review has status `pending`.

Run from the repository root:

```sh
python -m checker_1d certificates-1d/one-d-090 --output verification/one-dimensional-20261015/fresh.json
python verification/one-dimensional-20261015/independent_1d_receipt_review.py certificates-1d/one-d-090 --stage . --repo . --report verification/one-dimensional-20261015/fresh.json --out verification/one-dimensional-20261015/fresh-review.json
```
