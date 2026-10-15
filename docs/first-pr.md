# Trusted checker bootstrap

PR #1 records the known small-growth literature starting point. PR #1–#15
were merged into `main` in order on 2026-10-15 by instruction of the owner.
See [the PR history](pr-chain.md) and `verification/merged-prs-v0.1.0.json`.

PR #15 established the consolidated checker. The first main-branch
[self-check](https://github.com/ZenithRains/ks-stability-certificates/actions/runs/38696438151)
passed at commit `98afcca15b2700bdbf246c75986ef2a64877a963`.

The bootstrap record establishes the checker and witness self-check. Later
coefficient PRs receive trusted-base evaluation. The
[AI analytic review](reviews/pde-20261015.md) records the PDE proof rederivation;
external independent mathematical review has status `pending`.

Future coefficient PRs retain the established core and run against their base
checker. Infrastructure changes remain separate PRs.
