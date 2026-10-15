# Kernel research: one-dimensional coefficient refinement

## Statement and scope

For `d=1`, every `lambda>0`, and `0<alpha<=4501/5000=0.9002`, the certificate supplies the finite inequalities used by the [one-dimensional stabilization proof](one-dimensional-090.md). The solution is global, bounded and classical on the whole line, with `u0` bounded and uniformly continuous and `inf u0>0`. The conclusion is uniform exponential decay of `u-1` and `v-1` in `L-infinity` and `W^{1,infinity}`, respectively. The [one-dimensional contract](../docs/contract-1d.md) fixes the analytic implication and acceptance rules. External independent PDE review has status `pending`.

## Fixed witness

The [coefficient object](../certificates-1d/one-d-09002/coefficients.json) uses `S=986792803/10^9`, `P=205326423/10^9` and `K=957841059482133669/10^18`. Its eventual rectangle has

| Parameter | Exact value |
| --- | --- |
| a | 30148351/50000000 |
| V | 20880331/20000000 |
| M | 22906367/5000000 |
| delta | 1/100000 |

The square remainders and all three comparison margins are positive. Eleven continuous-domain polynomial conditions pass on 125 rational Bernstein rectangles, at maximum depth 10. An independent keyed-polynomial `Fraction` reconstruction checks the full cover, coefficients and receipt provenance. The earlier `one-d-090` certificate retains its original files.

## Reproduction

```sh
python -m checker_1d certificates-1d/one-d-09002 --output verification/kernel-research-20261015/one-d-09002-arithmetic.json
python verification/one-dimensional-20261015/independent_1d_receipt_review.py certificates-1d/one-d-09002 --stage . --repo . --report verification/kernel-research-20261015/one-d-09002-arithmetic.json --out verification/kernel-research-20261015/one-d-09002-review.json
```

The analytic mechanism remains the kernel square and joint entropy established in PRs #22–#23. This increment changes the fixed rational parameters and entropy coefficients.
