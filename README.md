# Keller–Segel stability: a reconstructed research history

本项目从已有的小增长率结果开始，按研究进展逐个提交 PR。每一步保留当时的证明、假设、系数、验证程序和失败机制。

PR #1–#15 were merged into `main` in order on 2026-10-15. The initial version is
`v0.1.0`; [release notes](docs/releases/v0.1.0.md) state its scope and review status.
Publication runs after the release verification job succeeds.

The model and scope are fixed in [docs/model.md](docs/model.md). Start with the
known alpha^2 lambda < 16 balance, which covers mu>chi when lambda<=16.
Follow the numbered milestones below. Read [how the chronology was recovered](history/README.md)
for timestamps and the parallel Fourier thread. All PRs and commits are created
in the present reconstruction; historical dates are explicit metadata.

| Step | Research increment | Type |
| --- | --- | --- |
| 00 | [known small-growth stability under mu > chi](milestones/00-literature-small-growth/README.md) | literature-baseline |
| 01 | [test six KL entropies against an explicit positive state](milestones/01-kl-obstructions/README.md) | counterexample |
| 02 | [discover the signal square and dimension-sensitive comparison](milestones/02-signal-square/README.md) | analytic-identity |
| 03 | [retain the negative-power pairing and reject ratio monotonicity](milestones/03-negative-pairing/README.md) | counterexample-and-identity |
| 04 | [arbitrary-growth stabilization below alpha_* = 0.7199968667...](milestones/04-scalar-kl/README.md) | coefficient-improvement |
| 05 | [optimize the scalar entropy to alpha <= 3/4](milestones/05-four-thirds/README.md) | coefficient-improvement |
| 06 | [feed the density floor back into the signal and reach 0.753](milestones/06-feedback/README.md) | coefficient-improvement |
| 07 | [introduce a nonlinear elliptic multiplier and reach 0.78](milestones/07-joint-078/README.md) | coefficient-improvement |
| 08 | [certify Fourier obstructions and second-harmonic feedback](milestones/08-fourier/README.md) | counterexample-and-identity |
| 09 | [retain the Hessian trace and reach alpha <= 0.80 in d <= 4](milestones/09-trace-080/README.md) | dimension-track-improvement |
| 10 | [refine the joint certificates to 0.781 and 0.805](milestones/10-refinement/README.md) | coefficient-improvement |
| 11 | [prove short-period contraction and disprove density-signal cone invariance](milestones/11-frequency-step2/README.md) | restricted-data-and-counterexample |
| 12 | [prove finite-time entry for arbitrary-amplitude slowly varying data](milestones/12-finite-time-entry/README.md) | restricted-data-improvement |
| 13 | [enter from a small signal and admit large fine oscillations](milestones/13-oscillatory/README.md) | restricted-data-improvement |
| 14 | [freeze the checker after reconstructing the research history](milestones/14-verifier-infrastructure/README.md) | infrastructure-and-proof-clarification |

## Consolidated exact checker

<!-- RESULTS:BEGIN -->
| Track | Exact endpoint | Decimal | Arithmetic | PDE review |
| --- | --- | --- | --- | --- |
| All dimensions | 781/1000 | 0.781 | algebra-certified | pending |
| Dimensions 1–4 | 161/200 | 0.805 | algebra-certified | pending |
<!-- RESULTS:END -->

```sh
python -m checker --output verification/fresh-report.json
python -m unittest discover -s tests -v
python tools/project_status.py --check --fresh-report verification/fresh-report.json
python tools/check_import.py
python tools/check_history.py
```

This checker covers the two History 10 witnesses under [its contract](docs/contract.md).
Historical mechanisms retain their own scripts. A submitted passing report is
never a substitute for a fresh checker run. PDE review remains separate.

[2026-10-15 AI PDE review of PR #1–#15](docs/reviews/pde-20261015.md)
rederives the analytic bridge and audits the restricted-data results and
counterexamples. No blocking gap was found in their stated scopes. The review
also clarifies E001: the full joint criterion already supplies the quadratic
entropy lower bound. Fresh historical replays, the 22-test suite, and 13 additional
symbolic identities passed. This is a disclosed AI review; independent
mathematical review remains pending in the result registry.

[Attribution](ATTRIBUTION.md) · [Notice](NOTICE.md) · [Agent rules](AGENTS.md)

## Pull request chain

[Complete review order and verification status](docs/pr-chain.md).

| Step | Pull request | Research increment |
| --- | --- | --- |
| 00 | [PR #1](https://github.com/ZenithRains/ks-stability-certificates/pull/1) | known small-growth stability under mu > chi |
| 01 | [PR #2](https://github.com/ZenithRains/ks-stability-certificates/pull/2) | test six KL entropies against an explicit positive state |
| 02 | [PR #3](https://github.com/ZenithRains/ks-stability-certificates/pull/3) | discover the signal square and dimension-sensitive comparison |
| 03 | [PR #4](https://github.com/ZenithRains/ks-stability-certificates/pull/4) | retain the negative-power pairing and reject ratio monotonicity |
| 04 | [PR #5](https://github.com/ZenithRains/ks-stability-certificates/pull/5) | arbitrary-growth stabilization below alpha_* = 0.7199968667... |
| 05 | [PR #6](https://github.com/ZenithRains/ks-stability-certificates/pull/6) | optimize the scalar entropy to alpha <= 3/4 |
| 06 | [PR #7](https://github.com/ZenithRains/ks-stability-certificates/pull/7) | feed the density floor back into the signal and reach 0.753 |
| 07 | [PR #8](https://github.com/ZenithRains/ks-stability-certificates/pull/8) | introduce a nonlinear elliptic multiplier and reach 0.78 |
| 08 | [PR #9](https://github.com/ZenithRains/ks-stability-certificates/pull/9) | certify Fourier obstructions and second-harmonic feedback |
| 09 | [PR #10](https://github.com/ZenithRains/ks-stability-certificates/pull/10) | retain the Hessian trace and reach alpha <= 0.80 in d <= 4 |
| 10 | [PR #11](https://github.com/ZenithRains/ks-stability-certificates/pull/11) | refine the joint certificates to 0.781 and 0.805 |
| 11 | [PR #12](https://github.com/ZenithRains/ks-stability-certificates/pull/12) | prove short-period contraction and disprove density-signal cone invariance |
| 12 | [PR #13](https://github.com/ZenithRains/ks-stability-certificates/pull/13) | prove finite-time entry for arbitrary-amplitude slowly varying data |
| 13 | [PR #14](https://github.com/ZenithRains/ks-stability-certificates/pull/14) | enter from a small signal and admit large fine oscillations |
| 14 | [PR #15](https://github.com/ZenithRains/ks-stability-certificates/pull/15) | freeze the checker after reconstructing the research history |
