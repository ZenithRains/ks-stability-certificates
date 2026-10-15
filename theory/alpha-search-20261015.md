# Joint-entropy bounds: 15 October 2026

For every growth rate $\lambda>0$, the joint-entropy argument gives uniform exponential stabilization for

| Dimensions | Endpoint $\alpha_0$ | Damping condition |
| --- | --- | --- |
| Every integer $d\ge1$ | $1563/2000=0.7815$ | $\mu\ge2000\chi/1563$ |
| $1\le d\le4$ | $403/500=0.806$ | $\mu\ge500\chi/403$ |

The solution is a global bounded classical solution on $\mathbb R^d$, with $u_0\in BUC(\mathbb R^d)$ and $\inf u_0>0$. The conclusion is

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}\le C e^{-\omega t},\qquad t\ge1.
$$

The constants $C,\omega>0$ may depend on the dimension, parameters and initial density. The witness at $\alpha_0$ covers every $0<\alpha\le\alpha_0$.

## Fixed witnesses

| Parameter | All dimensions | Dimensions 1–4 |
| --- | --- | --- |
| $a$ | $171639/1000000$ | $11829/50000$ |
| $V$ | $1231609/1000000$ | $1183759/1000000$ |
| $M$ | $158511/40000$ | $834349/200000$ |
| Joint margin $\delta$ | $1/10000$ | $1/100000$ |
| Convexity and multiplier derivative margins | $1/1000000$ | $1/1000000$ |
| Continuous-domain checks | 11 | 11 |
| Complete-cover rectangles | 190 | 202 |
| Maximum subdivision depth | 12 | 13 |

The integer Legendre coefficients are fixed in [the all-dimension witness](../certificates/all-d-07815/coefficients.json) and [the dimension-at-most-four witness](../certificates/d-le-4-0806/coefficients.json). The [arithmetic receipt](../verification/alpha-search-20261015/arithmetic.json) binds those coefficient bytes to the checker and contract.

## Proof

Use the signal square and eventual-rectangle argument in [the source proof](refined_stabilization.tex), with the new parameters above and $\eta=0$ or $1/4$. Exact rational square comparisons establish

$$
\kappa>1/V,\qquad
\kappa>\frac{\alpha_0}{1-(1-\alpha_0)a},\qquad
M>\frac{1-\alpha_0a}{1-\alpha_0}.
$$

Thus the solution eventually lies in $[a,M]\times[a,V]$. The [frozen contract](../docs/contract.md) reconstructs both branches of $h$ and the multiplier $G$, and establishes $h''\ge10^{-6}$, $G'\ge10^{-6}$ and

$$
R(s)-[\alpha_0H(s)+G(r)](s-r)
\ge\delta[(s-1)^2+(r-1)^2]
$$

throughout that rectangle. Exact Bernstein subdivision proves all eleven polynomial inequalities. The uniform convexity and joint margin yield the weighted entropy estimate, uniformly over its translation center. The regularity and Bessel-resolvent estimates then give the stated uniform exponential rate.

For $\theta=\alpha/\alpha_0$, set $G_\alpha=\theta G$. The signal square is affine in $\alpha$, and

$$
R-[\alpha H+G_\alpha](s-r)
=(1-\theta)R+\theta\{R-[\alpha_0H+G](s-r)\}.
$$

Convexity gives $R\ge0$, so the same argument covers all smaller positive parameters.

## Search and review

The search uses integrated Legendre representations of $h''$ and $G'$, linear programming, real critical-point cuts and dense triangle separation. Fixed integer rounding enforces the two normalization identities exactly. Adding $(r-1)/1000$ to the multiplier supplies a strict derivative margin; its normalized joint cost is at most $(\sqrt2-1)/2000$.

The [search and AI review record](../docs/reviews/alpha-search-20261015.md) records the candidate history, independent rational reconstruction and proof scope. Arithmetic status is `algebra-certified`. External independent mathematical review has status `pending`.

Reproduce the accepted arithmetic from the repository root:

```sh
python -m checker certificates/all-d-07815 certificates/d-le-4-0806 --output verification/alpha-search-20261015/fresh.json
```
