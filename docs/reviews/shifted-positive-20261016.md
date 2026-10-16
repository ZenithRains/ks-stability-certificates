# Independent AI review of positive margins on shifted comparison rectangles

The fixed research witnesses at `alpha=9129/10000` and
`alpha=18259/20000` are accepted as positive-margin solutions of the
continuous entropy problem on their stated exact rectangles.

| Alpha | Normalized margin | Joint checks | Exact cover leaves | Maximum depth |
|---|---:|---:|---:|---:|
| `9129/10000` | `70001/10000000000` | 270 | 1025 | 12 |
| `18259/20000` | `21113/10000000000` | 270 | 1138 | 12 |

Both witnesses have 19 density intervals and 14 signal intervals, with
degree-eight Bernstein representations of their shape densities. Every
control coefficient is strictly positive, the potential coefficient is
nonnegative, the primitives have their required anchors and continuity,
and the exact global curvature mass equals one.

The companion 461-state dual at `alpha=913/1000` was also replayed with
the frozen independent midpoint active-set verifier. All 434 density
intervals, 130 signal intervals, and the potential coefficient satisfy
the claimed full-function upper bound
`34788681133/200000000000000`. Its support and rectangle match the merged
shifted-floor descriptor exactly. This positive upper bound leaves the
sign of that rectangle's optimum open.

## Independent reconstruction and coverage

The independent verifier constructs the Bernstein shape polynomials by
direct products of their basis factors, integrates the pieces from the
equilibrium anchor, and forms the complete joint expression by generic
polynomial multiplication. It imports no search code or proposal recipe.
It checks strict knot order, exact rectangle endpoints, segment and row
counts, degree, anchors, positivity, normalization, and agreement with the
associated comparison descriptor.

Near equilibrium, the verifier independently substitutes the two triangular
coordinates and divides out the common radial square. All remaining
rectangles use their exact affine coordinates. The archived Fraction
Bernstein primitives then reconstruct every reported subdivision leaf and
its lower bound. Closed leaves have disjoint interiors and total area one,
which verifies full coverage including boundaries. Every reported bound
and depth agrees exactly with the independent reconstruction.

The original research replay also passes 12 rejection controls covering
missing segments, incorrect endpoints, invalid knot order, altered row
degree, nonfinite coefficients, and invalid shape or parameter signs.
These controls address the structural validation gap identified during the
initial review of the research replay.

## Comparison inputs and claim

For each witness, the merged shifted-floor replay was rerun on its rational
descriptor. All seven feedback stages, the terminal comparison rectangle,
the smaller-alpha compatibility condition, and ten rejection controls
passed. The positive entropy and comparison descriptor coordinates agree
exactly.

This review establishes fixed-rectangle continuous entropy feasibility and
the accompanying research comparison inputs. The frozen general-data
coefficient acceptance rule retains its own schema and review process.
External independent review of the PDE framework remains pending.

The [verification package](../../verification/continuum-20261016/shifted-positive/README.md)
contains the fixed data, primary replay, independent direct-J verifier,
comparison descriptors, and source-bound receipts. The
[review manifest](../../verification/continuum-20261016/shifted-positive/independent-review.json)
binds the final canonical files and this review.
