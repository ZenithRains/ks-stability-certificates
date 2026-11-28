# Keller–Segel stability certificates

**English** | [简体中文](README.zh-CN.md)

Code: [MIT](LICENSE) · Mathematical text and data: [CC BY 4.0](LICENSE-CC-BY-4.0) ([NOTICE.md](NOTICE.md)) · External PDE review: pending ([review checklist](docs/reviews/external-pde-review-checklist-20261128.md))

This repository records human–AI research on uniform exponential stabilization for the parabolic–elliptic logistic Keller–Segel system on $\mathbb{R}^d$, with analytic proofs, exact rational certificates, obstruction theorems, counterexamples, and reproducible verification scripts.

Write $\alpha = \chi/\mu$. Relative to the classical whole-space bound $\alpha < 1/2$ ($\mu > 2\chi$), the current general-data coefficient certificates valid for every growth rate $\lambda > 0$ reach `0.9128` in dimension $1$, `0.874` for $d \le 2$, `0.8555` for $d \le 3$, `0.843` for $d \le 4$, `0.834` for $d \le 5$, `0.822` for $d \le 7$, `0.8145` for $d \le 9$, and `0.783` in every dimension. Separately, a strict continuum entropy-feasibility witness exists at `0.91301` on the rectangle supplied by the seven-stage shifted calibration in dimension $1$; converting that witness into a general-data PDE endpoint requires a separate PDE acceptance contract. For fixed convex $C^{1,1}$ density entropies $h$ and $c \ge 0$, limiting two-level periodic profiles with $v = Bu$ asymptotically constant on each block yield exact rational duals excluding a uniform positive single-time $(h, c)$ margin as $\lambda \to \infty$ at $\alpha = 23/25$ in dimension $1$ (under the floor-capacity comparison) and at $\alpha = 159/200$ in all dimensions (under the square-capacity comparison). In the fixed-weight reaction-dominated ODE model of Proposition 5, the log-ratio of positive levels decays exponentially for every $0 < \alpha < 1$, motivating time-window and trajectory-level estimates.

[External PDE review checklist](docs/reviews/external-pde-review-checklist-20261128.md) · [Even-radial `d=2,4` proof](theory/even-radial-d2-d4-20261128.md) · [Multidimensional piecewise proof](theory/generalized-odd-all-d-20261128.md) · [Static obstructions and homogenization ceilings](theory/static-obstructions-and-homogenization-20261128.md) · [Time-window dynamics](verification/dynamics-20261026-r11/README.md) · [PR history](docs/pr-chain.md)

## Research problem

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

The long-term objective is to establish uniform exponential stabilization $\|u(t)-1\|_\infty + \|v(t)-1\|_{W^{1,\infty}} \le C e^{-\omega t}$ ($t \ge 1$, with $C, \omega > 0$ depending on the dimension, parameters, and initial datum) whenever $\alpha < 1$ ($\mu > \chi$) for global bounded classical solutions on $\mathbb{R}^d$, in every dimension $d \ge 1$ and for every $\lambda > 0$, from bounded uniformly continuous initial data $u_0 \in BUC(\mathbb{R}^d)$ with $\inf_{\mathbb{R}^d} u_0 > 0$. Full model hypotheses are fixed in [docs/model.md](docs/model.md).

Each coefficient certificate is checked in exact rational arithmetic without floating-point acceptance and replayed by an independent `fractions.Fraction` script. Throughout this repository, `algebra-certified` records that the finite arithmetic checks pass, while `pde_reviewed: false` records that external human PDE review remains pending.

## General-data coefficient certificates and static ceilings

Each coefficient certificate below applies to every $\lambda > 0$ and every $0 < \alpha \le \alpha_{\max}$, assuming a global bounded classical solution with $u_0 \in BUC(\mathbb{R}^d)$ and $\inf_{\mathbb{R}^d} u_0 > 0$.

