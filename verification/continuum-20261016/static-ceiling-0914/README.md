# Static-comparison and entropy ceiling at 457/500

This package proves an upper bound for the one-dimensional mechanism consisting of raw-square initialization, arbitrary static density-floor capacity feedback, and the complete convex-entropy joint inequality. The endpoint is `457/500`; the obstruction persists for every larger coefficient below one.

The characteristic pair is

- `a_star = 226519301767/430000000000`,
- `V_star = 10445253169/10000000000`.

The files separate the two finite mathematical witnesses and their exact checks:

| File | Content |
| --- | --- |
| `capacity-trial.json` | Rational two-segment density profile and required strict bounds |
| `replay_capacity.py` | Rational interval integration of the signal quadratic |
| `capacity-receipt.json` | Strict capacity gap above `9/100000000` and negative coefficient slope |
| `verify_two_segment_independent.py`, `capacity-independent.json` | Independent symbolic Laurent integration and exact interval receipt |
| `verify_capacity_controls.py`, `capacity-controls.json` | Eight rejected malformed capacity claims |
| `dual.json` | 269 positive rational joint weights with normalized quadratic mass one |
| `dual-receipt.json` | Acceptance by the previously established continuous-kernel replay |
| `independent-dual-replay.txt` | Result from the separate frozen kernel implementation |
| `verify_ceiling.py` | Direct checks of support, strict interior density kernels and scalar comparison inequalities |
| `ceiling-checks.json` | 245 strictly negative interior kernel midpoints and exact scalar separations |
| `verify_zero_dual_independent.py`, `dual-independent.json` | Independent direct-J hinges, all one-sided traces and four rejection controls |
| `independent-review.json` | Final source-bound mathematical and arithmetic review |

The dual support lies in

```
s: [226519301767/430000000000, 299/256]
r: [6157/6400, 10445253169/10000000000].
```

Its potential kernel is exactly zero. The complete affine and step kernels are nonpositive, including all one-sided traces. Complementarity and the 245 strict interior density-kernel signs force a weakly feasible convex C1 entropy to be flat across the indicated density span. The fixed states `(3/4,99/100)` and `(9/8,99/100)` then exclude a positive potential coefficient.

Run from the repository root:

```sh
python verification/continuum-20261015/dual/replay_mass_dual.py verification/continuum-20261016/static-ceiling-0914/dual.json
python verification/continuum-20261015/reviews/independent_kernel_dual.py --mass-upper verification/continuum-20261016/static-ceiling-0914/dual.json
python verification/continuum-20261016/static-ceiling-0914/verify_ceiling.py verification/continuum-20261016/static-ceiling-0914/dual.json
python verification/continuum-20261016/static-ceiling-0914/replay_capacity.py verification/continuum-20261016/static-ceiling-0914/capacity-trial.json --output /tmp/ks-capacity-0914-replay.json
python verification/continuum-20261016/static-ceiling-0914/verify_two_segment_independent.py verification/continuum-20261016/static-ceiling-0914/capacity-trial.json --primary-receipt verification/continuum-20261016/static-ceiling-0914/capacity-receipt.json --output /tmp/ks-capacity-0914-independent.json
python verification/continuum-20261016/static-ceiling-0914/verify_zero_dual_independent.py verification/continuum-20261016/static-ceiling-0914/dual.json --trial verification/continuum-20261016/static-ceiling-0914/capacity-trial.json --output /tmp/ks-dual-0914-independent.json
python verification/continuum-20261016/static-ceiling-0914/verify_capacity_controls.py
```

The analytic statements are [the parameter-ceiling theorem](../../../theory/static-comparison-entropy-ceiling-0914.md) and [the capacity trial](../../../theory/two-segment-capacity-obstruction-0914.md). The [independent AI review](../../../docs/reviews/static-ceiling-0914-20261016.md) records the analytic and arithmetic checks. Every new file is additive; earlier certificates and replay sources retain their original bytes. External independent mathematical review of the PDE framework remains pending.
