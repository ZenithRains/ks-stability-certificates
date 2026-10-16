# Research roadmap

The target is uniform exponential stabilization for global bounded classical
solutions with bounded uniformly continuous whole-space initial density and
positive spatial infimum, throughout `0 < alpha = chi/mu < 1` and `lambda > 0`.
Current general-data certificates reach `1563/2000` in all dimensions,
`169/200` in dimensions one through three, `33/40` through dimension five, `81/100` through dimension seven, `403/500` through dimension nine, and `1141/1250` in dimension one using density-floor feedback, piecewise convex entropy,
positive nonlocal energy and the kernel-compatible signal square. Short-period, slow-variation and
oscillatory-perturbation results provide additional stabilization criteria
throughout `alpha < 1` under their stated data conditions.

## Established foundation

PR #1–#15 preserve the research sequence and original sources. The frozen
checker accepts exact certificates and exercises rejection controls. The
[2026-10-15 AI audit](reviews/pde-20261015.md), merged through PR #17, completes
the analytic rederivation and scope checks for those PRs and supplies the
quadratic-coercivity argument discussed in E001. External independent
mathematical review has status `pending`.

## Priority tasks

| Priority | Research task | Deliverable |
| --- | --- | --- |
| 1 | Review the analytic proof and checker interpretation independently | A commit-anchored review identifying the reviewer, assumptions, equations checked, shared tools and findings. |
| 2 | Advance the radial Bessel calibration and use positive density floors | A stronger signal comparison using the established positive density floor. |
| 3 | Advance the one-dimensional endpoint or close the full `alpha < 1` range | A density-floor constrained signal bound, a stronger positive-potential entropy, or finite-time contraction that controls density–signal correlations. |
| 4 | Sharpen entry thresholds and spatial-scale criteria | A proved improvement to a signal threshold, gradient threshold or period condition, with its initial-data class specified. |

Certificate contributions supply data against the frozen base. New mechanisms
introduce their mathematical contract and acceptance rules in a separate
proposal. Each earlier method retains its verification program.

The [exact mechanism ceilings](../counterexamples/joint-entropy-ceilings/README.md)
exclude endpoints at or above `0.79` on the frozen all-dimension line and `0.81`
on the frozen dimension-at-most-four line, for arbitrary convex density entropy
and arbitrary signal multiplier. Further gains beyond these values use a
stronger comparison rectangle or additional spatial/gradient information in
dissipation. The [positive-potential result](../theory/positive-potential-091.md)
uses the additional cubic reaction dissipation to reach 0.91 in dimension one. The [dimension-uniform sharpness proof](../theory/dimension-uniform-signal-sharpness.md) fixes the exact constant of a purely uniform pointwise signal bound; further all-dimensional progress uses trajectory information or a stronger dissipation mechanism.

## Start a contribution

Use the [proposal template](../.github/ISSUE_TEMPLATE/proposal.yml) for a
mechanism, the [proof-gap template](../.github/ISSUE_TEMPLATE/proof-gap.yml) for
a proposed correction, or the [counterexample template](../.github/ISSUE_TEMPLATE/counterexample.yml)
for an obstruction. State the claim, scope, key estimate and decisive next check.

Proof repairs add a current proof or correction linked to the archived
milestone and state the effect on existing results. Follow the
[contribution guide](contributing.md) and [review rubric](review-rubric.md).

The [static density-floor barrier](../theory/density-floor-capacity-barrier.md) fixes the all-floor limit near `0.95315084229844` for pointwise signal-capacity to scalar-density feedback. Spatial correlations, trajectory estimates and additional joint dissipation provide distinct directions beyond that mechanism. The [primary-source comparison](floor-piecewise-literature.md) attributes the established constructive tools and the model-specific formulas.

The [dimension-dependent positive-potential criterion](../theory/dimension-dependent-potential-criterion.md) provides an additional search cone. Its minimal form preserves the corrected one-dimensional multiplier derivative and adds the explicit trace penalty `sigma_D=2(D-1)/(3D)`. Convex entropies may have zero curvature away from equilibrium. The next coefficient task is a full-rectangle witness satisfying this criterion and a separately certified comparison rectangle.

The [continuous entropy framework](../theory/continuum-entropy-optimization.md) gives compact BV existence, strong value duality and finite atomic upper hierarchies. The [coupled resolvent theorem](../theory/continuum-regularization-gap.md) closes the regular-to-BV value gap. Determining the sharp coefficient limit requires assembling globally feasible contact branches and optimizing the comparison rectangle. Fixed regularity caps already admit convergent two-sided LP bounds.

The [contact equations](../theory/continuum-contact-equations.md) now provide real local branches with a three-halves power term and exact affine-tail boundary data. The [global obstacles](../theory/continuum-global-obstacles.md) constrain every feasible entropy. The next construction joins admissible branches, checks both full envelopes and enforces the normalization and signal shape conditions throughout the rectangle.

The [fixed optimization bounds](../theory/continuum-margin-bounds.md) bracket the regular optimum at `73/80` and sharply constrain the margin on the selected `183/200` rectangle. The [180-state exact certificate](../theory/positive-potential-0915-obstruction.md) now proves a zero optimum on the selected `183/200` rectangle. The regular-to-relaxed value relation is established. An alpha ceiling requires covering the admissible comparison constructions.

The [one-dimensional `1141/1250` record](../theory/piecewise-floor-09128.md) uses the established comparison and coefficient contract. The next coefficient search can combine sharper floor calibration with the global contact blocks and continuous optimum theory.