| Dimension | Classical bound | Prior record (Oct 2026) | Current exact endpoint | Static ceiling (specified mechanism) | Contract and proof |
| --- | --- | --- | --- | --- | --- |
| $d = 1$ | $\alpha < 1/2$ | `1141/1250` (`0.9128`) | `1141/1250` (`0.9128`) | `457/500` (`0.914`, static floor-feedback); `23/25` (`0.920`, real-profile $(h, c)$) | [1D piecewise contract](docs/contract-piecewise-1d.md) · [Proof](theory/piecewise-floor-09128.md) |
| $1 \le d \le 2$ | $\alpha < 1/2$ | `169/200` (`0.845`, via $d \le 3$) | `437/500` (`0.874`) | — | [Even-radial contract](docs/contract-even-radial.md) · [Proof](theory/even-radial-d2-d4-20261128.md) |
| $1 \le d \le 3$ | $\alpha < 1/2$ | `169/200` (`0.845`) | `1711/2000` (`0.8555`) | — | [Multidim piecewise contract](docs/contract-piecewise-multidim.md) · [Proof](theory/generalized-odd-all-d-20261128.md) |
| $1 \le d \le 4$ | $\alpha < 1/2$ | `33/40` (`0.825`, via $d \le 5$); `409/500` (`0.818`, dedicated $d \le 4$) | `843/1000` (`0.843`) | — | [Even-radial contract](docs/contract-even-radial.md) · [Proof](theory/even-radial-d2-d4-20261128.md) |
| $1 \le d \le 5$ | $\alpha < 1/2$ | `33/40` (`0.825`) | `417/500` (`0.834`) | — | [Multidim piecewise contract](docs/contract-piecewise-multidim.md) · [Proof](theory/generalized-odd-all-d-20261128.md) |
| $1 \le d \le 7$ | $\alpha < 1/2$ | `81/100` (`0.810`) | `411/500` (`0.822`) | — | [Multidim piecewise contract](docs/contract-piecewise-multidim.md) · [Proof](theory/generalized-odd-all-d-20261128.md) |
| $1 \le d \le 9$ | $\alpha < 1/2$ | `403/500` (`0.806`) | `1629/2000` (`0.8145`) | — | [Multidim piecewise contract](docs/contract-piecewise-multidim.md) · [Proof](theory/generalized-odd-all-d-20261128.md) |
| All $d \ge 1$ | $\alpha < 1/2$ | `1563/2000` (`0.7815`) | `783/1000` (`0.783`) | `79/100` (frozen $c=0$ criterion); `159/200` (`0.795`, real-profile $(h, c)$) | [Multidim piecewise contract](docs/contract-piecewise-multidim.md) · [Ceiling](theory/static-obstructions-and-homogenization-20261128.md) |

Every coefficient certificate in this table has arithmetic status `algebra-certified` and independent `Fraction` replay; `pde_reviewed` remains `false` pending external human review. Separately, [theory/shifted-positive-continuum-091301.md](theory/shifted-positive-continuum-091301.md) constructs a strict continuum entropy-feasibility witness at $\alpha = 91301/100000 = 0.91301$ on the rectangle produced by the seven-stage shifted calibration; a separate accepted PDE contract is required for a general-data PDE claim.

## Summary of recent methods and obstructions (2026-11-28)

### Multidimensional piecewise $C^{1,1}$ entropy and `F = 0` positive potential

For the localized weighted functional $\mathcal{E}_y(t) = \int_{\mathbb{R}^d} \phi_y(x)\big[h(u) + \frac{c}{2}(u-1)(v-1)\big]\,dx$ ($c \ge 0$), taking $F = 0$ absorbs the chemotactic gradient term directly through $G'(r) \ge c\alpha M + m_0$ in any dimension $d \ge 1$ without a Bochner trace penalty. Combining this with piecewise cubic $C^{1,1}$ convex entropies and a generalized odd-dimensional radial dual with free polynomial weight $g_0(r)$ (closed-form rational factorial moments and polynomial divisibility $W_D \mid N$ for $D \in \{3, 5, 7, 9\}$) yields the five certificates in `certificates-piecewise-multidim/` (`1,027` conditions over `2,289` Bernstein leaves). See [theory/generalized-odd-all-d-20261128.md](theory/generalized-odd-all-d-20261128.md) and [docs/reviews/generalized-odd-all-d-20261128.md](docs/reviews/generalized-odd-all-d-20261128.md).

### Even-dimensional Jensen–Bessel and Riccati bounds ($d = 2, 4$)

