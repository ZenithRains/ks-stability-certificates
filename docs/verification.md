# Verification

`python -m checker` reconstructs and accepts fixed rational witnesses under
`ks-joint-entropy-v1`. Candidate inputs are JSON data. The
[search interface](../search/README.md) describes how to propose a witness.

## Accepted conditions

The checker validates input types, rational syntax, dimensions, normalization,
uniform convexity, multiplier monotonicity, joint dissipation on the entire
comparison rectangle, exact square identities and strict comparison margins.
It verifies the algebra extending an endpoint to every smaller positive alpha.
Rational Bernstein subdivision reconstructs the complete continuous-domain cover.

The current acceptance entry point is `python -m checker`. Historical
verification programs remain in the source archive for reproduction. Rejection
and coverage controls run in the test suite, including under `python -O`.

## Trusted-base evaluation

A coefficient PR uses the base commit's checker, dependency versions and
contract to evaluate candidate certificate data. CI checks out base and
candidate separately, executes the trusted base code and records both commit
identities. Checker, contract and workflow changes receive a separate
infrastructure review before subsequent coefficient evaluation.

PR #15 established the initial checker; its first main-branch self-check is
recorded in [the PR history](pr-chain.md). Owners configure protected branches
and workflows for enforceable merge gates. A rerun at a specified commit
provides reproducible acceptance evidence for that snapshot.

## Reports and analytic reviews

Each arithmetic report binds coefficient bytes, checker sources, contract hash,
scope and checked conditions. Preserve successful receipts with the result
record and recompute the cover for each candidate. Historical subdivision files
serve as reproduction receipts.

The analytic review establishes the PDE identities, integration by parts,
regularity, comparisons, localization and limiting arguments. Use the
[review rubric](review-rubric.md) to record the reviewer and claim examined.
Independent implementations, mutation tests, AI audits and independent
mathematical reviews each carry their own evidence and reviewer identity.

The [2026-10-15 AI audit](reviews/pde-20261015.md) completes the analytic
rederivation of PR #1–#15. Its
[replay receipts](../verification/ai-pde-review-20261015/replays.json) and
[differential-identity checks](../verification/ai-pde-review-20261015/differential-identities.json)
record the supporting calculations. External independent mathematical review
has status `pending` in the result registry.
