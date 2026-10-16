# Keller–Segel stability certificates

**English** | [简体中文](README.zh-CN.md)

This project records AI-assisted research on asymptotic stability for the logistic Keller–Segel system. Starting from established small-growth results, it develops stronger sufficient stability conditions and preserves proofs, exact arithmetic certificates, counterexamples and a PR for each research step. Readers can trace how each conclusion was obtained, which hypotheses it uses and how to reproduce its checks.

**Research goal: establish uniform exponential stabilization whenever $\mu>\chi$ for global bounded classical solutions on the whole space, in every dimension and for every positive growth rate, with bounded uniformly continuous initial density and positive spatial infimum.** The project advances two tracks: coefficient improvements for general data, and entry and spatial-scale criteria for restricted data that cover the full $\mu>\chi$ range.

[General-data proofs](theory/alpha-search-20261015.md) · [One-dimensional proof](theory/one-dimensional-090.md) · [PR-by-PR mathematical audit](docs/reviews/pde-20261015.md) · [Research history](docs/pr-chain.md) · [Contribute](CONTRIBUTING.md) · [v0.1.0](https://github.com/ZenithRains/ks-stability-certificates/releases/tag/v0.1.0)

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

The strongest certified ranges are:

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

The [continuous optimization framework](theory/continuum-entropy-optimization.md) studies the complete convex-entropy function class on a fixed comparison rectangle. Its completed BV relaxation attains an optimum and has strong value duality; finite atomic upper bounds converge to that relaxed value. With explicit curvature and Lipschitz caps, finite LP lower and upper bounds converge to the regular optimum. The [research interface](docs/contract-continuum-research.md) specifies exact curvature-kernel replay and its separate review records. The [coupled resolvent density theorem](theory/continuum-regularization-gap.md) proves equality of the regular, absolutely continuous and completed BV optima for every fixed coefficient and comparison rectangle. It preserves each positive margin up to an arbitrarily small loss. Optimization over comparison rectangles and regular maximizing-function attainment remain distinct limit questions.

The [global obstacles](theory/continuum-global-obstacles.md) give an explicit negative-power lower bound for every feasible entropy and an adjoint constraint on each lower signal fiber. The [upper-signal classification and enhanced envelope](theory/continuum-upper-signal-envelope.md) determine the exact reach of positive single-fiber combinations, strengthen the signal constraint using the axis obstacle and reduce its scalar maximum to finitely many certified candidates. The [contact analysis](theory/continuum-contact-equations.md) derives both envelopes, monotone selection conditions, the active-branch ODE, genuine local Puiseux contact branches and exact linear-tail conditions. The [contact-detachment construction](theory/continuum-contact-detachment.md) supplies an exact zero-margin block across the full signal interval on a central density strip: follow the zero-curvature envelope, then detach into a quadratic multiplier. The lower multiplier satisfies the adjoint bound. The [global closure theorem](theory/shifted-global-contact-obstruction.md) settles the extension question on the shifted `alpha=0.915` rectangle: global feasibility forces the potential coefficient to vanish, so positive-potential local branches have no global continuation there.

The [exact continuous-function bounds](theory/continuum-margin-bounds.md) give `0.0000595277 <= P_reg <= 0.000346185406203` on the established `alpha=0.9125` rectangle. On the selected `alpha=0.915` rectangle, an [exact 180-state zero certificate](theory/positive-potential-0915-obstruction.md) proves that the regular, absolutely continuous and completed BV optima all equal zero. The obstruction extends to larger coefficients on every rectangle containing its listed support. Complete rational covers and independent kernel scans establish these bounds. The coefficient record is now `1141/1250`; optimization over admissible rectangles determines the broader method limit.

The [shifted positive-test calibration](theory/shifted-floor-calibration.md) gives sharper eventual comparison rectangles with exact rational interval certificates. At `alpha=0.915` it raises the density floor to `0.5190084425` and lowers the signal ceiling to `1.0446822749`. A new [197-state exact dual and global closure theorem](theory/shifted-global-contact-obstruction.md) determines its entropy optimum: it equals zero. Every weak global C1 entropy has zero potential coefficient and is flat across the central density interval. A two-piece quadratic entropy attains the zero value in a boundary layer. Equality conditions connect the shifted test to a candidate free boundary between density above its floor and a tail touching the floor.

The [mixed-correlation absorption theorem](theory/elliptic-mixed-correlation-absorption.md) characterizes a full family of universally nonnegative elliptic corrections. Its two sign conditions also allow every such correction to be absorbed into the existing signal multiplier. This preserves positive-margin feasibility for the full function class on a fixed rectangle and directs further correlation research toward additional spatial information.

The [finite-piece completeness theorem](theory/finite-piece-continuum-completeness.md) identifies the exact representation limit: arbitrary finite partitions have the same optimal value as the regular, absolutely continuous and completed BV classes. Every positive continuum margin can be approximated with arbitrarily small loss using piecewise constant density curvature and piecewise affine corrected signal derivative. A common logarithmic tangent and a slow cutoff resolve the vanishing quadratic weight at equilibrium. Rational rectangles admit rational realizations.

The [static-comparison and entropy ceiling](theory/static-comparison-entropy-ceiling.md) excludes every `alpha >= 183/200 = 0.915` for the full pipeline initialized by the kernel-square floor and using floor-only static signal reaction bounds, scalar density feedback and the unrestricted positive-potential entropy class. An explicit two-segment density keeps the signal capacity strictly below the barrier value; induction makes every generated rectangle contain the exact zero-dual support. For growth rates at least 9000, the same trial also defeats a static barrier retaining the signal Laplacian. Further progress can use trajectory information or additional joint spatial constraints.

The [shifted positive continuum certificates](theory/shifted-positive-continuum-091295.md) establish strict global margins at `alpha=0.9129` and `0.91295`. At `0.91295`, the mass-one margin is `21113/10000000000`, verified on 1,138 complete Bernstein leaves. The next [degree-twelve construction](theory/shifted-positive-continuum-0913.md) reaches `alpha=0.913` on the specified shifted rectangle, with exact margin `2047/2500000000` and 1,129 complete cover leaves. Together with the static-comparison ceiling, the supremal coefficient for this research pipeline lies in `(0.91301, 0.914]`; every coefficient at or above the upper endpoint is excluded. The accepted PDE coefficient track remains `0.9128` under its frozen contract.

The [parameter-openness theorem](theory/positive-margin-parameter-openness.md) proves quantitative stability under simultaneous changes of alpha and the comparison rectangle. Finite strict shifted-calibration chains have a feasible coefficient interval `(0, alpha_*)`. At its upper boundary, a surviving strict comparison chain forces the continuum entropy value to zero. An exact continuation to `0.91300000001`, with margin `1/1250000`, illustrates the theorem using the existing rectangle.

The [refined static-comparison ceiling](theory/static-comparison-entropy-ceiling-0914.md) lowers the upper bound to `457/500 = 0.914`. A new two-segment capacity trial prevents the feedback chain from crossing its barrier pair, and an exact 269-state zero dual lies inside every resulting rectangle. Every weak globally feasible C1 entropy at or above this coefficient has zero potential coefficient, which settles the positive-potential contact-gluing question throughout that range.

The next [strict global construction](theory/shifted-positive-continuum-091301.md) reaches `alpha=0.91301` with exact normalized margin `611/250000000 = 0.000002444`. Degree-twelve curvature polynomials on 21 density intervals and 15 signal intervals join into a global convex entropy. Independent exact reconstruction verifies all 319 charts and 1,241 complete Bernstein leaves. Together with parameter openness and the refined ceiling, this gives `0.91301 < alpha_* <= 0.914` for finite strict shifted-calibration chains.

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

## Reading guide

| Reader goal | Starting point |
| --- | --- |
| Understand the strongest current results and proof mechanisms | [General-data proof supplement](theory/alpha-search-20261015.md), [one-dimensional proof](theory/one-dimensional-090.md), [main proof TeX](theory/refined_stabilization.tex), [PDF](theory/refined_stabilization.pdf), [analytic audit](docs/reviews/pde-20261015.md) |
| Identify applicable parameters, dimensions and initial data | [Model](docs/model.md), [mathematical contract](docs/contract.md), statements in each milestone |
| Trace the discoveries and failure mechanisms from the beginning | History table below, [complete PR sequence](docs/pr-chain.md) |
| Check acceptance of a fixed candidate | [Verification guide](docs/verification.md), [certificates](certificates/) |
| Improve a result, repair a proof or contribute a counterexample | [Contribution guide](CONTRIBUTING.md), [research priorities](docs/roadmap.md) |

The [literature and method review](docs/literature-and-methods.md) identifies the exact model and theorem scope of prior results. The [positive-potential review](docs/positive-potential-literature.md) attributes established inverse-elliptic energy methods and states the model-specific combination developed here. The [density-floor and piecewise-entropy review](docs/floor-piecewise-literature.md) identifies the primary obstacle-duality, Hilbert-space and polynomial-entropy precedents. The [static density-floor barrier](theory/density-floor-capacity-barrier.md) proves the exact mechanism threshold near 0.95315084229844.

The [dimension-dependent positive-potential criterion](theory/dimension-dependent-potential-criterion.md) gives a further sufficient condition with an explicit Bochner trace penalty. Its whole-space proof permits nonnegative entropy curvature and supplies a concrete coefficient-search problem. The current accepted endpoints are listed above.

## Sources and research sequence

The starting point is the literature criterion $\alpha^2\lambda<16$ for stability at small growth rates. Within that criterion's domain and hypotheses, $\mu>\chi$ satisfies the parameter condition whenever $0<\lambda\le16$. The first milestone [identifies the literature source and spatial domain](milestones/00-literature-small-growth/proof.md): the cited bounded Neumann-domain theorem and the separately recorded conditional whole-space derivation each state their own assumptions.

Subsequent materials come from AI-assisted research on entropy methods, signal comparison, Fourier interactions and finite-time entry on 2026-10-14–15. The original research packages contain TeX, PDFs, coefficients, counterexamples, programs and audit notes. On 2026-10-15, these materials were reconstructed as a sequence of PRs. Historical dates come from preserved source materials or recovered timestamps. Git commit dates record the actual reconstruction time; the ordering of the two parallel research branches is documented in [research provenance](history/README.md).

PRs #1–#15 have been merged into `main` in order. Each milestone preserves its original conclusions and hypotheses, and earlier methods and results remain independently readable.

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
| [verification/](verification/) | Verification receipts, historical replays and review evidence |
| [docs/](docs/) | Model, contract, reviews, contribution guide and research priorities |

## Contributing, attribution and citation

Contribute by improving parameters, simplifying proofs, constructing counterexamples, extending the initial-data class or reviewing an existing argument. State the conclusion, hypotheses, improvement over existing results and reproduction commands in your PR. The [contribution guide](docs/contributing.md) and [PR template](.github/PULL_REQUEST_TEMPLATE.md) give the format and acceptance rules. The [roadmap](docs/roadmap.md) lists current priorities.

The original manuscripts name Ruiyi Zhang as author. Research and repository preparation include material AI assistance. [ATTRIBUTION.md](ATTRIBUTION.md) records authorship, AI collaboration and reconstruction sources; [NOTICE.md](NOTICE.md) records the licensing status of code and mathematical text.

Use [CITATION.cff](CITATION.cff) to cite the project; the current citation version is [v0.1.0](https://github.com/ZenithRains/ks-stability-certificates/releases/tag/v0.1.0). Include the relevant milestone or commit SHA when citing a specific result, and cite original papers for literature results. [Project information](docs/project-information.md) collects the description, topics, attribution and version metadata.