For $d = 2$, $\mathrm{K}_0(r)$ has a logarithmic singularity at the origin (while $r\mathrm{K}_0(r) \to 0$). A shared 96-panel Jensen integral lower bound for $e^r\mathrm{K}_0(r)$ and $e^r\mathrm{K}_1(r)$ (with rational odd-degree Taylor coefficients) is combined with backward-Riccati rational lower bounds for $L_D = \mathrm{K}_{D/2}/\mathrm{K}_{D/2-1}$:

- $d = 2$: $\ell_2(r) = 1 + \frac{r+1/2}{2r^2+3r/2+1/32}$, with positive Riccati residual $\frac{320(r-1/5)^2+21/5}{r(64r^2+48r+1)^2}$; paired with the piecewise-entropy certificate, this yields $\alpha \le 437/500 = 0.874$ for $1 \le d \le 2$.
- $d = 4$: $\ell_4(r) = 1 + \frac{3}{2r} + \frac{3}{8r(r+1)}$, with positive Riccati residual $\frac{15}{64r^2(r+1)^2}$; paired with the piecewise-entropy certificate, this yields $\alpha \le 843/1000 = 0.843$ for $1 \le d \le 4$.

See [theory/even-radial-d2-d4-20261128.md](theory/even-radial-d2-d4-20261128.md) and [docs/reviews/even-radial-d2-d4-20261128.md](docs/reviews/even-radial-d2-d4-20261128.md).

### Static obstructions and real-profile homogenization ceilings

Five negative results delimit single-time $(h, c)$ Lyapunov criteria:

1. Static $B^2$ potential absorption ([theory/b2-potential-absorption.md](theory/b2-potential-absorption.md)): Evaluating the $(1, 1)$ gradient matrix entry on $w = r$ and the algebraic dissipation density at $w = 1$ reduces the stated 1D product-box $(u, v, B^2 u)$ static criterion to $(u, v)$ with the same margin $\delta$.
2. Linear-moment dilution obstruction ([Theorem 1](theory/static-obstructions-and-homogenization-20261128.md)): For an interior equilibrium $0 < a < 1 < \min(M, V)$ and any integrand $J$ vanishing to order at least $2$ at $(1, 1)$, adding $\mathbb{E}[u(1-u)]=0$ and $\mathbb{E}[u-v]=0$ to static measure relaxations leaves the infimal dissipation ratio unchanged via near-$(1,1)$ dilution atoms.
3. Bregman domination of Jensen resolvent bounds ([Theorem 2](theory/static-obstructions-and-homogenization-20261128.md)): For $V \le M$ and convex $C^1$ $\psi$ with $\psi(1) = \psi'(1) = 0$, the subtracted Jensen integrand satisfies $-[\psi(u)-\psi(v)] \le -\psi'(v)(u-v)$ pointwise (with nonnegative Bregman gap $D_\psi(u\|v)$), so adding integral Jensen gaps yields no improvement over the monotone multiplier $\psi'(v)(u-v)$ on periodic domains or $\mathbb{R}^d$ with vanishing boundary flux.
4. Local boundary-layer obstruction for non-separable couplings ([Theorem 3](theory/static-obstructions-and-homogenization-20261128.md)): For $\Psi_{\rm ex}(u,v)=A(v)(u-1)+b(v)$, joint convexity of the added term itself forces $A \equiv 0$; under total convexity with $A' \le 0$ and $\partial_v \Psi_{\rm ex} \ge 0$ on $V = 1/K$, any nontrivial bounded $A$ produces a negative comparison-bound increment somewhere on the strip $u = a$, $r \in (r_0, 1/K)$.
5. Real-profile constant-$v$ homogenization ceilings ([Theorem 4](theory/static-obstructions-and-homogenization-20261128.md)): Smooth growing-period periodic profiles whose limiting two-level mixtures satisfy exact conditional balance $\mathbb{E}[u-v \mid v=r]=0$ (with $v = Bu$ approaching a constant on each block) yield `Fraction`-certified duals excluding a uniform positive single-time margin as $\lambda \to \infty$ for fixed convex $C^{1,1}$ $h$ and $c \ge 0$ over smooth profiles in the stated comparison rectangles: at $\alpha = 23/25 = 0.920$ in dimension $1$ (floor-capacity comparison; `31` pairs, `64` one-sided continuum traces $\le 0$) and at $\alpha = 159/200 = 0.795$ in all dimensions (square-capacity comparison; `39` pairs, `82` one-sided continuum traces $\le 0$).