The [central-strip detachment block](../theory/continuum-contact-detachment.md) gives an explicit contact-to-detached continuation and a lower multiplier compatible with the adjoint constraint. The full extension question is now resolved on the shifted `0.913` and `0.915` rectangles: the first admits a strict global entropy, while the second forces every weak C1 entropy to have zero potential coefficient.

The [upper-signal envelope](../theory/continuum-upper-signal-envelope.md) fully characterizes homogeneous positive single-fiber elimination and strengthens the necessary signal bound with the axis obstacle. Further upper certificates can couple different signal fibers or use this nonhomogeneous information; finite scalar maxima admit exact rational root and value enclosures.

The [shifted positive-test comparison](../theory/shifted-floor-calibration.md) now supplies exact tighter rectangles at `0.913` and `0.915`. The next coefficient search can use these rectangles after establishing a separate coefficient acceptance interface. The current free-boundary task is to certify matching, the interior floor constraint and equality conditions; the exact shifted lower bound already holds for every accepted test.

The [mixed-correlation sign and absorption theorem](../theory/elliptic-mixed-correlation-absorption.md) identifies an entire correction family already represented by the unrestricted signal multiplier. New correlation directions can prioritize derivative information or a different integrand structure, with the universal sign test and pointwise absorption check applied before numerical optimization.

The [finite-piece completeness theorem](../theory/finite-piece-continuum-completeness.md) proves that unrestricted finite refinement reaches the full continuum supremum. Remaining representation questions concern the shape and attainment of an optimizer, quantitative partition complexity and the sharp coefficient boundary.

The [shifted global closure theorem](../theory/shifted-global-contact-obstruction.md) resolves positive-potential contact gluing at `183/200`: every weak global C1 entropy has zero potential coefficient and central flat curvature. The exact zero optimizer places its mass in a boundary layer. Global positive constructions can now focus on smaller coefficients and additional dissipation information.

The [combined static-comparison ceiling](../theory/static-comparison-entropy-ceiling.md) places the full floor-only signal-reaction, scalar-density-feedback and positive-potential-entropy pipeline below `183/200`. Improving the signal reaction capacity alone within these rules cannot cross this value. The same trial obstructs static barriers retaining the signal Laplacian for growth rates at least 9000. Trajectory-dependent bounds and additional joint spatial constraints are concrete next directions.

The [shifted positive certificates](../theory/shifted-positive-continuum-091295.md) establish the intermediate endpoints `0.9129` and `0.91295`. The subsequent [degree-twelve construction](../theory/shifted-positive-continuum-0913.md) settles positive feasibility on the specified `0.913` shifted rectangle. The method boundary is now in `(0.91301,0.914]`. Determining its sharp value requires matching lower constructions and continuous dual bounds inside this interval. A separately reviewed coefficient interface can connect these witnesses to the accepted PDE coefficient track.

The [strict `0.913` global entropy](../theory/shifted-positive-continuum-0913.md) completes the new-rectangle positivity task. The [global closure obstruction](../theory/shifted-global-contact-obstruction.md) completes the positive-potential gluing question at `0.915`. The remaining sharp-limit task is to identify the transition within `(0.91301,0.914]` and its optimizing contact geometry; further progress above the method ceiling requires additional trajectory or spatial constraints.

The [parameter-openness theorem](../theory/positive-margin-parameter-openness.md) identifies the finite strict-chain feasible set as `(0, alpha_*)` and supplies explicit transport losses. At the endpoint, determining whether the comparison chain remains strict separates comparison degeneration from zero entropy margin. The exact continuation example gives `alpha_* > 0.91300000001`.

The [refined ceiling](../theory/static-comparison-entropy-ceiling-0914.md) excludes `alpha >= 0.914` for raw-square initialization, floor-only static signal reaction bounds, scalar density feedback and the full entropy class. The contact-gluing obstruction extends throughout that range. Matching positive constructions and exact dual bounds within the remaining interval is the sharp-limit task.

The [strict `0.91301` global entropy](../theory/shifted-positive-continuum-091301.md) extends both the comparison rectangle and the complete positive entropy construction. The finite strict-chain method endpoint satisfies `0.91301 < alpha_* <= 0.914`. Its precise value and limiting contact geometry require a matching construction and obstruction inside this interval.

## Finite-time dynamics

The [Fourier recovery certificate](../theory/finite-time-fourier-recovery.md)
establishes a finite lifetime for the initial energy-growth episode of an
explicit positive periodic state and proves net contraction over a longer
window. The complete PDE error estimate controls all harmonics. The next
targets are parameter ranges approaching `alpha=1`, quantitative initial-data
neighborhoods, and estimates that cover an admissible family of trajectories.

The [near-one finite-time certificate](../theory/finite-time-recovery-near-one.md) now covers an explicit initial-data neighborhood uniformly for coefficients arbitrarily close to one. The [capacity dynamics](../theory/capacity-state-dynamics.md) identify a local exit mechanism driven by spatial redistribution. The [Jensen lifetime theorem](../theory/jensen-bad-state-lifetime.md) and [moment obstruction](../theory/mean-variance-generator-obstruction.md) identify the needed additional information: fixed density bounds, observables beyond the first two moments, and a cost for returns to growth. The immediate target is a uniform finite-window inequality on a specified persistent state class; [time-scale constraints](../theory/dynamic-lifetime-constraints.md) state its necessary parameter dependence.
