# Contributing

Contributions may improve a coefficient, repair a proof, rule out a candidate, or
introduce a new mechanism. A useful pull request need not increase a coefficient.

Start with the [mathematical contract](contract.md). Compare results only when
their dimension, parameter range, initial-data class, and assumptions agree.
Keep all-dimension and dimension-at-most-four bounds on separate tracks. Results
for slow variation, short periods, or other restricted data classes belong in
their own statements.

## Coefficient pull requests

Include the exact rational coefficient, the changed certificate data, and the
proof explaining why the certificate conditions imply the stated theorem. The
current data sets are `certificates/all-d-0781/` and
`certificates/d-le-4-0805/`; each contains `coefficients.json` and
`subdivision.json`. Describe any changed hypothesis explicitly.

Run from the repository root:

```sh
python -m checker
```

Record the command and outcome. Sampling and optimization can find candidates;
acceptance requires the exact checks specified by the contract. A coefficient
pull request must not change `checker/`, `docs/contract.md`, or the CI workflow.
Propose those changes in a separate infrastructure pull request. CI evaluates
candidate data using the main branch's checker.

## Proof changes and counterexamples

For a proof change, state the affected lemma or equation, its replacement, and
the effect on existing claims. For a counterexample, state the claim it defeats
and give the construction, hypotheses, and a reproducible calculation or proof.
Separate a proved counterexample from numerical evidence for one.

Keep mathematical statements and meaningful failure mechanisms. Do not commit
private conversations, optimizer checkpoints, credentials, or bulk search logs.

## Review and attribution

Use the [review rubric](review-rubric.md) and the pull request template. Record
machine verification and PDE proof review separately; a passing checker does
not establish the analytic reduction. Review of a newly written checker and
agreement among AI agents do not constitute independent mathematical review.

Describe material AI assistance and the checks actually performed. Preserve
existing authorship and attribution. Changes to authorship, licensing, or
publication status require an explicit decision by the project owners.
