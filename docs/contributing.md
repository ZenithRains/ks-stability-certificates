# Contributing

Contributions improve coefficients, simplify or repair proofs, establish
counterexamples, extend initial-data classes and introduce new mechanisms.
Each contribution states a mathematical claim and provides inspectable evidence.

Start with the [mathematical contract](contract.md). Compare results with the
same dimension, parameter range, initial-data class and assumptions. Maintain
the all-dimension and dimension-at-most-four tracks. State the additional
hypotheses for slow variation, short periods and other data conditions.

## Coefficient pull requests

Include the exact rational endpoint, candidate certificate data and the
analytic argument connecting the checked conditions to the PDE conclusion.
The current data sets are `certificates/all-d-0781/` and
`certificates/d-le-4-0805/`; each contains `coefficients.json` and
`subdivision.json`. Identify every changed hypothesis.

Run from the repository root:

```sh
python -m checker
```

Record the command, candidate and checker versions, and outcome. Search and
sampling propose witnesses; exact continuous-domain checks accept them.
Coefficient PRs contain certificate data and the corresponding proof.
Changes to `checker/`, `docs/contract.md` and CI form a separate infrastructure
PR. CI evaluates candidate data with the base branch's frozen checker.

## Proofs and counterexamples

For a proof repair, identify the lemma or equation, give the replacement and
state its effect on existing claims. For a counterexample, state the refuted
claim, hypotheses, construction and reproducible sign calculation or proof.
Label numerical exploration and proved statements by their evidence type.

Commit mathematical statements, reproducible code, fixed witnesses and
meaningful failure mechanisms. Keep working conversations, credentials,
optimizer checkpoints and bulk search logs in the private working environment.

## Review and attribution

Use the [review rubric](review-rubric.md) and PR template. Record machine
verification and analytic review with their respective scopes and evidence.
Label AI audits with the AI reviewer and shared tools. Document reviewer
independence when assigning independent mathematical review.

Record material AI assistance and the checks performed. Preserve source
attribution. Project owners determine authorship, licensing and publication
decisions. Repository citation metadata is in [CITATION.cff](../CITATION.cff).
