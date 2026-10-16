# AI independent review of the shifted-rectangle contact obstruction

The [fixed-rectangle theorem](../../theory/shifted-global-contact-obstruction.md)
has passed a separate AI mathematical and exact-arithmetic review. The
reviewer reconstructed the dual by substituting anchored density hinges
and signal steps directly into the original joint expression, using an
implementation that imports no project checker or optimizer.

The reviewed coefficient is `alpha=183/200`. Its comparison coordinates
match the merged shifted-floor descriptor exactly. The reviewed
[197-state certificate](../../verification/continuum-20261016/shifted-contact/dual.json)
has SHA256
`3365289f79bb13b578e28967f097698509f2b0484b420dd3caf1573462836a0a`.

The review accepts the following claims:

- The normalized regular, absolutely continuous and completed BV optima
  equal zero on the stated shifted rectangle. The exact dual checks both
  one-sided traces of every curvature kernel.
- All 182 interior density-kernel intervals are strictly negative away
  from their endpoints. Complementarity and the non-atomic curvature of
  a C1 convex entropy force a flat interval crossing equilibrium.
- Two joint inequalities at densities `3/4` and `9/8`, with signal
  `99/100`, force the positive-potential coefficient `c` to vanish.
- The upper signal fiber extends the zero density entropy to its lower
  characteristic point. Two-sided density tests force the multiplier to
  vanish, and a compact-interval Gronwall argument extends the flat region
  to the upper characteristic point.
- The upper-boundary quadratic entropy and the lower-boundary
  power-eleven entropy are globally feasible, have curvature mass one,
  and attain zero within the regular function class.
- Support containment preserves the positive-margin obstruction on
  containing rectangles. The coefficient-descent identity extends that
  obstruction to `183/200<=alpha<1` under the same containment condition.

The [hash-bound review](../../verification/continuum-20261016/shifted-contact/independent-review.json)
records the canonical sources and replay results. The
[reproduction instructions](../../verification/continuum-20261016/shifted-contact/README.md)
include the frozen continuum checks, the independent hinge reconstruction,
and the independent contact-closure calculation.

This review concerns the algebraic entropy criterion and the complete
global closure argument. The C1 hypothesis is used when excluding
curvature atoms from the flat-region classification; the zero upper bound
also covers the completed BV class. External independent PDE review remains
pending.
