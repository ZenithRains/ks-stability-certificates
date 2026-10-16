# Positive-margin parameter openness

The [theory note](../../../theory/positive-margin-parameter-openness.md)
proves quantitative stability of positive continuous-entropy feasibility
under changes of alpha and the comparison rectangle. It also proves that
finite strict shifted-calibration chains, including their established
smaller-alpha reuse, have an achievable interval with an open upper endpoint.

The fixed continuation example has

- Alpha: `91300000001/100000000000` = 0.91300000001.
- Certified normalized margin: `1/1250000` = 0.0000008.
- The same rectangle, curvature coefficients, and positive potential
  coefficient as the preceding alpha 0.913 witness.
- Full-domain entropy verification: 270 charts, 1120 leaves, maximum depth 18.
- Comparison verification: seven strict stages and ten rejection controls.

`audit_witness_extension.py` deterministically constructs the example from
the frozen alpha 0.913 witness, checks the quantitative margin bound, and
rechecks all scalar comparison inequalities by exact rational arithmetic.
Its source inputs are bound in `strict-extension-audit.json`.
`verify_stability_bounds_independent.py` checks the transport expansion
and its three parameter derivatives as exact multivariate polynomials.

The comparison and full-domain entropy programs are reused unchanged from
the preceding packages. `strict-extension-primary-receipt.json` contains
the full exact Bernstein cover. `strict-extension-independent-receipt.json`
reconstructs the joint polynomial directly and checks every leaf and the
complete cover. The generated witness is stored in
`strict-extension-entropy.json`, and its comparison input is
`strict-extension-descriptor.json`.

Run from the repository root:

```sh
python3 verification/continuum-20261016/parameter-openness/audit_witness_extension.py
python3 verification/continuum-20261016/parameter-openness/verify_stability_bounds_independent.py
python3 verification/continuum-20261016/shifted-floor/replay_shifted_floor.py verification/continuum-20261016/parameter-openness/strict-extension-descriptor.json --self-test --output /tmp/openness-floor.json
python3 verification/continuum-20261016/shifted-positive/replay_positive_entropy.py --candidate verification/continuum-20261016/parameter-openness/strict-extension-entropy.json --output /tmp/openness-primary.json
python3 verification/continuum-20261016/shifted-positive/verify_primal_independent.py verification/continuum-20261016/parameter-openness/strict-extension-entropy.json verification/continuum-20261016/parameter-openness/strict-extension-primary-receipt.json --descriptor verification/continuum-20261016/parameter-openness/strict-extension-descriptor.json --output /tmp/openness-independent.json
```

The generator and polynomial verifier also run from another working
directory. The generator locates its repository through the frozen source
witness and accepts explicit `--repository` and `--output-directory` options.
The polynomial verifier accepts an explicit `--output` path.

The [independent AI review](../../../docs/reviews/positive-margin-parameter-openness-20261016.md)
checks the transport constants, the finite-chain interval argument, and the
fixed continuation example. `independent-review.json` binds the final files
and the unchanged shared replay programs. This package establishes
continuous-entropy and comparison feasibility. General-data stabilization
records use their accepted PDE coefficient contract.
