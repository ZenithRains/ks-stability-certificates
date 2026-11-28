# Keller–Segel stability certificates

[![Release](https://img.shields.io/github/v/release/ZenithRains/ks-stability-certificates)](https://github.com/ZenithRains/ks-stability-certificates/releases)
[![License: MIT / CC BY 4.0](https://img.shields.io/badge/license-MIT%20%2F%20CC%20BY%204.0-lightgrey)](NOTICE.md)
[![Frozen checker CI](https://github.com/ZenithRains/ks-stability-certificates/actions/workflows/verify.yml/badge.svg)](https://github.com/ZenithRains/ks-stability-certificates/actions/workflows/verify.yml)

English | [简体中文](README.zh-CN.md)

We study uniform exponential convergence to $(u, v) = (1, 1)$ for the parabolic–elliptic logistic Keller–Segel system on $\mathbb{R}^d$:

$$
u_t = \Delta u - \alpha\lambda\nabla\cdot(u\nabla v) + \lambda u(1 - u), \qquad v = (I - \Delta)^{-1} u = Bu, \qquad \alpha = \chi/\mu.
$$

The target is $0 < \alpha < 1$ for every $\lambda > 0$ and every integer $d \ge 1$. We assume a global bounded classical solution with $u_0 \in BUC(\mathbb{R}^d)$ and $\inf_{\mathbb{R}^d} u_0 > 0$ ([docs/model.md](docs/model.md)). Whole-space arguments by Salako and Shen cover $\alpha < 1/2$.

The endpoint witnesses below passed exact rational checks and independent `fractions.Fraction` replay (`algebra-certified`). External PDE review is pending (`pde_reviewed: false`; see [docs/reviews/external-pde-review-checklist-20261128.md](docs/reviews/external-pde-review-checklist-20261128.md)).

## Current general-data endpoints

For each listed dimension and $0 < \alpha \le \alpha_{\max}$, the linked contracts yield $\|u(t) - 1\|_\infty + \|v(t) - 1\|_{W^{1,\infty}} \le C e^{-\omega t}$ for $t \ge 1$, with constants allowed to depend on the dimension, parameters, and initial datum.

| Dimension | Certified $\alpha_{\max}$ | Mechanism and contract | Known static ceiling |
| --- | --- | --- | --- |
| $d = 1$ | `1141/1250` (`0.9128`) | 1D piecewise $C^{1,1}$ entropy and floor feedback ([contract](docs/contract-piecewise-1d.md), [proof](theory/piecewise-floor-09128.md)) | `457/500` (`0.914`, static floor-feedback); `23/25` (`0.920`, periodic-profile $(h, c)$) |
| $1 \le d \le 2$ | `437/500` (`0.874`) | Even-dimensional radial signal bounds ([contract](docs/contract-even-radial.md), [proof](theory/even-radial-d2-d4-20261128.md)) | — |
| $1 \le d \le 3$ | `1711/2000` (`0.8555`) | Multidimensional piecewise $C^{1,1}$, `F = 0`, odd-dimensional radial dual estimates ([contract](docs/contract-piecewise-multidim.md), [proof](theory/generalized-odd-all-d-20261128.md)) | — |
| $1 \le d \le 4$ | `843/1000` (`0.843`) | Even-dimensional radial signal bounds ([contract](docs/contract-even-radial.md), [proof](theory/even-radial-d2-d4-20261128.md)) | — |
| $1 \le d \le 5$ | `417/500` (`0.834`) | Multidimensional piecewise $C^{1,1}$, `F = 0`, odd-dimensional radial dual estimates ([contract](docs/contract-piecewise-multidim.md), [proof](theory/generalized-odd-all-d-20261128.md)) | — |
| $1 \le d \le 6$ | `331/400` (`0.8275`) | Even-dimensional radial signal bounds for $d = 6, 8$ ([contract](docs/contract-even-radial-d6-d8.md), [proof](theory/even-radial-d6-d8-20261128.md)) | — |
| $1 \le d \le 7$ | `411/500` (`0.822`) | Multidimensional piecewise $C^{1,1}$, `F = 0`, odd-dimensional radial dual estimates ([contract](docs/contract-piecewise-multidim.md), [proof](theory/generalized-odd-all-d-20261128.md)) | — |
| $1 \le d \le 8$ | `327/400` (`0.8175`) | Even-dimensional radial signal bounds for $d = 6, 8$ ([contract](docs/contract-even-radial-d6-d8.md), [proof](theory/even-radial-d6-d8-20261128.md)) | — |
| $1 \le d \le 9$ | `1629/2000` (`0.8145`) | Multidimensional piecewise $C^{1,1}$, `F = 0`, odd-dimensional radial dual estimates ([contract](docs/contract-piecewise-multidim.md), [proof](theory/generalized-odd-all-d-20261128.md)) | — |
| All $d \ge 1$ | `783/1000` (`0.783`) | Multidimensional piecewise $C^{1,1}$, `F = 0`, dimension-independent signal bound ([contract](docs/contract-piecewise-multidim.md), [proof](theory/generalized-odd-all-d-20261128.md)) | `79/100` (frozen $c = 0$ track); `159/200` (`0.795`, periodic-profile $(h, c)$) |

At $\alpha = 91301/100000$ (`0.91301`), an exact 1D witness gives a strictly positive entropy margin on the rectangle obtained by seven stages of shifted calibration ([theory/shifted-positive-continuum-091301.md](theory/shifted-positive-continuum-091301.md)). The general-data stabilization claim requires a separate PDE contract.

## Structural results and obstructions

- Static entropy tests and periodic-profile ceilings: Four notes test specific additions to static entropy criteria: static $B^2$ potential absorption ([theory/b2-potential-absorption.md](theory/b2-potential-absorption.md)), linear-moment dilution, Bregman domination of Jensen resolvent bounds, and local boundary-layer couplings ([theory/static-obstructions-and-homogenization-20261128.md](theory/static-obstructions-and-homogenization-20261128.md)). On the specified comparison rectangles, smooth periodic profiles with growing periods rule out a positive instantaneous dissipation margin uniform in large $\lambda$ for fixed convex $C^{1,1}$ entropies $h$ and $c \ge 0$. The obstructions occur at `23/25` in 1D for the floor-capacity rectangle and at `159/200` in every dimension for the square-capacity rectangle.
- Explicit finite-$\lambda$ rigidity for periodic steady states and slow waves: Fix $0 < \alpha < 1$ and $a \in (0, 1)$. On any rectangular flat torus, a positive classical traveling wave with $\min U \ge a$ is constant if $\lambda > \lambda_0(\alpha, a, d)$ and $|c| \le c_0(\alpha, a, d)$, where $c$ is measured in reaction time ([theory/explicit-large-lambda-steady-wave-rigidity-20261128.md](theory/explicit-large-lambda-steady-wave-rigidity-20261128.md)). This includes steady states.
- All-speed 1D periodic traveling-wave rigidity: In 1D, fix $0 < \alpha < 1$. At zero density diffusion ($\varepsilon = 0$), every positive periodic wave is constant for every speed. With positive diffusion and a fixed floor $\min U \ge a$, the same conclusion holds for $\lambda > \Lambda(\alpha, a)$ (non-explicit), uniformly in the period and speed; nonconstant classical periodic waves satisfy $|c| \le (1 + \alpha)\|V'\|_\infty$ ([theory/all-speed-1d-traveling-wave-rigidity-20261128.md](theory/all-speed-1d-traveling-wave-rigidity-20261128.md)).
- Moving-volume growth and spacetime functionals: Reverse KL entropy can grow in the moving-volume two-level ODE; the companion 1D PDE runs are numerical diagnostics ([theory/rare-trough-widening-and-track-c-vetoes-20261128.md](theory/rare-trough-widening-and-track-c-vetoes-20261128.md)). At $\alpha = 19/20$, an 80-interval rational check certifies growth of the inverse-Jacobian weighted entropy in the two-level model, and an analytic argument transfers the endpoint increase to a short circle at sufficiently small positive diffusion ([theory/spacetime-functionals-and-obstructions-20261128.md](theory/spacetime-functionals-and-obstructions-20261128.md)). Future exponential averages of reverse KL entropy grow at small trough densities for any fixed relaxation scale. Among smooth histories satisfying $v = Bu$, a nonconstant tilted slice does not determine the signal trace.

## Open problems

1. Time-window decay and entire-trajectory rigidity: Prove finite-window decay or rigidity of bounded entire solutions with a uniform positive lower bound in space and time past $\alpha = 23/25$ in 1D and $\alpha = 159/200$ in all dimensions. Separate open targets are time-periodic solutions beyond traveling waves and large-$\lambda$ families whose floors vanish as $\lambda \to \infty$.
2. Exact 1D static threshold: Determine the supremum $\alpha_* \in (91301/100000, 457/500]$ of the finite strict shifted-calibration method ([theory/positive-margin-parameter-openness.md](theory/positive-margin-parameter-openness.md), [theory/static-comparison-entropy-ceiling-0914.md](theory/static-comparison-entropy-ceiling-0914.md)). Formulate a PDE acceptance contract for the `0.91301` witness.
3. External PDE review: Independently review the four analytic steps listed in [docs/reviews/external-pde-review-checklist-20261128.md](docs/reviews/external-pde-review-checklist-20261128.md).

## Reproduction

Run in a Python virtual environment on macOS or Linux:

```sh
git clone https://github.com/ZenithRains/ks-stability-certificates.git
cd ks-stability-certificates
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

# Latest coefficient checkers and independent Fraction replays
python -m checker_piecewise_1d --output /tmp/ks-1d.json
python -m checker_piecewise_multidim --output /tmp/ks-multidim.json
python -I verification/multidim-20261128/independent_replay.py --output /tmp/ks-multidim-replay.json
python -m checker_even_radial --output /tmp/ks-even-d2-d4.json
python -I verification/even-radial-20261128/independent_replay.py --output /tmp/ks-even-d2-d4-replay.json
python -m checker_even_radial_d6_d8 --output /tmp/ks-even-d6-d8.json
python -I verification/even-radial-d6-d8-20261128/independent_replay.py --output /tmp/ks-even-d6-d8-replay.json

# Exact checks for obstruction witnesses and selected identities (Python stdlib only)
python -I verification/beyond-0914-20261128/verify_phase3_theorems.py --output /tmp/ks-phase3.json
python -I verification/dynamics-beyond-static-20261128/verify_dynamics_theorems.py --output /tmp/ks-dynamics.json
python -I -S verification/spacetime-and-rigidity-20261128/verify_spacetime_and_rigidity.py --output /tmp/ks-spacetime.json

# Frozen baseline checker, unit tests, and provenance checks
python -m checker --output /tmp/ks-fresh-report.json
python -m unittest discover -s tests -v
python tools/project_status.py --check --fresh-report /tmp/ks-fresh-report.json
python tools/check_import.py
python tools/check_history.py
```

For the 1D `0.9128` independent replay and the `0.91301` continuum witness replay, see [theory/piecewise-floor-09128.md](theory/piecewise-floor-09128.md) and [theory/shifted-positive-continuum-091301.md](theory/shifted-positive-continuum-091301.md).

## Repository layout

| Location | Contents |
| --- | --- |
| [theory/](theory/) | Analytic proofs, obstruction theorems, rigidity notes, and original proof PDF |
| [checker_piecewise_multidim/](checker_piecewise_multidim/), [certificates-piecewise-multidim/](certificates-piecewise-multidim/) | Multidimensional piecewise $C^{1,1}$, `F = 0`, and odd-dimensional radial dual checker and certificates (`all-d` and $1 \le d \le D$ for $D \in \{3, 5, 7, 9\}$) |
| [checker_even_radial/](checker_even_radial/), [certificates-even-radial/](certificates-even-radial/) | Even-dimensional radial checker and certificates ($1 \le d \le D$ for $D \in \{2, 4\}$) |
| [checker_even_radial_d6_d8/](checker_even_radial_d6_d8/), [certificates-even-radial-d6-d8/](certificates-even-radial-d6-d8/) | Even-dimensional radial checker and certificates ($1 \le d \le D$ for $D \in \{6, 8\}$) |
| [verification/](verification/) | Independent `Fraction` replays, arithmetic receipts, continuum packages, and dynamics scripts |
| [docs/](docs/) | Model, contracts, [external PDE review checklist](docs/reviews/external-pde-review-checklist-20261128.md), [PR history](docs/pr-chain.md), and release notes ([v0.1.0](docs/releases/v0.1.0.md), [v0.2.0](docs/releases/v0.2.0.md)) |
| [checker/](checker/), `checker_*/`, `certificates*/` | Frozen legacy verifiers and retained certificates |
| [milestones/](milestones/), [history/](history/), [counterexamples/](counterexamples/) | Hash-verified milestones 00–14 and finite counterexample witnesses |

## Licensing, attribution, and citation

Code and verification software are licensed under the [MIT License](LICENSE). Mathematical text, proofs, documentation, and certificate data are licensed under [CC BY 4.0](LICENSE-CC-BY-4.0) (see [NOTICE.md](NOTICE.md)).

Authorship and AI contributions are recorded in [CONTRIBUTORS.md](CONTRIBUTORS.md) and [ATTRIBUTION.md](ATTRIBUTION.md). Citation metadata is in [CITATION.cff](CITATION.cff). Contribution guidelines are in [CONTRIBUTING.md](CONTRIBUTING.md).

<details>
<summary>Baseline frozen checker (<code>ks-joint-entropy-v1</code>)</summary>

The initial frozen checker preserves two baseline tracks checked by `tools/project_status.py --check`. For the full PR sequence and earlier milestones, see [docs/pr-chain.md](docs/pr-chain.md) and [history/README.md](history/README.md).

<!-- RESULTS:BEGIN -->
| Track | Exact endpoint | Decimal | Arithmetic | PDE review |
| --- | --- | --- | --- | --- |
| All dimensions | 1563/2000 | 0.7815 | algebra-certified | pending |
| Dimensions 1–4 | 403/500 | 0.806 | algebra-certified | pending |
<!-- RESULTS:END -->

</details>
