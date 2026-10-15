# Verification scope

`python -m checker` reconstructs and accepts finite rational witnesses under
`ks-joint-entropy-v1`. It does not search for coefficients. Its input files are
data; candidate Python is never executed.

The checker validates input types, rational syntax, dimensions, normalization,
uniform convexity and monotonicity margins, joint dissipation over the full
rectangle, exact square identities, and strict comparison bounds. Bernstein
subdivision is recomputed with rational arithmetic. It also checks the algebra
behind the extension from an endpoint to every smaller positive alpha.

The archived original checker is kept for provenance. It uses Python `assert`
and writes certificates alongside its input, so it is not the repository's
acceptance entry point. The new checker must fail correctly under `python -O`.
Tests include malformed inputs and mathematically invalid witnesses.

## Trust and pull requests

For a coefficient PR, use the **base commit's** checker, dependency versions,
and contract to inspect the PR's certificate data. The workflow checks out the
base and candidate separately; it runs only trusted code for this acceptance
job. It records exact source and candidate hashes. A candidate cannot redefine
its own success condition.

The first bootstrap PR has no pre-existing checker on the base branch. Its
workflow explicitly refuses to claim trusted-base acceptance. A maintainer must
review that infrastructure, and the full suite can run after the bootstrap is
merged. Checker/contract/CI changes require their own infrastructure PR and a
review of the changed rules. Keep candidate arithmetic improvements separate.

A repository workflow is itself editable. For enforceable merge gates the
owner must protect the trusted branch and workflow, or independently rerun a
known commit. Merely adding a YAML file does not create branch protection.
No branch protections are claimed to have been configured by this project.

## What a report means

An arithmetic report binds the coefficient bytes and checker sources to the
conditions it checked. Preserve successful receipts with the result record.
A report is supporting evidence; recomputation is authoritative. Historic
subdivision leaves and their stored lower bounds are not accepted on trust.

Arithmetic acceptance does not verify all integration-by-parts arguments,
regularity assumptions, or localization limits. Those require review of the
source proof and errata. Read [the review rubric](review-rubric.md).

Independent implementation, mutation tests, AI critique, and human mathematical
review are distinct forms of evidence. Report each accurately.

The [2026-10-15 AI PDE audit](reviews/pde-20261015.md) records a fresh derivation
for PR #1–#15, including localization and the restricted-data arguments. Its
[replay receipts](../verification/ai-pde-review-20261015/replays.json) and
[additional differential-identity checks](../verification/ai-pde-review-20261015/differential-identities.json)
are supporting evidence. It does not promote the independent-review state or
alter the frozen checker and contract.