In the fixed-weight ODE of [Proposition 5](theory/static-obstructions-and-homogenization-20261128.md), the common signal is the time-dependent weighted mean, and the log-ratio of the largest and smallest positive levels satisfies $\frac{d}{d\tau}\log(s_2/s_1) = -(1-\alpha)(s_2-s_1)$, decaying exponentially for all $0 < \alpha < 1$.

## Open problems

1. Time-window dissipation and entire-trajectory rigidity: Establish finite-window net dissipation or rigidity of bounded positive entire trajectories past $\alpha = 23/25$ in dimension $1$ and $\alpha = 159/200$ in all dimensions (building on [mismatch windows and entire-trajectory reduction](theory/mismatch-window-and-entire-reduction.md), [periodic and localized mass windows](theory/periodic-mass-window-entry.md), and [material-coordinate gradient damping](theory/material-coordinate-damping.md)).
2. Exact 1D static threshold: Determine $\alpha_* \in (0.91301, 0.914]$ for the shifted-calibration continuous-entropy mechanism, and its limiting contact geometry when a nondegenerate limiting rectangle exists ([theory/positive-margin-parameter-openness.md](theory/positive-margin-parameter-openness.md)). Separately, formalize a PDE acceptance contract for the 1D `0.91301` witness.
3. External PDE review: Independent human verification of the four shared analytic PDE obligations collected in [docs/reviews/external-pde-review-checklist-20261128.md](docs/reviews/external-pde-review-checklist-20261128.md).

## Quick reproduction

Run in a Python virtual environment on macOS or Linux:

