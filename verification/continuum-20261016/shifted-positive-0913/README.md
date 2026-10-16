# Strict global entropy at alpha 0.913

The [theorem](../../../theory/shifted-positive-continuum-0913.md) proves a
strictly positive normalized continuous-entropy margin on the exact PR50
shifted rectangle at alpha 913/1000.

- Exact margin: 2047/2500000000 = 0.0000008188.
- Entropy-curvature pieces: 19, each of degree 12.
- Modified signal-derivative pieces: 14, each of degree 12.
- Whole-domain proof: 270 polynomial charts, 1129 leaves, maximum depth 18.
- Fixed witness SHA-256: `fcd3186616915541205be51cc3cf38e14abd2db1de9d1a3b7c1910fb284d5e0a`.

`entropy.json` contains the fixed rational witness, `receipt.json` gives
its full Bernstein proof cover, and `independent.json` reconstructs the
joint polynomial and verifies that cover separately. `structure-controls.json`
records twelve rejected malformed inputs. The replay programs are reused
from the preceding shifted-positive research increment.

The floor input is the previously verified
[shifted-0913 descriptor](../shifted-floor/shifted-0913-descriptor.json),
whose alpha and all three rectangle endpoints match this witness exactly.
The [461-state upper bound](../shifted-positive/dual-upper-0913.json)
combines with this positive witness to give a certified interval for the
full continuous-function optimum.

Run from the repository root:

```sh
python3 verification/continuum-20261016/shifted-positive/replay_positive_entropy.py --candidate verification/continuum-20261016/shifted-positive-0913/entropy.json --output /tmp/positive-0913-receipt.json
python3 verification/continuum-20261016/shifted-positive/verify_structure_controls.py verification/continuum-20261016/shifted-positive-0913/entropy.json --output /tmp/positive-0913-controls.json
python3 verification/continuum-20261016/shifted-positive/verify_primal_independent.py verification/continuum-20261016/shifted-positive-0913/entropy.json verification/continuum-20261016/shifted-positive-0913/receipt.json --descriptor verification/continuum-20261016/shifted-floor/shifted-0913-descriptor.json --output /tmp/positive-0913-independent.json
```

The [independent review](../../../docs/reviews/shifted-positive-0913-20261016.md)
binds the files and verification programs. This record certifies continuous
entropy feasibility on the specified rectangle. General-data stabilization
records retain their accepted coefficient contract.
