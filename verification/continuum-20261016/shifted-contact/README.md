# Shifted-rectangle zero optimum and global contact closure

This package accompanies
[the complete theorem](../../../theory/shifted-global-contact-obstruction.md).
On the merged shifted-floor rectangle at `alpha=183/200`, the full convex
entropy optimum equals zero. Every weak globally feasible C1 density
entropy has zero positive-potential coefficient and is flat throughout
an explicitly determined interior density interval. Two exact boundary
entropies attain the normalized zero optimum.

The certificate has 197 strictly positive rational weights. Its support is
strictly contained in the comparison rectangle, including a signal gap of
`1/20000`. The SHA256 of `dual.json` is
`3365289f79bb13b578e28967f097698509f2b0484b420dd3caf1573462836a0a`.

| File | Role |
|---|---|
| `dual.json` | Byte-preserved rational zero-dual certificate |
| `dual-receipt.json` | Frozen continuum replay receipt |
| `replay_contact_closure.py` | Zero-dual and strict-kernel closure checks |
| `contact-closure-receipt.json` | Closure and explicit-optimizer receipt |
| `verify_dual_by_hinges.py` | Independent direct substitution of anchored hinges into the joint expression |
| `hinge-independent-receipt.json` | Independent dual checks and rejection controls |
| `verify_contact_independent.py` | Independent strict-kernel reconstruction and optimizer polynomial identity |
| `contact-independent-receipt.json` | Independent closure arithmetic receipt |
| `independent-review.json` | Hash-bound review of the canonical theorem and package |

All programs use Python's standard library. The two independent scripts
remain in the same directory because the contact script imports its
neighbor's direct joint-expression evaluator.

From the repository root, reproduce the four receipts without overwriting
archived evidence:

```sh
python3 -S verification/continuum-20261015/dual/replay_mass_dual.py verification/continuum-20261016/shifted-contact/dual.json --output /tmp/shifted-dual-receipt.json
python3 -S verification/continuum-20261016/shifted-contact/replay_contact_closure.py verification/continuum-20261016/shifted-contact/dual.json --output /tmp/shifted-closure-receipt.json
python3 -S verification/continuum-20261016/shifted-contact/verify_dual_by_hinges.py verification/continuum-20261016/shifted-contact/dual.json --descriptor verification/continuum-20261016/shifted-floor/shifted-0915-descriptor.json --output /tmp/shifted-hinge-receipt.json
python3 -S verification/continuum-20261016/shifted-contact/verify_contact_independent.py verification/continuum-20261016/shifted-contact/dual.json --output /tmp/shifted-independent-receipt.json
```

A second existing continuum replay also accepts the certificate:

```sh
python3 -S verification/continuum-20261015/reviews/independent_kernel_dual.py --mass-upper verification/continuum-20261016/shifted-contact/dual.json
```

The direct-hinge review checks all 368 density endpoint traces, 50 signal
endpoint traces, the exact zero potential coefficient, and four rejection
controls. The closure calculation verifies strict negativity on all 182
interior density intervals and the exact arithmetic supporting both global
weak optimizers. The proof supplies the non-atomic curvature, two-state
incompatibility and Gronwall arguments.

[The review record](../../../docs/reviews/shifted-contact-20261016.md)
states the AI review status and the separate external PDE review status.
