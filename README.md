# Keller–Segel stability: a reconstructed research history

本项目从已有的小增长率结果开始，按研究进展逐个提交 PR。每一步保留当时的证明、假设、系数、验证程序和失败机制。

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

Use the original script named in the current milestone to reproduce its finite checks. Full PDE review remains separate.

[Attribution](ATTRIBUTION.md) · [Notice](NOTICE.md) · [Agent rules](AGENTS.md)
