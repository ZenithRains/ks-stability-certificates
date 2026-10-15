# Radial refinement through alpha 0.84

For every $\lambda>0$ and $0<\alpha\le21/25=0.84$, the fixed witness proves the obligations of the [radial contract](../docs/contract-radial.md) in dimensions $1\le d\le3$. The solution is global, bounded and classical on $\mathbb R^d$, with $u_0\in BUC$ and $\inf u_0>0$. The resulting conclusion is uniform exponential decay of $u-1$ in $L^\infty$ and $v-1$ in $W^{1,\infty}$.

The new calibration has $\beta=4$ and a degree-sixteen rational polynomial. Its exact squared dual norm gives a capacity larger than $0.8970010555$, allowing the strict choice $K=8969/10000$. It uses the same exact factorial-moment formula as the earlier three-dimensional witness.

The eventual rectangle is

$$a=99101/250000,\qquad V=278763/250000,\qquad M=4168979/1000000.$$

The entropy witness passes eleven continuous-domain conditions on 199 rational Bernstein rectangles, maximum depth 13. A separate standard-library Fraction reconstruction checks the calibration, every strict comparison margin, all polynomials and the complete cover. The [coefficient object](../certificates-radial/d-le-3-084/coefficients.json) and [verification records](../verification/continuation-20261015/README.md) bind the source and contract bytes. External independent PDE review remains pending.

```sh
python -m checker_radial certificates-radial/d-le-3-084 --output verification/continuation-20261015/fresh-d3-084.json
python verification/kernel-research-20261015/review_radial_receipt.py certificates-radial/d-le-3-084 --repo . --report verification/continuation-20261015/d3-084-arithmetic.json --output verification/continuation-20261015/fresh-d3-084-review.json
```

The earlier 0.83 calibration and entropy retain their original files. This increment advances fixed coefficients under the established acceptance rules.