```sh
git clone https://github.com/ZenithRains/ks-stability-certificates.git
cd ks-stability-certificates
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

# 2026-11-28 multidimensional, even-radial, and obstruction verifiers
python -m checker_piecewise_multidim --output /tmp/ks-multidim.json
python -I verification/multidim-20261128/independent_replay.py --output /tmp/ks-multidim-replay.json

python -m checker_even_radial --output /tmp/ks-even.json
python -I verification/even-radial-20261128/independent_replay.py --output /tmp/ks-even-replay.json

python -I verification/beyond-0914-20261128/verify_phase3_theorems.py --output /tmp/ks-phase3-replay.json

# Frozen legacy checkers, unit tests, and provenance checks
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

To replay the 1D `0.91301` continuum-feasibility witness (see [verification/continuum-20261016/static-ceiling-0914/README.md](verification/continuum-20261016/static-ceiling-0914/README.md) for the separate `0.914` static ceiling replay):

```sh
entropy_pkg=verification/continuum-20261016/shifted-positive-091301
python verification/continuum-20261016/shifted-floor/replay_shifted_floor.py "$entropy_pkg/descriptor.json" --self-test --output /tmp/ks-floor-091301.json
python verification/continuum-20261016/shifted-positive/replay_positive_entropy.py --candidate "$entropy_pkg/entropy.json" --output /tmp/ks-entropy-091301.json
python verification/continuum-20261016/shifted-positive/verify_primal_independent.py "$entropy_pkg/entropy.json" /tmp/ks-entropy-091301.json --descriptor "$entropy_pkg/descriptor.json" --output /tmp/ks-independent-091301.json
```

## Frozen reference tracks and prior rounds

The original frozen checker (`ks-joint-entropy-v1`) preserves its two baseline reference tracks (verified by `tools/project_status.py --check`):

<!-- RESULTS:BEGIN -->
| Track | Exact endpoint | Decimal | Arithmetic | PDE review |
| --- | --- | --- | --- | --- |
| All dimensions | 1563/2000 | 0.7815 | algebra-certified | pending |
| Dimensions 1–4 | 403/500 | 0.806 | algebra-certified | pending |
<!-- RESULTS:END -->

- Time-window and trajectory dynamics ([PR #79 index](verification/dynamics-20261026-r11/README.md)): [Mismatch windows and entire-trajectory reduction](theory/mismatch-window-and-entire-reduction.md), [periodic and localized mass windows](theory/periodic-mass-window-entry.md), [material-coordinate gradient damping](theory/material-coordinate-damping.md), [local basin through $\alpha=1$](theory/endpoint-local-basin.md), [stationary rigidity and curvature cost](theory/steady-rigidity-and-curvature.md), and [finite-time recovery near $\alpha=1$](theory/finite-time-recovery-near-one.md).
- 1D continuum optimization ([PRs #57–#59](docs/pr-chain.md)): [0.91301 positive entropy](theory/shifted-positive-continuum-091301.md), [0.914 closure obstruction](theory/static-comparison-entropy-ceiling-0914.md), [parameter openness](theory/positive-margin-parameter-openness.md), and [finite-piece completeness](theory/finite-piece-continuum-completeness.md).
- Historical reconstruction ([milestones 00–14](history/README.md)): Preserved source bytes and replay logs from the bounded Neumann-domain small-growth criterion $\alpha^2\lambda < 16$ through scalar KL (`0.7199`), four-thirds entropy (`0.75`), joint entropy (`0.78`), Hessian trace (`0.80`), restricted-data criteria covering $0 < \alpha < 1$, and the initial frozen verifier ([v0.1.0](docs/releases/v0.1.0.md)).

<details>
<summary>Repository layout</summary>

| Location | Contents |
| --- | --- |
| [theory/](theory/) | Analytic proofs, obstruction theorems, research notes, and original proof PDF |
| [checker_piecewise_multidim/](checker_piecewise_multidim/), [certificates-piecewise-multidim/](certificates-piecewise-multidim/) | Multidimensional piecewise $C^{1,1}$ entropy, `F=0` positive potential, and generalized odd-kernel verifier and certificates (`all-d`, $d\le 3,5,7,9$) |
| [checker_even_radial/](checker_even_radial/), [certificates-even-radial/](certificates-even-radial/) | Even-dimensional Jensen–Bessel and Riccati verifier and certificates ($d\le 2, 4$) |
| [verification/beyond-0914-20261128/](verification/beyond-0914-20261128/) | `Fraction` verifier and rational duals for the 1D `23/25` and all-$d$ `159/200` homogenization ceilings |
| [checker/](checker/), [checker_1d/](checker_1d/), [checker_radial/](checker_radial/), [checker_odd/](checker_odd/), [checker_potential_1d/](checker_potential_1d/), [checker_piecewise_1d/](checker_piecewise_1d/) | Frozen legacy verifiers and retained `certificates*/` |
| [verification/](verification/) | Arithmetic receipts, independent `Fraction` replays, continuum packages, and dynamics bundles |
| [docs/](docs/) | Model, contracts, review records, external PDE checklist, contribution guide, and roadmap |
| [milestones/](milestones/), [history/](history/) | Hash-verified milestones 00–14 and provenance index |
| [counterexamples/](counterexamples/) | Exact finite-function ceiling witnesses and nonlocal-entropy counterexamples |

</details>

## Contributing, licensing, attribution, and citation

Contributions are welcome for parameter improvements, proof simplifications, counterexamples, dynamical closures, and independent review of the obligations in [docs/reviews/external-pde-review-checklist-20261128.md](docs/reviews/external-pde-review-checklist-20261128.md). See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/roadmap.md](docs/roadmap.md).

Code and verification software are licensed under the [MIT License](LICENSE); mathematical text, proofs, documentation, and structured certificate data are licensed under [CC BY 4.0](LICENSE-CC-BY-4.0) (see [NOTICE.md](NOTICE.md)).

| Contributor | Role |
| --- | --- |
| Ruiyi Zhang ([@ZenithRains](https://github.com/ZenithRains)) | Project lead, maintainer, and manuscript author; research questions, direction, licensing, and publication decisions |
| ChatGPT / Codex (OpenAI) | AI co-contributor; mathematical exploration, counterexamples, numerical search, exact verifiers, adversarial reviews, and PR history |
| Antigravity / Gemini (Google DeepMind) | AI co-contributor; multidimensional piecewise and `F=0` potential unification, even-dimensional Jensen–Bessel/Riccati bounds, static obstruction and homogenization ceiling proofs, and cross-checks with Codex |

See [CONTRIBUTORS.md](CONTRIBUTORS.md) and [ATTRIBUTION.md](ATTRIBUTION.md) for detailed provenance, and [CITATION.cff](CITATION.cff) for citation metadata.
