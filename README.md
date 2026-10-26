# Keller–Segel stability certificates

**English** | [简体中文](README.zh-CN.md)

This project records AI-assisted research on asymptotic stability for the logistic Keller–Segel system. Starting from established small-growth results, it develops stronger sufficient stability conditions and preserves proofs, exact arithmetic certificates, counterexamples and a PR for each research step. Readers can trace how each conclusion was obtained, which hypotheses it uses and how to reproduce its checks.

**Research goal: establish uniform exponential stabilization whenever $\mu>\chi$ for global bounded classical solutions on the whole space, in every dimension and for every positive growth rate, with bounded uniformly continuous initial density and positive spatial infimum.** The project advances two tracks: coefficient improvements for general data, and entry and spatial-scale criteria for restricted data that cover the full $\mu>\chi$ range.

[General-data proofs](theory/alpha-search-20261015.md) · [Latest entropy construction](theory/shifted-positive-continuum-091301.md) · [Method ceiling](theory/static-comparison-entropy-ceiling-0914.md) · [PR-by-PR mathematical audit](docs/reviews/pde-20261015.md) · [Research history](docs/pr-chain.md) · [Contribute](CONTRIBUTING.md) · [v0.1.0](https://github.com/ZenithRains/ks-stability-certificates/releases/tag/v0.1.0)

## Latest progress — 16 October 2026

Write $\alpha=\chi/\mu$. The current one-dimensional results are:

| Research track | Current result | Proof and verification |
| --- | --- | --- |
| PDE coefficient record under the established acceptance contract | $\alpha\le0.9128$ | [Proof](theory/piecewise-floor-09128.md) · [Contract](docs/contract-piecewise-1d.md) |
| Global continuous entropy on a certified comparison rectangle | $\alpha=0.91301$, normalized margin $611/250000000=2.444\times10^{-6}$ | [Construction](theory/shifted-positive-continuum-091301.md) · [Exact replay](verification/continuum-20261016/shifted-positive-091301/README.md) |
| Static comparison and full convex-entropy method | Every $0.914\le\alpha<1$ is excluded | [Ceiling theorem](theory/static-comparison-entropy-ceiling-0914.md) · [Exact replay](verification/continuum-20261016/static-ceiling-0914/README.md) |

For finite strict shifted-calibration chains followed by the full continuous-entropy criterion, let $\alpha_*$ denote the supremum of feasible coefficients. The [parameter-openness theorem](theory/positive-margin-parameter-openness.md), positive construction and ceiling give

$$
\boxed{0.91301<\alpha_*\le0.914.}
$$

The latest static-method increments are [parameter openness, PR #57](https://github.com/ZenithRains/ks-stability-certificates/pull/57), [the 0.914 ceiling, PR #58](https://github.com/ZenithRains/ks-stability-certificates/pull/58), and [the 0.91301 construction, PR #59](https://github.com/ZenithRains/ks-stability-certificates/pull/59). Each has an independent AI mathematical review and reproducible exact checks. The static-method target is its precise endpoint and limiting contact geometry. The trajectory track below studies evolution beyond that method ceiling.

The [current time-window research track](verification/dynamics-20261026-r11/README.md) gives quantitative entry certificates, necessary costs of nonconvergence, and a gradient identity in material coordinates. The [preceding dynamic round](verification/dynamics-20261026/README.md) supplies the local basin and signal-growth constructions; the [first dynamic round](verification/dynamics-20261016/README.md) preserves the finite-time recovery and lifetime results:

| Result | Established scope |
| --- | --- |
| [Mismatch windows and entire trajectories](theory/mismatch-window-and-entire-reduction.md) | In any dimension, a small time integral of $\|u-v\|_\infty$ gives entry, under positive trajectory bounds and at fixed growth rate. Exact logistic relaxation gives a waiting time independent of the density ceiling and of order $\log(1/a)$ in the inverse lower bound. Nonconvergence requires a positive mismatch occupation time in every window and yields a spatially witnessed nonconstant entire solution. |
| [Periodic mass windows](theory/periodic-mass-window-entry.md) and [whole-line local mass windows](theory/localized-mass-window.md) | Two total-mass observations determine a weighted squared-error average on a fixed torus. On the line, the exact taxis stress identity gives an $R^{-2}$ localization error and a terminal signal-entry certificate from two coarse mass observations. Both criteria cover $\alpha\in[0,1]$ under their stated bounds. |
| [Joint density–signal weight obstruction](theory/joint-gradient-weight-obstruction.md) and [material-coordinate damping](theory/material-coordinate-damping.md) | Every fixed positive $C^2$ joint gradient weight has a growth example for each fixed $\alpha\in[0.9,1)$. The flow Jacobian gives a history-dependent weight with exact $(1-\alpha)u$ gradient damping; the complete signal cross term and finite-diffusion corrections are identified. |
| [Local basin through alpha one](theory/endpoint-local-basin.md) and [square-root signal entry](theory/square-root-signal-entry.md) | At each fixed growth rate and dimension, one local uniform-norm attraction ball covers all $0\le\alpha\le1$ on the whole space and arbitrary flat tori. Under a density ceiling, signal error $\eta$ yields density error at most $D\sqrt\eta$ after time $\sqrt\eta$. |
| [Accelerating signal growth](theory/accelerating-signal-peak.md) and [a turn from decrease to growth](theory/outward-signal-boundary.md) | Smooth positive whole-line states have growing and accelerating signal maxima throughout $0.914\le\alpha\le1$, $\lambda\ge3000$. At $\alpha=0.914$, nearby states exhibit one actual transition from decreasing to increasing signal maximum. |
| [Stationary rigidity and curvature](theory/steady-rigidity-and-curvature.md) | The zero-density-diffusion stationary equation has only the positive constant state on flat tori, and on the line with positive lower and upper bounds. At finite growth, a nonconstant periodic steady state requires $\|\Delta u/u\|_\infty\ge\lambda(1-\alpha)^2/\alpha$. |
| [Cubic normal-form obstruction](theory/cubic-normal-form-obstruction.md) and [log-gradient compensation](theory/log-gradient-compensation.md) | Complete cubic cancellation can leave a growing quartic remainder. Exact Jensen/log-gradient cancellation also admits fixed-density-box growth examples, including every positive density-only gradient weight fixed independently of the growth rate. |
| [Finite-time recovery near one](theory/finite-time-recovery-near-one.md) | For a specified positive periodic initial-data neighborhood, $\lambda=100$, and $\alpha=0.99,0.999$ or any $\alpha\in[1-10^{-16},1]$, quadratic energy initially grows, decreases throughout $0.02\le t\le0.03$, and falls below half its initial value by $t=0.05$. Full PDE residual bounds control every Fourier mode. |
| [Capacity-state dynamics](theory/capacity-state-dynamics.md) | The explicit static obstruction has a strictly negative initial reaction-gap derivative throughout $0.914\le\alpha\le1$ at large growth rates. A local theorem proves finite exit near a zero-gap boundary. Separately identified periodic simulations give event times for fixed smoothed profiles. |
| [Jensen growth lifetime](theory/jensen-bad-state-lifetime.md) | For every $0<\alpha<1$ and every prescribed reaction-time length, smooth positive periodic states can keep this Jensen functional increasing, with the initial lower bound and growth rate chosen for that length. |
| [Limits of moment corrections](theory/mean-variance-generator-obstruction.md) | Actual smooth states can have stationary mean and variance at the initial time while reverse-KL entropy grows. The construction includes a fixed positive density range at $\alpha=0.914$. |

The [time-scale constraints](theory/dynamic-lifetime-constraints.md) identify the required dependence on density bounds and distinguish one exit from later entries into growth. Exact replay and independent AI reviews accompany these results. The window criteria quantify what a nonconvergent trajectory must sustain. The general-data goal is to bound that persistent budget from above, or to prove rigidity of bounded positive entire trajectories. The coefficient records above retain their stated general-data scope.

## Research problem

Consider the parabolic–elliptic system on $\mathbb R^d$:

$$
\begin{cases}
n_t=\Delta n-\chi\nabla\cdot(n\nabla c)+\lambda n-\mu n^2,\\
-\Delta c+c=n,
\end{cases}
\qquad \lambda,\mu,\chi>0.
$$

The positive equilibrium is $n=c=\lambda/\mu$. Set $\alpha=\chi/\mu$, $u=\mu n/\lambda$ and $v=\mu c/\lambda$. The goal is exponential decay of $u-1$ in the uniform norm and $v-1$ in $W^{1,\infty}$. The full model and normalization are in [model.md](docs/model.md).

The central challenge is to turn positive lower and upper solution bounds into net dissipation at arbitrary amplitude. Counterexamples show that several KL entropies and Fourier quadratic energies with fixed positive diagonal weights can grow instantaneously. Signal comparison, joint entropy and finite-time entry provide mechanisms for closing the estimates.

Each research increment forms an inspectable record: a new parameter range, proof repair, failure mechanism or method can become a PR. Numerical search proposes candidates, fixed rational certificates establish the finite inequalities, and analytic proofs connect those inequalities to the PDE conclusion.

## Current results and review status

The general-data records below apply to every $\lambda>0$. They assume a global bounded classical solution, $u_0\in BUC(\mathbb R^d)$ and $\inf u_0>0$. The initial deviation is measured in the uniform norm. Each endpoint is an upper bound for $\alpha=\chi/\mu$; detailed hypotheses are fixed in the [mathematical contract](docs/contract.md).

The PDE coefficient records under the established acceptance contracts are:

| Dimension | Endpoint $\alpha$ | Proof mechanism |
| --- | --- | --- |
| 1 | 1141/1250 = 0.9128 | [Density-floor feedback and piecewise entropy](theory/piecewise-floor-09128.md) |
| 2–3 | 169/200 = 0.845 | [Radial Bessel calibration](theory/radial-refinement-0845.md) |
| 4–5 | 33/40 = 0.825 | [Odd-dimensional Bessel calibration](theory/odd-calibrations-20261015.md) |
| 6–7 | 81/100 = 0.81 | [Odd-dimensional Bessel calibration](theory/odd-calibrations-20261015.md) |
| 8–9 | 403/500 = 0.806 | [Odd-dimensional Bessel calibration](theory/odd-calibrations-20261015.md) |
| Every dimension | 1563/2000 = 0.7815 | [Dimension-uniform joint entropy](theory/alpha-search-20261015.md) |

Each row covers every positive $\alpha$ through its listed endpoint. Exact arithmetic and separate AI analytic reviews are complete; external independent PDE review is pending. The original checker preserves these two reference tracks:

<!-- RESULTS:BEGIN -->
| Track | Exact endpoint | Decimal | Arithmetic | PDE review |
| --- | --- | --- | --- | --- |
| All dimensions | 1563/2000 | 0.7815 | algebra-certified | pending |
| Dimensions 1–4 | 403/500 | 0.806 | algebra-certified | pending |
<!-- RESULTS:END -->

These endpoints correspond to $\mu\ge2000\chi/1563$ and $\mu\ge500\chi/403$, respectively. Short-period, slowly varying, small-signal entry and modulated oscillatory data cover $0<\alpha<1$ under their additional hypotheses; see milestones 11–13 for the precise scope.

### One-dimensional density-floor and piecewise-entropy track

The [density-floor refinement](theory/piecewise-floor-09128.md) reaches $\alpha\le1141/1250=0.9128$, equivalently $\mu\ge1250\chi/1141$. Positive half-line tests strengthen the signal square using an established density floor. Seven strict feedback stages yield a sharper eventual rectangle. A $C^{1,1}$ piecewise convex entropy and a continuous signal multiplier close the positive-potential dissipation on every segment product. The [piecewise contract](docs/contract-piecewise-1d.md) fixes the exact recipe. All 303 conditions pass over 905 complete Bernstein leaves, with a separate Fraction reconstruction of the floor chain, entropy primitives and cover. The earlier [9127/10000 witness](theory/piecewise-floor-09127.md) remains independently reproducible.

### Continuous entropy optimization

This track optimizes the density entropy and signal multiplier over their full admissible function classes. A comparison chain first supplies lower and upper density bounds and an upper signal bound. A globally defined convex entropy then certifies positive joint dissipation throughout that rectangle. The [continuous optimization framework](theory/continuum-entropy-optimization.md) defines the normalized problem; the [research interface](docs/contract-continuum-research.md) specifies exact primal and dual acceptance.

The current construction at $\alpha=0.91301$ uses 21 density intervals and 15 signal intervals, with degree-12 Bernstein curvature polynomials. Anchored integration joins every piece into one $C^{1,1}$ convex entropy and a continuous signal multiplier. Its positive potential coefficient and strict margin $611/250000000$ are verified on all 319 charts and 1,241 complete covering leaves. Seven strict [shifted-floor calibration](theory/shifted-floor-calibration.md) stages establish the matching comparison rectangle. The [independent review](docs/reviews/shifted-positive-091301-20261016.md) reconstructs the entire joint polynomial and checks the cover.

The theory answers four structural questions:

| Research topic | Established result |
| --- | --- |
| Finite-piece limit | [Finite-piece completeness](theory/finite-piece-continuum-completeness.md) and [regularization](theory/continuum-regularization-gap.md) identify the same supremal value for finite-piece, regular, absolutely continuous and completed BV classes. Every positive margin admits finite-piece approximation with arbitrarily small loss. |
| Parameter stability | [Parameter openness](theory/positive-margin-parameter-openness.md) gives explicit coefficient and rectangle perturbation bounds. Finite strict shifted-calibration chains have the feasible interval $(0,\alpha_*)$. |
| Global contact gluing | The [0.914 closure obstruction](theory/static-comparison-entropy-ceiling-0914.md) forces every weak globally feasible $C^1$ entropy on the mechanism's generated rectangles to have zero potential coefficient when $0.914\le\alpha<1$. |
| Endpoint alternatives | If a finite strict comparison chain remains valid at $\alpha_*$, its rectangle has continuum entropy value zero. The [endpoint theorem](theory/positive-margin-parameter-openness.md) isolates this alternative from degeneration of the comparison chain. |

The $0.914$ ceiling covers raw kernel-square initialization, arbitrary universal static signal reaction bounds using only the density floor, scalar density feedback, and the full convex-entropy criterion. An explicit [two-segment capacity trial](theory/two-segment-capacity-obstruction-0914.md) prevents the comparison chain from crossing a fixed barrier pair. A 269-state exact zero dual lies in every resulting rectangle and excludes a positive margin. This establishes the upper bound for the complete specified mechanism.

The [two envelopes and local contact equations](theory/continuum-contact-equations.md), [global obstacles](theory/continuum-global-obstacles.md), [enhanced signal envelope](theory/continuum-upper-signal-envelope.md), and [contact-detachment construction](theory/continuum-contact-detachment.md) describe the geometry to be resolved inside $0.91301<\alpha_*\le0.914$. The [mixed-correlation absorption theorem](theory/elliptic-mixed-correlation-absorption.md) identifies corrections already represented by the signal multiplier. Further directions include the exact endpoint, the limiting contact set, and additional trajectory or spatial constraints.

The earlier positive constructions at [0.9129 and 0.91295](theory/shifted-positive-continuum-091295.md), [0.913](theory/shifted-positive-continuum-0913.md), and the [0.915 obstruction](theory/shifted-global-contact-obstruction.md) remain reproducible. The [PR history](docs/pr-chain.md) records each improvement in order.

### One-dimensional positive-potential track

The [positive-potential proof](theory/positive-potential-091.md) reaches $\alpha\le91/100$, equivalently $\mu\ge100\chi/91$. It adds $\gamma\int(u-1)B(u-1)/2$ to the density entropy and uses the one-dimensional identity $\int u(v')^2=\int v(v')^2$. The new cubic reaction term closes a joint entropy certificate under the [positive-potential contract](docs/contract-potential-1d.md). Its [AI analytic review](docs/reviews/positive-potential-20261015.md) proves whole-space localization and the smaller-parameter extension.

### One-dimensional kernel-square track

The [one-dimensional proof](theory/one-dimensional-090.md) uses the exact Bessel kernel to obtain a stronger signal square and comparison rectangle. It applies to the same global bounded classical solution and positive-infimum BUC data class, for every $\lambda>0$.

| Track | Exact endpoint | Decimal | Arithmetic | PDE review |
| --- | --- | --- | --- | --- |
| Dimension 1, kernel square | 901/1000 | 0.901 | algebra-certified | pending |

This gives $\mu\ge1000\chi/901$ in dimension one. The [0.901 refinement](theory/one-dimensional-0901.md) preserves the earlier 0.9 and 0.9002 witnesses and uses the same acceptance rules. Its acceptance rules are fixed in the [one-dimensional contract](docs/contract-1d.md).

### Radial Bessel calibration tracks

The [0.845 refinement](theory/radial-refinement-0845.md), [0.84 record](theory/radial-refinement-084.md) and [radial proof](theory/radial-calibration-20261015.md) improve the signal comparison using kernel-matched point-evaluation calibrations. They apply to the same general-data class for every positive growth rate.

| Track | Exact endpoint | Decimal | Arithmetic | PDE review |
| --- | --- | --- | --- | --- |
| Dimensions 1–3, radial calibration | 169/200 | 0.845 | algebra-certified | pending |
| Dimensions 1–4, radial calibration | 409/500 | 0.818 | algebra-certified | pending |

The [radial contract](docs/contract-radial.md) fixes the new rules; the [AI review](docs/reviews/radial-calibration-20261015.md) checks the radial reduction, center boundaries and exact integral bounds.

The [odd-dimensional extension](theory/odd-calibrations-20261015.md) uses exact polynomial Bessel measures in dimensions five, seven and nine. Its three records pass 33 continuous-domain conditions over 514 exact covering rectangles. A separate Fraction implementation reconstructs every kernel moment, comparison margin and complete cover. The acceptance rules are fixed in the [odd-dimensional contract](docs/contract-odd.md).

### Verification progress

The latest research increments, PRs #57–#59, passed all 18 repository workflows. Eight continuum review packages bind 129 source-file hashes. Their separate AI reviews cover [parameter openness](docs/reviews/positive-margin-parameter-openness-20261016.md), the [0.914 ceiling](docs/reviews/static-ceiling-0914-20261016.md), and the [0.91301 positive entropy](docs/reviews/shifted-positive-091301-20261016.md).

Each retained certificate is replayed under its established contract. All 73 tests pass, including eight odd-dimensional, ten piecewise and nine continuous-primal acceptance and rejection controls; 16 historical checks have been replayed. The [AI mathematical audit](docs/reviews/pde-20261015.md) completes the analytic rederivation and scope checks for PRs #1–#15, together with 13 symbolic identity checks. Review progress: AI analytic audit completed; external independent mathematical review pending.

`algebra-certified` records acceptance of the finite arithmetic conditions in the corresponding contract. Reviews of the PDE derivation, solution regularity, localization and large-time limits have their own records; see [verification](docs/verification.md) and the [review rubric](docs/review-rubric.md).

The [2026-10-15 coefficient search](docs/reviews/alpha-search-20261015.md) and [one-dimensional review](docs/reviews/one-dimensional-090-20261015.md) record the new exact witnesses and independent Fraction reconstruction of their complete covers.

For the original comparison-rectangle and pointwise joint-entropy mechanism, [exact finite-function certificates](counterexamples/joint-entropy-ceilings/README.md) exclude endpoints $\alpha\ge79/100$ in all dimensions and $\alpha\ge81/100$ in dimensions at most four, across arbitrary convex density entropies and signal multipliers. The [one-dimensional local-entropy ceiling](counterexamples/one-dimensional-joint-entropy-ceiling/README.md) excludes every endpoint at or above `0.91` for the kernel-square rectangle with arbitrary convex density entropy and arbitrary signal multiplier. The positive-potential criterion reaches `0.91` through its additional nonlocal dissipation term. The [dimension-uniform sharpness proof](theory/dimension-uniform-signal-sharpness.md) determines the exact signal constant and its scalar-comparison boundary `4/5`.

## Quick reproduction

Run in a Python virtual environment on macOS or Linux:

```sh
git clone https://github.com/ZenithRains/ks-stability-certificates.git
cd ks-stability-certificates
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

python -m checker --output verification/fresh-report.json
python -m checker_1d --output verification/fresh-1d-report.json
python -m checker_radial --output verification/fresh-radial-report.json
python -m checker_odd --output verification/fresh-odd-report.json
python -m checker_potential_1d --output verification/fresh-potential-report.json
python -m checker_piecewise_1d --output verification/fresh-piecewise-1d-report.json
python -m unittest discover -s tests -v
python tools/project_status.py --check --fresh-report verification/fresh-report.json
python tools/check_import.py
python tools/check_history.py
```

The default checker reconstructs all four retained general-data certificates. The separate `checker_1d` reconstructs the retained one-dimensional kernel-square witnesses, and `checker_radial` reconstructs the retained radial witnesses. `checker_odd` reconstructs the three odd-dimensional records. `checker_potential_1d` reconstructs the positive-potential witness, and `checker_piecewise_1d` reconstructs the density-floor and piecewise witness. Each prints `ALGEBRA CERTIFIED` with the checked scope. Dependency versions are pinned in [requirements.txt](requirements.txt). The [historical verification record](verification/history/summary.json) lists each earlier stage's own programs; the final checker covers the joint-entropy certificates from milestone 10. The interface between search and acceptance is described in [search/README.md](search/README.md).

To reproduce the latest positive entropy after installing the dependencies, run:

```sh
entropy_pkg=verification/continuum-20261016/shifted-positive-091301
python verification/continuum-20261016/shifted-floor/replay_shifted_floor.py "$entropy_pkg/descriptor.json" --self-test --output /tmp/ks-floor-091301.json
python verification/continuum-20261016/shifted-positive/replay_positive_entropy.py --candidate "$entropy_pkg/entropy.json" --output /tmp/ks-entropy-091301.json
python verification/continuum-20261016/shifted-positive/verify_primal_independent.py "$entropy_pkg/entropy.json" /tmp/ks-entropy-091301.json --descriptor "$entropy_pkg/descriptor.json" --output /tmp/ks-independent-091301.json
```

The [0.914 ceiling package](verification/continuum-20261016/static-ceiling-0914/README.md) supplies commands for both dual replays and both capacity integrations. The [parameter-openness package](verification/continuum-20261016/parameter-openness/README.md) supplies the exact transport identities and continuation example.

## Reading guide

| Reader goal | Starting point |
| --- | --- |
| Follow the latest continuous-entropy result and method boundary | [0.91301 construction](theory/shifted-positive-continuum-091301.md), [0.914 ceiling](theory/static-comparison-entropy-ceiling-0914.md), [parameter openness](theory/positive-margin-parameter-openness.md) |
| Understand the PDE coefficient records and proof mechanisms | [General-data proof supplement](theory/alpha-search-20261015.md), [one-dimensional proof](theory/one-dimensional-090.md), [main proof TeX](theory/refined_stabilization.tex), [PDF](theory/refined_stabilization.pdf), [analytic audit](docs/reviews/pde-20261015.md) |
| Identify applicable parameters, dimensions and initial data | [Model](docs/model.md), [mathematical contract](docs/contract.md), statements in each milestone |
| Trace the discoveries and failure mechanisms from the beginning | History table below, [complete PR sequence](docs/pr-chain.md) |
| Check acceptance of a fixed candidate | [Verification guide](docs/verification.md), [certificates](certificates/) |
| Improve a result, repair a proof or contribute a counterexample | [Contribution guide](CONTRIBUTING.md), [research priorities](docs/roadmap.md) |

The [literature and method review](docs/literature-and-methods.md) identifies the exact model and theorem scope of prior results. The [positive-potential review](docs/positive-potential-literature.md) attributes established inverse-elliptic energy methods and states the model-specific combination developed here. The [density-floor and piecewise-entropy review](docs/floor-piecewise-literature.md) identifies the primary obstacle-duality, Hilbert-space and polynomial-entropy precedents. The [static density-floor barrier](theory/density-floor-capacity-barrier.md) proves the exact mechanism threshold near 0.95315084229844.

The [dimension-dependent positive-potential criterion](theory/dimension-dependent-potential-criterion.md) gives a further sufficient condition with an explicit Bochner trace penalty. Its whole-space proof permits nonnegative entropy curvature and supplies a concrete coefficient-search problem. The current accepted endpoints are listed above.

## Sources and research sequence

The starting point is the literature criterion $\alpha^2\lambda<16$ for stability at small growth rates. Within that criterion's domain and hypotheses, $\mu>\chi$ satisfies the parameter condition whenever $0<\lambda\le16$. The first milestone [identifies the literature source and spatial domain](milestones/00-literature-small-growth/proof.md): the cited bounded Neumann-domain theorem and the separately recorded conditional whole-space derivation each state their own assumptions.

Subsequent materials come from AI-assisted research on entropy methods, signal comparison, Fourier interactions and finite-time entry on 2026-10-14–15. The original research packages contain TeX, PDFs, coefficients, counterexamples, programs and audit notes. On 2026-10-15, these materials were reconstructed as a sequence of PRs. Historical dates come from preserved source materials or recovered timestamps. Git commit dates record the actual reconstruction time; the ordering of the two parallel research branches is documented in [research provenance](history/README.md).

PRs #1–#15 form the initial reconstruction. Subsequent work through PR #59 develops coefficient improvements, continuum optimization, contact geometry and method ceilings; the [complete PR sequence](docs/pr-chain.md) records every increment. The latest continuum results were completed on 2026-10-16. Each milestone preserves its original conclusions and hypotheses, and earlier methods and results remain independently readable.

| Milestone | PR | Research increment |
| --- | --- | --- |
| [00](milestones/00-literature-small-growth/README.md) | [#1](https://github.com/ZenithRains/ks-stability-certificates/pull/1) | Established small-growth stability and its literature source |
| [01](milestones/01-kl-obstructions/README.md) | [#2](https://github.com/ZenithRains/ks-stability-certificates/pull/2) | Obstructions to instantaneous monotonicity of six KL entropies |
| [02](milestones/02-signal-square/README.md) | [#3](https://github.com/ZenithRains/ks-stability-certificates/pull/3) | Signal-square identity and dimension-sensitive comparison |
| [03](milestones/03-negative-pairing/README.md) | [#4](https://github.com/ZenithRains/ks-stability-certificates/pull/4) | Negative-power entropy pairing and a ratio-monotonicity counterexample |
| [04](milestones/04-scalar-kl/README.md) | [#5](https://github.com/ZenithRains/ks-stability-certificates/pull/5) | $\alpha<\alpha_*\approx0.7199969$ for arbitrary growth rates and dimensions |
| [05](milestones/05-four-thirds/README.md) | [#6](https://github.com/ZenithRains/ks-stability-certificates/pull/6) | Scalar-entropy optimization to $\alpha\le0.75$ |
| [06](milestones/06-feedback/README.md) | [#7](https://github.com/ZenithRains/ks-stability-certificates/pull/7) | Density lower-bound feedback extends the range to $\alpha\le0.753$ |
| [07](milestones/07-joint-078/README.md) | [#8](https://github.com/ZenithRains/ks-stability-certificates/pull/8) | Nonlinear elliptic multiplier and joint entropy reach $\alpha\le0.78$ |
| [08](milestones/08-fourier/README.md) | [#9](https://github.com/ZenithRains/ks-stability-certificates/pull/9) | Fourier quadratic-energy obstruction and second-harmonic feedback |
| [09](milestones/09-trace-080/README.md) | [#10](https://github.com/ZenithRains/ks-stability-certificates/pull/10) | Retaining the Hessian trace reaches $\alpha\le0.80$ for $d\le4$ |
| [10](milestones/10-refinement/README.md) | [#11](https://github.com/ZenithRains/ks-stability-certificates/pull/11) | $0.781$ in all dimensions, $0.805$ for $d\le4$; nonlocal-entropy counterexamples |
| [11](milestones/11-frequency-step2/README.md) | [#12](https://github.com/ZenithRains/ks-stability-certificates/pull/12) | Short-period contraction and a density–signal cone counterexample |
| [12](milestones/12-finite-time-entry/README.md) | [#13](https://github.com/ZenithRains/ks-stability-certificates/pull/13) | Finite-time entry for slowly varying initial data of arbitrary amplitude |
| [13](milestones/13-oscillatory/README.md) | [#14](https://github.com/ZenithRains/ks-stability-certificates/pull/14) | Small signals, bounded primitives and modulated oscillatory data |
| [14](milestones/14-verifier-infrastructure/README.md) | [#15](https://github.com/ZenithRains/ks-stability-certificates/pull/15) | Frozen checker, contract, rejection controls and provenance |

[v0.1.0](docs/releases/v0.1.0.md) fixes the initial reconstruction snapshot. [PR #17](https://github.com/ZenithRains/ks-stability-certificates/pull/17) records the subsequent PR-by-PR AI mathematical audit. The [correction record](docs/errata.md) and [quadratic entropy comparison from joint dissipation](docs/reviews/pde-20261015.md#6-对-e001-的精确澄清) provide supplements to the current proof.

## Repository layout

| Location | Contents |
| --- | --- |
| [theory/](theory/) | Analytic proofs, research notes and the original proof PDF |
| [certificates/](certificates/) | Fixed rational witnesses and subdivision receipts |
| [checker/](checker/) | Exact arithmetic acceptance program for the original two dimension tracks |
| [checker_potential_1d/](checker_potential_1d/) | One-dimensional positive-potential entropy verifier |
| [checker_piecewise_1d/](checker_piecewise_1d/) | Positive density-floor and piecewise entropy verifier |
| [certificates-piecewise-1d/](certificates-piecewise-1d/) | Fixed one-dimensional piecewise entropy witnesses and complete covers |
| [certificates-potential-1d/](certificates-potential-1d/) | Fixed positive-potential witness and exact cover |
| [checker_radial/](checker_radial/) | Radial Bessel calibration and joint-entropy verifier |
| [checker_odd/](checker_odd/) | Exact odd-dimensional kernel calibration verifier |
| [certificates-odd/](certificates-odd/) | Fixed records covering dimensions through nine |
| [certificates-radial/](certificates-radial/) | Fixed dimension-three and dimension-four radial witnesses |
| [checker_1d/](checker_1d/) | One-dimensional kernel-square verifier |
| [certificates-1d/](certificates-1d/) | Fixed one-dimensional kernel-square witness and cover |
| [milestones/](milestones/) | Statements, original materials and source hashes for each research stage |
| [history/](history/) | Reconstruction order and provenance index |
| [counterexamples/](counterexamples/) | Collected nonlocal-entropy counterexamples; other counterexamples accompany their milestones |
| [verification/continuum-20261016/](verification/continuum-20261016/) | Continuous-entropy witnesses, exact duals, comparison certificates and independent reviews |
| [verification/](verification/) | Verification receipts, historical replays and review evidence |
| [docs/](docs/) | Model, contract, reviews, contribution guide and research priorities |

## Contributing, attribution and citation

Contribute by improving parameters, simplifying proofs, constructing counterexamples, extending the initial-data class or reviewing an existing argument. State the conclusion, hypotheses, improvement over existing results and reproduction commands in your PR. The [contribution guide](docs/contributing.md) and [PR template](.github/PULL_REQUEST_TEMPLATE.md) give the format and acceptance rules. The [roadmap](docs/roadmap.md) lists current priorities.

This project develops through human–AI collaboration:

| Contributor | Role |
| --- | --- |
| **Ruiyi Zhang** | Project lead and maintainer; research questions, direction and publication decisions |
| **ChatGPT / Codex (OpenAI)** | AI co-contributor; mathematical exploration, counterexamples, numerical search, exact verification, agent reviews, documentation and repository engineering |

[CONTRIBUTORS.md](CONTRIBUTORS.md) records these contributions in English and Chinese. The original manuscripts name Ruiyi Zhang as author. [ATTRIBUTION.md](ATTRIBUTION.md) records authorship, AI collaboration and reconstruction sources; [NOTICE.md](NOTICE.md) records the licensing status of code and mathematical text.

Use [CITATION.cff](CITATION.cff) to cite the project; the current citation version is [v0.1.0](https://github.com/ZenithRains/ks-stability-certificates/releases/tag/v0.1.0). Include the relevant milestone or commit SHA when citing a specific result, and cite original papers for literature results. [Project information](docs/project-information.md) collects the description, topics, attribution and version metadata.
