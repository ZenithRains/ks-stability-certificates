# Radial Bessel calibration certificates

## Result and scope

For every growth rate $\lambda>0$, the fixed witnesses supply uniform exponential stabilization in the following ranges:

| Dimensions | Exact endpoint $\alpha_0$ | Signal lower coefficient $K$ | Bernstein leaves | Maximum depth |
| --- | --- | --- | --- | --- |
| $1\le d\le3$ | $83/100=0.83$ | $877/1000$ | 223 | 13 |
| $1\le d\le4$ | $409/500=0.818$ | $861/1000$ | 241 | 13 |

Each row covers $0<\alpha\le\alpha_0$, global bounded classical solutions on $\mathbb R^d$, $u_0\in BUC(\mathbb R^d)$ and $\inf u_0>0$. The conclusion is

$$\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}\le Ce^{-\omega t},\qquad t\ge1.$$

The [radial contract](../docs/contract-radial.md) contains the analytic implication and acceptance rules. The [AI analytic review](../docs/reviews/radial-calibration-20261015.md) rederives the identities and boundaries. External independent PDE review has status `pending`.

## Kernel-matched point evaluation

Rotation averaging about a point turns the signal energy into

$$\mathcal Q_\alpha(x)\ge(1-\alpha/2)v(x)^2+\int_0^\infty w_d(f''{}^2+D_df'{}^2+(\alpha/2)f^2)\,dr.$$

An explicit dual calibration represents $f(0)$ by the same three derivatives. Weighted Cauchy–Schwarz supplies $\mathcal Q_\alpha\ge Kv^2$. In dimension three, a degree-eight exponential–polynomial calibration reduces its squared dual norm to exact factorial moments. In dimension four, an elementary Bessel-kernel subsolution has an explicit positive polynomial square decomposition; exact outward quadrature bounds the full scalar integral and its infinite tail.

The three-dimensional calibration has $\beta=9/5$ and the fixed rational vector in [the coefficient object](../certificates-radial/d-le-3-083/coefficients.json). Its certified capacity exceeds $0.8770524$, allowing the strict choice $K=877/1000$.

The four-dimensional calibration uses $\beta=99/50$, $b=-1377/1000$, $c=-1121/1000$. Its 131072 exact cells cover $[0,16]$, and a positive polynomial exponential bound covers $[16,\infty)$. The complete integral satisfies

$$J\le\frac{148128633152263224977783}{40000000000000000000000}<\frac{100}{27},$$

which gives $K=861/1000$.

## Eventual rectangles and entropy

| Track | $a$ | $V$ | $M$ |
| --- | --- | --- | --- |
| $d\le3$ | 63029/200000 | 1140351/1000000 | 1085951/250000 |
| $d\le4$ | 137153/500000 | 1161541/1000000 | 532717/125000 |

Every row passes the strict signal, lower-density and upper-density comparisons. Its fixed piecewise-polynomial entropy and signal multiplier have $h''\ge10^{-6}$, $G'\ge10^{-6}$ and joint dissipation margin $\delta=10^{-5}$. The exact checker proves eleven conditions over the entire rectangle. Separate standard-library `Fraction` reconstructions check all cover leaves and calibration bounds.

## Reproduction

```sh
python -m checker_radial --output verification/kernel-research-20261015/fresh-radial.json
```

The [verification directory](../verification/kernel-research-20261015/README.md) gives the separate moment, integral and full-cover review commands. The earlier dimension-four trace witness and one-dimensional kernel-square witnesses retain their original bytes. These radial calibrations form a new comparison mechanism under a separately established contract.
