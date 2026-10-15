# Continuous positive-potential obstruction at 183/200

The [180-state rational certificate](dual.json) proves that the normalized continuous entropy optimum is exactly zero on the stated comparison rectangle. Every regular, absolutely continuous or completed BV witness has zero or smaller margin there. The [proof and support-containment criterion](../../theory/positive-potential-0915-obstruction.md) state the exact parameters and extension to larger coefficients on rectangles containing the support.

Run either established replay from the repository root:

```sh
python verification/continuum-20261015/dual/replay_mass_dual.py counterexamples/positive-potential-0915/dual.json
python verification/continuum-20261015/reviews/independent_kernel_dual.py --mass-upper counterexamples/positive-potential-0915/dual.json
```

The [independent review](../../verification/continuum-20261015/reviews/zero-0915-independent-review.json) records exact kernel bounds, support correction, negative control and source hashes. The accepted one-dimensional general-data endpoint remains 73/80. External independent PDE review is pending.
