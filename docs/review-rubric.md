# Review rubric

Review the claim that the pull request actually makes. Report the first broken
link in the argument, with an equation, input, or reproducible example.

| Check | Evidence to inspect |
| --- | --- |
| Scope | Exact rational bound; dimension; all other parameters; initial-data class; added assumptions. Compare only within the same scope. |
| Analytic reduction | Each finite inequality is connected to a stated PDE estimate. Check signs, normalization, boundary or localization errors, strict margins, and limiting arguments. |
| Certificate | Fixed rational data, valid domains, complete subdivisions, and all contract conditions. No replacement of continuous-domain checks by samples. |
| Reproduction | The main branch's checker accepts the candidate data from a clean checkout. No optimizer state or uncommitted input is required. |
| Failure search | Test the weakest margin and limiting cases. Explain any counterexample, proof gap, or hypothesis that prevents the claimed conclusion. |

## Record two statuses

**Machine check:** `not run`, `pass`, or `fail`, together with the checker version,
candidate version, command, and outcome. This status covers only the conditions
implemented by that checker.

**PDE review:** `pending`, `gap found`, or `reviewed`, together with the reviewed
claim, reviewer, and review record. State whether the reviewer is a person or an
AI agent, and identify any shared tooling or assumptions material to the review.
An AI review alone must not be labeled independent mathematical review.

A merged file or passing CI does not automatically change PDE review status.
If a gap is found, state which claims are affected before recording a new best
bound. A repaired argument must be reviewed against the same stated scope.

Infrastructure reviews additionally explain changed acceptance rules and rerun
existing certificates. A candidate cannot be accepted by weakening its checker
inside the same coefficient pull request.
