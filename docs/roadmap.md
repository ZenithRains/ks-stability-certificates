# Research roadmap

The target is uniform exponential stabilization for global bounded classical
solutions with bounded uniformly continuous whole-space initial density and
positive spatial infimum, throughout `0 < alpha = chi/mu < 1` and `lambda > 0`.
Current general-data certificates reach `781/1000` in all dimensions and
`161/200` in dimensions one through four. Short-period, slow-variation and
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
| 2 | Improve the general-data coefficient or simplify its witness | A fixed rational witness accepted by the base checker under the same hypothesis track. |
| 3 | Close the general-data range throughout `alpha < 1` | A coercive estimate or finite-time contraction controlling density–signal correlations or the nonlinear frequency-transfer remainder. |
| 4 | Sharpen entry thresholds and spatial-scale criteria | A proved improvement to a signal threshold, gradient threshold or period condition, with its initial-data class specified. |

Certificate contributions supply data against the frozen base. New mechanisms
introduce their mathematical contract and acceptance rules in a separate
proposal. Each earlier method retains its verification program.

## Start a contribution

Use the [proposal template](../.github/ISSUE_TEMPLATE/proposal.yml) for a
mechanism, the [proof-gap template](../.github/ISSUE_TEMPLATE/proof-gap.yml) for
a proposed correction, or the [counterexample template](../.github/ISSUE_TEMPLATE/counterexample.yml)
for an obstruction. State the claim, scope, key estimate and decisive next check.

Proof repairs add a current proof or correction linked to the archived
milestone and state the effect on existing results. Follow the
[contribution guide](contributing.md) and [review rubric](review-rubric.md).
