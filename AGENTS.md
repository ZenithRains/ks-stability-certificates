# Agent instructions

Read `docs/contract.md` before proposing or editing mathematical results.

- State the exact claim, parameter range, dimension, and initial-data class.
  Preserve hypotheses unless the change is explicit and justified. Keep
  different scopes on separate result tracks.
- Separate search from verification. Floating-point samples are candidate
  evidence; they do not prove inequalities on a continuous domain. Use fixed
  rational data for certificate acceptance.
- In a coefficient pull request, do not modify `checker/`,
  `docs/contract.md`, or CI. Propose infrastructure changes separately. Run
  `python -m checker` and report the actual outcome.
- Record machine-check status and PDE-review status separately. Do not infer a
  theorem from passing finite checks without auditing the analytic reduction.
  A self-written checker and agreement among agents are not independent
  mathematical review.
- Report gaps and failed candidates honestly. Keep useful counterexamples and
  proof repairs; an improvement need not raise the coefficient. Do not silently
  remove an inconvenient check or conceal an affected result.
- Keep private conversations, credentials, large search dumps, and optimizer
  state out of the repository. Record material AI assistance accurately.
- Preserve authorship and attribution. Do not choose a license, alter authors,
  publish unpublished work, or merge your own scientific claim without an
  explicit project-owner instruction covering that action.

Prefer a small, reviewable patch. Avoid process or tooling that does not improve
the mathematical evidence or its reproducibility.
