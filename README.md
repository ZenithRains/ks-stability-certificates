# Keller–Segel Stability Certificates

**English** | [简体中文](README.zh-CN.md)

[![Code License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![Math & Docs: CC BY 4.0](https://img.shields.io/badge/Math%20%26%20Docs-CC%20BY%204.0-lightgrey.svg)](LICENSE-CC-BY-4.0)
[![Arithmetic: Exact Rational](https://img.shields.io/badge/Arithmetic-Exact%20Rational%20%2F%20Fraction-success.svg)](docs/verification.md)
[![External PDE Review: Pending](https://img.shields.io/badge/External%20PDE%20Review-Pending-orange.svg)](docs/reviews/external-pde-review-checklist-20261128.md)

---

> **The mathematical cliffhanger at the heart of this repository:**
> For the whole-space logistic parabolic–elliptic Keller–Segel system with chemotaxis strength $\chi$ and logistic damping $\mu$, the classic general-data stabilization threshold is $\mu > 2\chi$ ($\alpha = \chi/\mu < 0.5$), whereas linear stability holds all the way to $\mu > \chi$ ($\alpha < 1$).
>
> Using exact rational computer-assisted proofs, this repository pushes general-data stabilization bounds (for **all** $\lambda > 0$) to **`0.9128`** (`0.91301` continuum witness) in 1D, **`0.874`** in 2D, **`0.8555`** in 3D, **`0.843`** in 4D, and **`0.783`** in every dimension — and then proves an exact **real-profile homogenization wall**: *every* single-time $(h, c)$ Lyapunov relaxation is rigorously locked out by smooth high-frequency constant-signal oscillations at **1D `23/25 = 0.920`** and **all-$d$ `159/200 = 0.795` (`< 0.80`)**.
>
> **Yet** under the reaction-dominated dynamics of the very same two-level oscillations, the log-ratio satisfies $\frac{d}{d\tau}\log(s_2/s_1) = -(1-\alpha)(s_2 - s_1) < 0$ and collapses exponentially for **every** $0 < \alpha < 1$. Breaking the static wall is now purely a dynamical problem.

[External PDE Review Checklist](docs/reviews/external-pde-review-checklist-20261128.md) · [Even-Radial `d=2,4` Breakthrough](theory/even-radial-d2-d4-20261128.md) · [Multidim Piecewise & Odd-Kernel Proof](theory/generalized-odd-all-d-20261128.md) · [Static Ceilings & Homogenization Wall](theory/static-obstructions-and-homogenization-20261128.md) · [Time-Window Dynamics](verification/dynamics-20261026-r11/README.md) · [PR History](docs/pr-chain.md)

---

## The Problem

Consider the parabolic–elliptic logistic Keller–Segel system on $\mathbb{R}^d$:

$$
\begin{cases}
n_t = \Delta n - \chi\nabla\cdot(n\nabla c) + \lambda n - \mu n^2, \\
-\Delta c + c = n,
\end{cases}
\qquad \lambda,\mu,\chi > 0.
$$

Setting $\alpha = \chi/\mu$, $u = \mu n / \lambda$, and $v = \mu c / \lambda = (I - \Delta)^{-1} u = Bu$ normalizes the positive equilibrium to $(u, v) = (1, 1)$:

$$
u_t = \Delta u - \alpha\lambda\nabla\cdot(u\nabla v) + \lambda u(1 - u), \qquad v = Bu.
$$

**Long-term research goal:** Establish uniform exponential stabilization ($\|u(t)-1\|_\infty + \|v(t)-1\|_{W^{1,\infty}} \le Ce^{-\omega t}$) whenever $\alpha < 1$ ($\mu > \chi$) for global bounded classical solutions on $\mathbb{R}^d$, in every dimension $d \ge 1$ and for **every** growth rate $\lambda > 0$, from general initial data $u_0 \in BUC(\mathbb{R}^d)$ with $\inf_{\mathbb{R}^d} u_0 > 0$. Full hypotheses are fixed in [docs/model.md](docs/model.md).

> **Verification discipline:** Every new endpoint in this repository is checked in **exact rational arithmetic** (zero floating-point acceptance) and replayed by an independent pure-stdlib `fractions.Fraction` verifier. Throughout this repository, `algebra-certified` (finite arithmetic contract verified) and `pde_reviewed: false` (independent external human PDE review pending) are kept strictly separate.

---

## Frontier Progress Across Dimensions

Every general-data row below applies for **all $\lambda > 0$**, $u_0 \in BUC(\mathbb{R}^d)$ with $\inf u_0 > 0$, under the explicit contract hypothesis of a global bounded classical solution, covering every $0 < \alpha \le \alpha_{\max}$.

| Dimension | Classic Benchmark | Prior `v0.1.0` / Oct-2026 Record | **Current Exact Record** | Gain over Prior | Exact Static Ceiling | Contract & Independent Replay |
| --- | :---: | :---: | :---: | :---: | :---: | --- |
| **$d = 1$** | `0.500` | `1141/1250` (`0.9128`)<br>*continuum witness `0.91301`* | **`1141/1250`** (`0.9128`)<br>*witness **`91301/100000`** (`0.91301`)* | — | `0.914` (free measure)<br>**`23/25 = 0.920`** (real profile) | [1D Piecewise](docs/contract-piecewise-1d.md) · [0.91301 Witness](theory/shifted-positive-continuum-091301.md) |
| **$1 \le d \le 2$** | `0.500` | `169/200` (`0.8450`, via $d\le 3$) | **`437/500`** (`0.8740`) | **`+0.0290`** | — | [Even-Radial Contract](docs/contract-even-radial.md) · [Proof](theory/even-radial-d2-d4-20261128.md) |
| **$1 \le d \le 3$** | `0.500` | `169/200` (`0.8450`) | **`1711/2000`** (`0.8555`) | **`+0.0105`** | — | [Multidim Piecewise](docs/contract-piecewise-multidim.md) · [Proof](theory/generalized-odd-all-d-20261128.md) |
| **$1 \le d \le 4$** | `0.500` | `33/40` (`0.8250`, via $d\le 5$)<br>`409/500` (`0.8180`, old $d\le 4$) | **`843/1000`** (`0.8430`) | **`+0.0180`**<br>*(`+0.0250` vs old $d\le 4$)* | — | [Even-Radial Contract](docs/contract-even-radial.md) · [Proof](theory/even-radial-d2-d4-20261128.md) |
| **$1 \le d \le 5$** | `0.500` | `33/40` (`0.8250`) | **`417/500`** (`0.8340`) | **`+0.0090`** | — | [Multidim Piecewise](docs/contract-piecewise-multidim.md) · [Proof](theory/generalized-odd-all-d-20261128.md) |
| **$1 \le d \le 7$** | `0.500` | `81/100` (`0.8100`) | **`411/500`** (`0.8220`) | **`+0.0120`** | — | [Multidim Piecewise](docs/contract-piecewise-multidim.md) · [Proof](theory/generalized-odd-all-d-20261128.md) |
| **$1 \le d \le 9$** | `0.500` | `403/500` (`0.8060`) | **`1629/2000`** (`0.8145`) | **`+0.0085`** | — | [Multidim Piecewise](docs/contract-piecewise-multidim.md) · [Proof](theory/generalized-odd-all-d-20261128.md) |
| **All $d \ge 1$** | `0.500` | `1563/2000` (`0.7815`) | **`783/1000`** (`0.7830`) | **`+0.0015`** | `79/100` (local $c=0$)<br>**`159/200 = 0.795`** (real profile) | [Multidim Piecewise](docs/contract-piecewise-multidim.md) · [Ceiling](theory/static-obstructions-and-homogenization-20261128.md) |

*Status of every row above: `algebra-certified` + independent pure-stdlib `Fraction` replay (`0` discrepancies) + dual-AI adversarial audit; `pde_reviewed: false` (external human review pending).*

### Research Map: From Classic Thresholds to the Static Wall & Dynamical Frontier

```mermaid
flowchart LR
    A["Classic Benchmark<br/>alpha < 0.5 (mu > 2 chi)"] --> B["Scalar & Joint Entropy<br/>all-d 0.7815 · 1D 0.9128"]
    B --> C["Piecewise C^{1,1} + F=0 Potential<br/>+ Generalized Odd/Even Bessel"]
    C --> D["New General-Data Records<br/>2D 0.874 · 3D 0.8555 · 4D 0.843<br/>5D 0.834 · 7D 0.822 · 9D 0.8145 · all-d 0.783"]
    B --> E["1D Continuum Witness<br/>0.91301 < alpha_* <= 0.914"]
    D --> F["Exact Static Obstructions<br/>B^2 Absorption · Linear Dilution · Bregman<br/>Real-Profile Wall: 1D 0.920 & all-d 0.795"]
    E --> F
    F --> G["Open Dynamical Frontier (0.92 -> 1)<br/>Time-Window Net Dissipation<br/>Entire-Trajectory Rigidity · Large-lambda PDE"]
```

---

## Key Breakthroughs & Exact Obstructions (2026-11-28)

### 1. Unified Multidimensional Piecewise $C^{1,1}$ Entropy + `F = 0` Positive Potential
Adding the nonlocal potential $\frac{c}{2}\int \phi_y(u-1)(v-1)\,dx$ ($c \ge 0$) with $F = 0$ absorbs the multidimensional chemotactic gradient directly via $G'(r) \ge c\alpha M + m_0$, avoiding higher-order Bochner trace penalties while pairing with piecewise cubic $C^{1,1}$ entropies. Unlocking the free polynomial radial dual weight $g_0(r)$ in odd dimensions $D \in \{3, 5, 7, 9\}$ (exact closed-form factorial moments, `W_D | N` origin divisibility) upgrades every odd-dimensional and all-dimensional record simultaneously (`5` new certificates, `1,027` checks, `2,289` Bernstein leaves, `0` replay discrepancies). See [theory/generalized-odd-all-d-20261128.md](theory/generalized-odd-all-d-20261128.md).

### 2. Even-Dimensional Jensen–Bessel & Riccati Certification ($d = 2, 4$)
Because the 2D radial Bessel weight $w_2(r) = r\mathrm{K}_0(r)$ has a logarithmic singularity that admits no global algebraic ODE subsolution, we pair a shared **96-panel Jensen integral lower bound** for $e^r\mathrm{K}_0(r)$ and $e^r\mathrm{K}_1(r)$ (using odd-degree Taylor lower bounds) with exact backward-Riccati rational lower bounds:
- $d = 2$: $\ell_2(r) = 1 + \frac{r+1/2}{2r^2+3r/2+1/32}$ (strictly positive residual $\frac{320(r-1/5)^2+21/5}{r(64r^2+48r+1)^2}$), driving $d \le 2$ up **`+0.0290`** to **`437/500 = 0.874`**.
- $d = 4$: $\ell_4(r) = 1 + \frac{3}{2r} + \frac{3}{8r(r+1)}$ (4th-order exact match, residual $\frac{15}{64r^2(r+1)^2}$), driving $d \le 4$ to **`843/1000 = 0.843`**.

See [theory/even-radial-d2-d4-20261128.md](theory/even-radial-d2-d4-20261128.md) and [docs/reviews/even-radial-d2-d4-20261128.md](docs/reviews/even-radial-d2-d4-20261128.md).

### 3. Five Exact Static Obstructions & The Real-Profile Homogenization Wall
Why can't cleverer single-time spatial inequalities push $(h, c)$ Lyapunov functionals past `0.920` in 1D or `0.80` in all dimensions? Five exact negative results close off the static landscape:

1. **Two-Line Static $B^2$ Absorption** ([theory/b2-potential-absorption.md](theory/b2-potential-absorption.md)): Restricting the extra resolvent variable to $w = r$ on the gradient diagonal and $w = 1$ in the algebraic dissipation collapses any static $(u, v, B^2 u)$ product-box criterion back to $(u, v)$ with identical margin $\delta$.
2. **Linear-Moment Dilution Obstruction** ([Theorem 1](theory/static-obstructions-and-homogenization-20261128.md)): Adding $\mathbb{E}[u(1-u)]=0$ and $\mathbb{E}[u-v]=0$ to static measure relaxations leaves the infimal dissipation ratio completely unchanged via near-$(1,1)$ dilution atoms.
3. **Bregman Domination of Jensen Resolvent Bounds** ([Theorem 2](theory/static-obstructions-and-homogenization-20261128.md)): Every convex integral Jensen gap $\int(\psi(u)-\psi(v))\,dx \ge 0$ is pointwise weakly dominated by the existing monotone multiplier $\int \psi'(v)(u-v)\,dx$ with nonnegative gap $D_\psi(u\|v)$.
4. **Boundary-Layer Obstruction for Non-Separable Couplings** ([Theorem 3](theory/static-obstructions-and-homogenization-20261128.md)): Any bounded non-separable coupling $A(v)(u-1)+b(v)$ either degenerates to $A \equiv 0$ (under separate convexity) or induces a negative comparison-bound increment near $V = 1/K$ at the density floor $u = a$.
5. **Real-Profile Constant-$v$ Homogenization Ceilings** ([Theorem 4](theory/static-obstructions-and-homogenization-20261128.md)): Explicit smooth growing-period periodic profiles with fine two-level oscillations at exact conditional balance $\mathbb{E}[u - v \mid v = r] = 0$ yield `Fraction`-certified homogenization duals excluding uniform positive single-time $(h, c)$ margins at **1D `23/25 = 0.920`** (`31` pairs, `64` continuum traces $\le 0$) and **all-$d$ `159/200 = 0.795 < 0.80`** (`39` pairs, `82` continuum traces $\le 0$).

Meanwhile, in the fixed-weight constant-$v$ reaction–taxis ODE ([Proposition 5](theory/static-obstructions-and-homogenization-20261128.md)), the log-ratio collapses exponentially for **all** $0 < \alpha < 1$, sharpening the contrast between single-time entropy functionals and genuine multi-time dynamics.

---

## Open Challenges & Invitations to Collaborate

We welcome PDE analysts, computer-assisted proof specialists, and numerical experimentalists to tackle three concrete open problems:

1. **Cross the static wall (`1D > 0.920` and `all-d > 0.795`) via genuine dynamics:** Construct a multi-time / finite-window net dissipation certificate or prove rigidity of bounded positive entire trajectories (building on [mismatch windows & entire-trajectory reduction](theory/mismatch-window-and-entire-reduction.md), [periodic/localized mass windows](theory/periodic-mass-window-entry.md), and [material-coordinate damping](theory/material-coordinate-damping.md)).
2. **Determine the exact 1D static endpoint $\alpha_* \in (0.91301, 0.914]$ and close the PDE bridge:** Pin down the limiting contact geometry in [0.91301 < alpha_* <= 0.914](theory/positive-margin-parameter-openness.md) and formalize the PDE contract for the 7-stage shifted-floor witness.
3. **External human PDE sign-off (`pde_reviewed: false` $\to$ `true`):** Review the four shared analytic PDE obligations consolidated in [docs/reviews/external-pde-review-checklist-20261128.md](docs/reviews/external-pde-review-checklist-20261128.md) (whole-space eventual comparison rectangle, radial Bessel origin terms & Jensen–Riccati bounds, weak chain rule at $C^{1,1}$ knots & weighted localization, and $L^\infty \times W^{1,\infty}$ bootstrap).

---

## Quick Reproduction

Run in a Python virtual environment on macOS or Linux:

```sh
git clone https://github.com/ZenithRains/ks-stability-certificates.git
cd ks-stability-certificates
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

# 1. New 2026-11-28 multidimensional, even-radial, and Phase 3 obstruction verifiers
python -m checker_piecewise_multidim --output /tmp/ks-multidim.json
python -I verification/multidim-20261128/independent_replay.py --output /tmp/ks-multidim-replay.json

python -m checker_even_radial --output /tmp/ks-even.json
python -I verification/even-radial-20261128/independent_replay.py --output /tmp/ks-even-replay.json

python -I verification/beyond-0914-20261128/verify_phase3_theorems.py --output /tmp/ks-phase3-replay.json

# 2. All frozen legacy checkers, unit tests, and repository integrity checks
python -m checker --output /tmp/ks-fresh-report.json
python -m checker_1d --output /tmp/ks-fresh-1d.json
python -m checker_radial --output /tmp/ks-fresh-radial.json
python -m checker_odd --output /tmp/ks-fresh-odd.json
python -m checker_potential_1d --output /tmp/ks-fresh-potential.json
python -m checker_piecewise_1d --output /tmp/ks-fresh-piecewise-1d.json
python -m unittest discover -s tests -v
python tools/project_status.py --check --fresh-report /tmp/ks-fresh-report.json
python tools/check_import.py
python tools/check_history.py
```

To also replay the 1D `0.91301` continuum witness and `0.914` static ceiling packages:

```sh
entropy_pkg=verification/continuum-20261016/shifted-positive-091301
python verification/continuum-20261016/shifted-floor/replay_shifted_floor.py "$entropy_pkg/descriptor.json" --self-test --output /tmp/ks-floor-091301.json
python verification/continuum-20261016/shifted-positive/replay_positive_entropy.py --candidate "$entropy_pkg/entropy.json" --output /tmp/ks-entropy-091301.json
python verification/continuum-20261016/shifted-positive/verify_primal_independent.py "$entropy_pkg/entropy.json" /tmp/ks-entropy-091301.json --descriptor "$entropy_pkg/descriptor.json" --output /tmp/ks-independent-091301.json
```

---

## Frozen Reference Registry & Earlier Research Tracks

The original frozen checker (`ks-joint-entropy-v1`) remains untouched and preserves its two reference tracks (verified by `tools/project_status.py --check`):

<!-- RESULTS:BEGIN -->
| Track | Exact endpoint | Decimal | Arithmetic | PDE review |
| --- | --- | --- | --- | --- |
| All dimensions | 1563/2000 | 0.7815 | algebra-certified | pending |
| Dimensions 1–4 | 403/500 | 0.806 | algebra-certified | pending |
<!-- RESULTS:END -->

### Earlier Dynamics & Continuum Research (PRs #1–#79)

- **Time-window & trajectory dynamics ([PR #79 index](verification/dynamics-20261026-r11/README.md)):** [Mismatch windows & entire-trajectory reduction](theory/mismatch-window-and-entire-reduction.md), [periodic & localized mass windows](theory/periodic-mass-window-entry.md), [material-coordinate gradient damping](theory/material-coordinate-damping.md), [endpoint local basin through $\alpha=1$](theory/endpoint-local-basin.md), [stationary rigidity & curvature cost](theory/steady-rigidity-and-curvature.md), and [finite-time recovery near $\alpha=1$](theory/finite-time-recovery-near-one.md).
- **1D continuum optimization & `0.914` ceiling ([PRs #57–#59](docs/pr-chain.md)):** [0.91301 positive entropy](theory/shifted-positive-continuum-091301.md), [0.914 closure obstruction](theory/static-comparison-entropy-ceiling-0914.md), [parameter openness](theory/positive-margin-parameter-openness.md), and [finite-piece completeness](theory/finite-piece-continuum-completeness.md).
- **Historical reconstruction ([milestones 00–14](history/README.md)):** Preserved byte-for-byte from the classic $\alpha^2\lambda < 16$ small-growth theorem through scalar KL (`0.7199`), four-thirds entropy (`0.75`), joint entropy (`0.78`), Hessian trace (`0.80`), restricted-data criteria covering all $0 < \alpha < 1$ (short-period, slowly varying, small-signal, oscillatory), and the frozen verifier infrastructure ([v0.1.0](docs/releases/v0.1.0.md)).

<details>
<summary><strong>Repository layout & milestone directory</strong></summary>

| Location | Contents |
| --- | --- |
| [theory/](theory/) | Analytic proofs, obstruction theorems, research notes, and original proof PDF |
| [checker_piecewise_multidim/](checker_piecewise_multidim/) & [certificates-piecewise-multidim/](certificates-piecewise-multidim/) | Multidimensional piecewise $C^{1,1}$ entropy + `F=0` positive potential + generalized odd-kernel verifier and records (`all-d`, $d\le 3,5,7,9$) |
| [checker_even_radial/](checker_even_radial/) & [certificates-even-radial/](certificates-even-radial/) | Even-dimensional Jensen–Bessel + Riccati verifier and records ($d\le 2, 4$) |
| [verification/beyond-0914-20261128/](verification/beyond-0914-20261128/) | Exact `Fraction` verifier and rational duals for the 1D `23/25` and all-$d$ `159/200` real-profile homogenization ceilings |
| [checker/](checker/), [checker_1d/](checker_1d/), [checker_radial/](checker_radial/), [checker_odd/](checker_odd/), [checker_potential_1d/](checker_potential_1d/), [checker_piecewise_1d/](checker_piecewise_1d/) | Frozen legacy verifiers and their retained `certificates*/` |
| [verification/](verification/) | Arithmetic receipts, pure-stdlib `Fraction` independent replays, continuum packages, and dynamics bundles |
| [docs/](docs/) | Model, contracts, independent review records, external PDE checklist, contribution guide, and roadmap |
| [milestones/](milestones/) & [history/](history/) | Hash-verified milestones 00–14 and provenance index |
| [counterexamples/](counterexamples/) | Exact finite-function ceiling witnesses and nonlocal-entropy counterexamples |

</details>

---

## Contributing, Licensing, Attribution & Citation

- **Contribute:** Improve parameter bounds, simplify proofs, add counterexamples, or review an analytic obligation in [docs/reviews/external-pde-review-checklist-20261128.md](docs/reviews/external-pde-review-checklist-20261128.md). See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/roadmap.md](docs/roadmap.md).
- **Dual License ([NOTICE.md](NOTICE.md)):** Source code and verification software are licensed under the **[MIT License](LICENSE)**; mathematical text, proofs, documentation, and certificate data are licensed under **[CC BY 4.0](LICENSE-CC-BY-4.0)**.
- **Human–AI Collaboration ([CONTRIBUTORS.md](CONTRIBUTORS.md) · [ATTRIBUTION.md](ATTRIBUTION.md)):**

| Contributor | Role |
| --- | --- |
| **Ruiyi Zhang** ([@ZenithRains](https://github.com/ZenithRains)) | Project lead, maintainer, and manuscript author; research questions, direction, licensing, and publication decisions |
| **ChatGPT / Codex (OpenAI)** | AI co-contributor; mathematical exploration, counterexamples, numerical search, exact verifiers, adversarial reviews, and PR history |
| **Antigravity / Gemini (Google DeepMind)** | AI co-contributor; multidimensional piecewise & `F=0` potential unification, even-dimensional Jensen–Bessel/Riccati bounds, static obstruction & homogenization ceiling proofs, and dual-AI cross-verification |

- **Citation:** Use [CITATION.cff](CITATION.cff) (and cite the specific milestone or commit SHA for individual results).
