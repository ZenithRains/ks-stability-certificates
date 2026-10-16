# Strict global entropy at alpha 0.91301

The [theorem](../../../theory/shifted-positive-continuum-091301.md) proves a
strict positive normalized continuous-entropy margin on a new exact shifted
rectangle at alpha 91301/100000.

| Quantity | Exact value |
| --- | --- |
| Lower endpoint $a$ | 2671407639/5000000000 |
| Signal endpoint $V$ | 5221864213/5000000000 |
| Density endpoint $M$ | 14719956983/2500000000 |
| Margin $\delta$ | 611/250000000 = 0.000002444 |
| Potential coefficient $c$ | 22828945395383750000000/125000000000002099177351 |

The entropy curvature has 21 pieces and the modified signal derivative has
15 pieces, all of degree 12. Exact anchored integration joins them into
one globally defined entropy. The whole-domain proof has 319 polynomial
charts, 1241 leaves and maximum depth 12.

Witness SHA-256:
`abd0591996feb45a6a2f5e4f95310f47caf8a095bdeb30316a045fdc983f23dd`.

`entropy.json` contains the rational witness; `receipt.json` contains its
full proof cover from the frozen positive-entropy replay.
`descriptor.json` and `floor-receipt.json` give the exact shifted-floor
comparison rectangle, seven strict stages and ten rejection controls.
`independent.json` separately reconstructs the joint polynomial, checks the
cover and matches the rectangle to the floor descriptor. `structure-controls.json` records
twelve rejected malformed entropy inputs. The
[independent review](../../../docs/reviews/shifted-positive-091301-20261016.md)
and `independent-review.json` bind these files and the reused programs.

Run from the repository root:

```sh
python3 verification/continuum-20261016/shifted-floor/replay_shifted_floor.py verification/continuum-20261016/shifted-positive-091301/descriptor.json --output /tmp/positive-091301-floor.json --self-test
python3 verification/continuum-20261016/shifted-positive/replay_positive_entropy.py --candidate verification/continuum-20261016/shifted-positive-091301/entropy.json --output /tmp/positive-091301-receipt.json
python3 verification/continuum-20261016/shifted-positive/verify_structure_controls.py verification/continuum-20261016/shifted-positive-091301/entropy.json --output /tmp/positive-091301-controls.json
python3 verification/continuum-20261016/shifted-positive/verify_primal_independent.py verification/continuum-20261016/shifted-positive-091301/entropy.json verification/continuum-20261016/shifted-positive-091301/receipt.json --descriptor verification/continuum-20261016/shifted-positive-091301/descriptor.json --output /tmp/positive-091301-independent.json
```

This record advances the continuous-entropy research endpoint from 0.913
to 0.91301. General-data stabilization uses its accepted coefficient
contract.
