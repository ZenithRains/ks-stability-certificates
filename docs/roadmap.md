# Next research and review

The project target is uniform exponential stabilization for global bounded
classical solutions with bounded uniformly continuous whole-space initial
density and positive spatial infimum, throughout `0 < alpha = chi/mu < 1`
and `lambda > 0`.
Current general-data certificates reach `781/1000` in all dimensions and
`161/200` in dimensions one through four. Results for short periods, slow
variation and oscillatory perturbations retain their own extra assumptions.

## Completed foundation

PR #1–#15 preserve the research sequence and original source bytes. The frozen
checker and its rejection controls are established. The
[2026-10-15 AI audit](reviews/pde-20261015.md), merged through PR #17,
rederives the analytic bridge and checks each historical increment. It found no
blocking gap within the stated scopes and clarified the role of E001. This is
a disclosed AI review; external independent mathematical review remains pending.

## Priority tasks

| Priority | Question | Useful contribution |
| --- | --- | --- |
| 1 | Does an independent reader reproduce the analytic proof and checker interpretation? | A review anchored to a commit, identifying the reviewer, assumptions, equations checked and any first broken link. |
| 2 | Can a stronger coefficient be certified under the same general-data contract? | A new exact rational witness accepted by the base checker, with the unchanged hypothesis track. A simpler witness at the same endpoint is also useful. |
| 3 | What mechanism closes the remaining general-data range up to `alpha < 1`? | A coercive estimate or finite-time contraction that controls the density–signal correlations or nonlinear frequency-transfer remainder lost in the current closures. |
| 4 | Can the entry and scale assumptions be weakened quantitatively? | A proved improvement to a signal-entry threshold, gradient threshold or period condition, with its restricted-data scope explicit. |

New certificate improvements supply data against the frozen base. A new
mechanism requiring a different contract first needs a separate mathematical
and infrastructure proposal. Earlier methods retain their own checks.

## How to start

Use the [proposal template](../.github/ISSUE_TEMPLATE/proposal.yml) for a new
mechanism, the [proof-gap template](../.github/ISSUE_TEMPLATE/proof-gap.yml) for
a suspected failure, or the [counterexample template](../.github/ISSUE_TEMPLATE/counterexample.yml)
for an obstruction. Name the precise statement and scope, then give the next
calculation or proof that would decide the proposal.

For proof repairs, preserve the archived milestone and add a new current proof
or correction with the effect on existing results explained. Read the
[contribution guide](contributing.md) and [review rubric](review-rubric.md).
