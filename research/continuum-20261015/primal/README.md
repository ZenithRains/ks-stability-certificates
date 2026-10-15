# Fixed primal bounds for the continuous entropy problem

For alpha=73/80 on the fixed one-dimensional floor rectangle, normalize

`N = integral hsecond + integral (Gprime - c*alpha*r) + c = 1`.

The fixed data give strictly positive curvature and modified-derivative margins and an exact lower bound for the minimum normalized joint dissipation over the entire rectangle. Every density/signal interval product is covered; equilibrium products retain every directional quadratic limit.

| Curvature representation | Density / signal segments | Exact lower margin | Joint checks | Complete-cover leaves |
| --- | ---: | ---: | ---: | ---: |
| Degree1, mesh2 | 38 / 28 | 0.0000152029 | 1068 | 3599 |
| Degree1, mesh4 | 76 / 56 | 0.0000595277 | 4260 | 5923 |
| Degree4, original mesh | 19 / 14 | 0.0000540468 | 270 | 1395 |

The degree4 witness also appears in the frozen canonical checker as [`one-d-09125-mass`](../../../certificates-piecewise-1d/one-d-09125-mass/coefficients.json), after exact rescaling to its mean one-sided curvature normalization. The alpha endpoint remains 73/80.

`summary.json` records exact data hashes, normalization, cover counts, and finite-space numerical upper estimates. The latter concern sampled constraints within the specified finite cone. They provide no upper certificate for arbitrary continuous entropies. The refinements exhibit substantial objective changes; they establish fixed lower bounds and preserve convergence as a separate question.

From the repository root, regenerate each complete exact receipt with the standard library:

```sh
python research/continuum-20261015/primal/exact_primal.py research/continuum-20261015/primal/one-d-09125-p1-mesh2.json --repo . --output fresh-mesh2.json
python research/continuum-20261015/primal/exact_primal.py research/continuum-20261015/primal/one-d-09125-p1-mesh4.json --repo . --output fresh-mesh4.json
python research/continuum-20261015/primal/exact_primal.py research/continuum-20261015/primal/one-d-09125-p4-mass1.json --repo . --output fresh-p4-mass1.json
python -m checker_piecewise_1d certificates-piecewise-1d/one-d-09125-mass --output fresh-canonical-p4.json
```

The exact replay reconstructs all polynomial integrals, checks the global mass equals one, and generates complete rational Bernstein covers. Its receipts bind the fixed data, replay source, and Fraction primitives. The numerical provenance hash in each data object records search history and supplies no acceptance premise.
