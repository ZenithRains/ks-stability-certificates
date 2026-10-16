# Positive continuous entropies on shifted rectangles

The [theorem](../../../theory/shifted-positive-continuum-091295.md) constructs
strict global entropies on the shifted comparison rectangles at alpha
0.9129 and 0.91295. Both witnesses have exact curvature mass one, positive
potential coefficient, and positive Bernstein controls for h'' and
m = G' - c alpha r.

| Record | Alpha | Exact margin | Joint charts | Subdivision leaves | Maximum depth |
| --- | --- | --- | --- | --- | --- |
| `09129` | 9129/10000 | 70001/10000000000 | 270 | 1025 | 12 |
| `091295` | 18259/20000 | 21113/10000000000 | 270 | 1138 | 12 |

Each `entropy-*.json` gives the fixed rational coefficients. Its
`entropy-*-receipt.json` records the complete Bernstein proof cover.
`independent-*.json` checks that cover using a separately reconstructed
joint polynomial. `floor-*.json` and `floor-*-receipt.json` bind the
corresponding seven-stage shifted-floor comparison. These are research
records for continuous entropy optimization; stabilization coefficient
records retain their accepted PDE contract.

Run from the repository root, replacing `091295` with `09129` for the
preceding witness:

```sh
python3 verification/continuum-20261016/shifted-positive/replay_positive_entropy.py --candidate verification/continuum-20261016/shifted-positive/entropy-091295.json --output /tmp/entropy-091295-receipt.json
python3 verification/continuum-20261016/shifted-positive/verify_structure_controls.py verification/continuum-20261016/shifted-positive/entropy-091295.json --output /tmp/structure-controls-091295.json
python3 verification/continuum-20261016/shifted-positive/verify_primal_independent.py verification/continuum-20261016/shifted-positive/entropy-091295.json verification/continuum-20261016/shifted-positive/entropy-091295-receipt.json --descriptor verification/continuum-20261016/shifted-positive/floor-091295.json --output /tmp/independent-091295.json
python3 verification/continuum-20261016/shifted-floor/replay_shifted_floor.py verification/continuum-20261016/shifted-positive/floor-091295.json --output /tmp/floor-091295-receipt.json --self-test
```

The new entropy replay validates the full domain, strict knot order, unique
equilibrium anchor, complete segment and degree data, positive controls,
parameter order and exact normalization. Twelve malformed-input controls
are rejected for each witness. The historical entropy replays and frozen
coefficient checkers remain separate programs.

## Certified upper bound at alpha 0.913

`dual-upper-0913.json` gives 461 positive rational states on the PR50
rectangle, with normalized quadratic mass one. Its full-function upper
bound is 34788681133/200000000000000 = 0.000173943405665. The two archived
replays certify every one-sided density and signal kernel condition.

```sh
python3 verification/continuum-20261015/dual/replay_mass_dual.py verification/continuum-20261016/shifted-positive/dual-upper-0913.json --output /tmp/dual-upper-0913-receipt.json
python3 verification/continuum-20261015/reviews/independent_kernel_dual.py verification/continuum-20261016/shifted-positive/dual-upper-0913.json --mass-upper --output /tmp/dual-upper-0913-independent.json
```
