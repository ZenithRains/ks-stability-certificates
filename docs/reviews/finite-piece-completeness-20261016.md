# Independent AI review of finite-piece completeness

Review date: 2026-10-16. Reviewer: a separate Codex research agent. This is an independent AI proof review. The reviewed [theorem](../../theory/finite-piece-continuum-completeness.md) concerns the fixed-rectangle coefficient optimization problem. The [machine-readable review](../../verification/continuum-20261016/finite-piece/independent-review.json) binds its canonical source hashes.

The finite-piece realization theorem is accepted after proof-level review.
Every positive normalized regular margin on the fixed rectangle can be
approximated, with arbitrarily small margin loss, by a normalized entropy
with piecewise constant density curvature and piecewise affine corrected
signal derivative. Strict shape floors and rational coefficients are
available as stated.

The main issue is the quadratic weight vanishing at equilibrium. The proof
resolves it through a common logarithmic Cesaro average of all four
one-sided primitive slopes. A single convergent subsequence supplies
slopes satisfying the quadratic joint inequality in every quadrant.
Fixed logarithmic translations have vanishing Cesaro error, so unequal
density and signal scales retain compatible slopes.

The slow logarithmic patch preserves shape because its derivative costs
at most the cutoff speed times the Lipschitz constants. The additional
signal error `c*alpha*radius` is explicitly included. The mismatch between
the two coordinate cutoffs is multiplied by the smaller coordinate;
`x*log(1/x)` bounds it uniformly relative to the quadratic weight.
The outer-region estimate includes the constant shift in the integrated
entropy after its derivative has been patched. Thus the estimates cover
both mixed-scale regions and the full exterior region.

After this patch, exact one-sided linear primitives near equilibrium can
be preserved during finite interpolation. All remaining approximation
errors occur where the quadratic weight has a positive lower bound.
Monotone secant slopes preserve the strict shape floors. The endpoint
primitive formula preserves normalization exactly. Rationalization then
uses the independently checked uniform relative-weight bound for changes
in curvature, corrected multiplier derivative, and potential coefficient.

The displayed joint/leading decomposition and unequal-cutoff identity were
expanded independently during the mathematical review. The accompanying
standard-library formal polynomial replay was rerun and matches its stored
receipt exactly. Its algebra checks support the analytic argument; the
logarithmic limit and approximation estimates are justified by the proof.

Combined with the previously established regularization equality, the
result identifies the finite-piece, regular, absolutely continuous, and
completed BV supremal values. Finite partition size remains unrestricted.
This theorem establishes the function-class approximation result and
introduces no new PDE coefficient acceptance rule.

The machine-readable companion binds the reviewed manuscript, formal
identity script, and receipt hashes.
