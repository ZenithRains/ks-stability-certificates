# Initial checker and merge record

PR #1 records the known small-growth literature starting point. PR #1–#15
were merged into `main` in order on 2026-10-15 by instruction of the owner.
See [the PR history](pr-chain.md) and `verification/merged-prs-v0.1.0.json`.

PR #15 introduced the first consolidated checker. Its pre-merge trusted-base
workflow stopped because the base had no checker. The subsequent main-branch
[self-check](https://github.com/ZenithRains/ks-stability-certificates/actions/runs/38696438151) passed. This bootstrap outcome remains
distinct from a trusted-base review of a later candidate and from independent
review of the analytic PDE proof.

Future coefficient PRs retain the established core and run against their base
checker. Infrastructure changes remain separate PRs.
