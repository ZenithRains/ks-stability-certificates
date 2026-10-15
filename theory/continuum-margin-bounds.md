# Exact bounds for continuous entropy optimization

This record studies the one-dimensional positive-potential entropy criterion on fixed comparison rectangles. The [continuous framework](continuum-entropy-optimization.md) defines the normalized regular optimum `P_reg`, completed BV optimum and dual kernels. The [contact equations](continuum-contact-equations.md) and [global obstacles](continuum-global-obstacles.md) describe necessary analytic structure.

Write `k=h''`, `m=G'-c*alpha*r`. All bounds use

$$\int_a^M k+\int_a^V m+c=1,\qquad J\ge\delta\bigl((s-1)^2+(r-1)^2\bigr).$$

## Certified regular lower bounds

At `alpha=73/80`, use the established density-floor rectangle

$$a=2688938413/5000000000,\quad V=10443217281/10000000000,\quad M=14550535443/2500000000.$$

| Curvature representation | Density/signal segments | Exact normalized lower bound | Complete joint checks / leaves |
| --- | --- | --- | --- |
| Piecewise affine, mesh 2 | 38 / 28 | `152029/10000000000` | 1068 / 3599 |
| Degree four, original mesh | 19 / 14 | `135117/2500000000` | 270 / 1395 |
| Piecewise affine, mesh 4 | 76 / 56 | `595277/10000000000` | 4260 / 5923 |

The [fixed Bernstein data](../research/continuum-20261015/primal/README.md) have strictly positive curvature and modified multiplier derivative. The exact research replay reconstructs the anchored primitives and checks every cell, using the equilibrium triangular charts and complete rational Bernstein covers. A separate Fraction reconstruction independently verifies each cover and mass.

The degree-four witness also has a [Legendre representation](../certificates-piecewise-1d/one-d-09125-mass/) under the established piecewise contract. Its 303 conditions pass on 898 leaves. Rescaling to mean-curvature normalization preserves its research margin divided by its global mass. The finer meshes are research bounds under their separately recorded replay interface.

## Continuous-function upper bounds

Every row below is an exact dual bound for all regular convex entropies and admissible multipliers on its stated rectangle. The rational support weights sum exactly to one after `W` normalization. One replay uses an event sweep; the independent implementation enumerates midpoint active sets and all one-sided endpoints.

| `alpha` | `a` | `V` | `M` | Exact upper bound | Support |
| --- | --- | --- | --- | --- | --- |
| `73/80` | `2688938413/5000000000` | `10443217281/10000000000` | `14550535443/2500000000` | `346185406203/1000000000000000` | 313 |
| `913/1000` | `106810687/200000000` | `5222000823/5000000000` | `58897610887/10000000000` | `345618750407/1000000000000000` | 231 |
| `1827/2000` | `5302897779/10000000000` | `5222386061/5000000000` | `2980232883/500000000` | `49193227951/250000000000000` | 313 |
| `457/500` | `5264838527/10000000000` | `2611385087/2500000000` | `12064971151/2000000000` | `63450670147/500000000000000` | 313 |
| `183/200` | `5187367273/10000000000` | `5223537581/5000000000` | `30903287963/5000000000` | `4927/200000000000000` | 210 |

All exact parameters are in [the fixed dual artifacts](../research/continuum-20261015/dual/). The resulting bracket on the established `73/80` rectangle is

$$\boxed{\;0.0000595277\le P_{\rm reg}\le0.000346185406203.\;}$$

At `183/200`, the stated rectangle gives `0<=P_reg<=2.4635e-11`. Every upper in the table is positive. A zero upper would exclude strict dissipation on that fixed rectangle. The unrestricted normalized optimum is at least zero, as shown by a lower-endpoint multiplier boundary layer. The coefficient limit additionally requires optimizing the admissible comparison rectangles and relating regular optimizers to the completed relaxation.

## Reproduction and scope

The [verification guide](../verification/continuum-20261015/README.md) lists commands, fixed receipts and separate AI reviews. Floating optimization produced the fixed proposals; all displayed bounds follow from rational arithmetic. The dimension-one coefficient record remains `73/80`, for every positive growth rate and the global bounded classical whole-space solution class with positive-infimum BUC initial density. External independent PDE review is pending.
