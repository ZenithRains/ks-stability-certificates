# Time-window dissipation: primary-source audit

Date: 2026-10-26. Research increment: R11. This is a literature audit and a map of candidate methods, not a proof of the global stabilization target.

The project model, in reaction time, is

\[
u_\tau=\varepsilon\Delta u-\alpha\nabla\cdot(u\nabla v)+u(1-u),
\qquad v=(I-\Delta)^{-1}u,
\qquad \varepsilon=\lambda^{-1},\quad 0<\alpha<1.
\]

The target concerns every fixed positive \(\varepsilon\), all bounded uniformly continuous initial densities with positive spatial infimum, and uniform convergence on the whole space. Parameters called alpha, mu, or lambda in the sources below have different meanings; each comparison uses the equations, not the parameter names.

## Outcome of this search

The primary sources inspected here do not supply the exact whole-space, arbitrary-growth, all-\(\alpha<1\) stabilization theorem. The useful new connection is the theory of extended dissipative systems: it converts a local energy balance into quantitative long-time flux and dissipation estimates even when total energy is infinite. Its hypotheses identify a concrete missing structural estimate for our PDE. A bounded-domain optimal-transport construction supplies a different useful lesson: separate decreasing substep energies need not produce a decreasing functional for the combined evolution.

This is a conclusion about the inspected sources, not an exhaustive priority claim. Search families included whole-space logistic stabilization, strictly positive entire solutions, time-averaged dissipation, zero-diffusion chemotaxis, unbalanced transport, and 2025–2026 stabilization papers. Primary articles were used for all theorem statements; aggregator snippets were only discovery aids.

## Six sources and their exact relevance

### 1. Salako–Shen, strictly positive entire solutions

R. B. Salako and W. Shen, *Parabolic-elliptic chemotaxis model with space-time dependent logistic sources on R^N. II. Existence, uniqueness, and stability of strictly positive entire solutions*, arXiv:1801.05310v2 (2018).

Primary text: <https://arxiv.org/html/1801.05310v2>.

Their model is \(u_t=\Delta u-\chi\operatorname{div}(u\nabla v)+u(a-bu)\), \(-\Delta v+\ell v=m u\), with space-time dependent positive bounded \(a,b\). Under \(b_{\inf}>\chi m\), Theorem 1.2(i) recalls positive upper and lower bounds along each strictly positive BUC trajectory, and Theorem 1.4 gives a strictly positive entire solution. Theorem 1.5 imposes a stronger small-sensitivity condition for uniqueness and exponential stability; for homogeneous logistic coefficients the explicitly supplied range is \(\chi m/b<1/2\). Its proof uses an eventual comparison iteration for a ratio with an entire solution.

Use: justify fixed positive trajectory bounds and compare the entire-trajectory strategy with an established method. The existence result at ratio below one does not establish uniqueness or global attraction there.

### 2. Salako–Shen–Xue, spatial spreading

R. B. Salako, W. Shen and S. Xue, *Can chemotaxis speed up or slow down the spatial spreading in parabolic-elliptic Keller-Segel systems with logistic source?*, arXiv:1901.00045v2 (2019).

Primary text: <https://arxiv.org/pdf/1901.00045>.

For the same general coefficient model, \(b>\chi m\) and signal degradation \(\ell\ge a\) yield Fisher–KPP spreading speed \(2\sqrt a\). This is a propagation statement. Theorem 1.1(2), equation (1.6), additionally assumes \(b>2\chi m\) to obtain convergence to the positive constant behind the spreading front. Theorem 1.3(2) likewise retains that stronger condition for convergence behind exponential-tail fronts.

Use: this source prevents a misleading inference from an all-ratio-below-one spreading theorem to an all-ratio-below-one stabilization theorem. Its translated-limit arguments are relevant to detecting nonconstant entire limits, but the uniqueness input remains stronger than the project's target.

### 3. Chen–Ruau–Shen, current bounded-domain stabilization criteria

L. Chen, I. Ruau and W. Shen, *Chemotaxis models with signal-dependent sensitivity and a logistic-type source, II: Persistence and stabilization*, arXiv:2604.02599v2, revised 2026-10-07.

Primary text: <https://arxiv.org/html/2604.02599v2>.

This paper studies a smooth bounded Neumann domain. Its v2 canonical logistic model has unit linear growth and unit signal degradation, mobility \(u^m/(1+v)^b\), reaction \(u-u^{1+p}\), and production \(u^g\). For the standard case \(m=p=g=1,b=0\), Theorem 2.3 and Remark 2.2 recover sensitivity below four by entropy, and below one half by rectangle comparison. The authors attribute the former constant-sensitivity entropy threshold to He–Zheng and Xiang. Their density entropy becomes \(\int(u-1-\log u)\) when \(m=1\).

Use: an up-to-date near-neighbor for Lyapunov, gradient-estimate and rectangle methods. The unit-growth bounded-domain specialization does not settle arbitrary growth on the whole space. The paper's symbol alpha is a reaction exponent, not the project's chemotaxis/damping ratio.

### 4. Kang–Kim–Seo, transport/reaction splitting

K. Kang, H. K. Kim and G. Seo, *Bounded weak solutions for Keller-Segel equations with generalized diffusion and logistic source via an unbalanced optimal transport splitting scheme*, arXiv:2401.08188v5 (2026 version).

Primary text: <https://arxiv.org/html/2401.08188v5>.

Theorem 1.5 constructs bounded weak solutions on strictly convex smooth bounded domains, using a Wasserstein transport step and a Fisher–Rao reaction step. For quadratic logistic damping, its sensitivity threshold equals the quadratic damping coefficient. Thus the familiar ratio-below-one regime appears in the existence/boundedness theorem.

The discussion following the Fisher–Rao step, in Section 3.2, explicitly separates the decreasing reaction-step energy from the full splitting sequence: the transport step need not decrease that reaction energy. The paper does not derive the project's all-data stabilization conclusion from a common decreasing energy.

Use: test a proposed transport/reaction temporal compensation against the actual cross-step defect. A useful new result would estimate that defect over a full cycle or window.

### 5. Gallay–Slijepčević, extended dissipative systems

T. Gallay and S. Slijepčević, *Distribution of Energy and Convergence to Equilibria in Extended Dissipative Systems*, arXiv:1212.1573; author's version dated 2013, published in J. Dynam. Differential Equations 27 (2015), 653–682.

Primary text: <https://www-fourier.univ-grenoble-alpes.fr/~gallay/eds.pdf>.

The structural assumptions are a nonnegative energy density and dissipation obeying

\[
\partial_t e=\operatorname{div}f-d,
\qquad d\ge0,
\qquad |f|^2\le b(e)d.
\]

The theory bounds time-integrated energy flux and then the dissipation in a spatial region over a long time interval. In dimensions at most two, relatively compact trajectories approach the equilibrium set in a quantified time-average sense. The framework permits infinite total energy.

Use: it directly motivates a bad-time occupation estimate for bounded whole-space states. Applying it requires proving its energy/flux hypotheses for this KS model. Its time-average local conclusion alone does not give a time when the entire whole-space uniform norm is small.

### 6. Gallay–Slijepčević, a stronger relaxation example

T. Gallay and S. Slijepčević, *Diffusive relaxation to equilibria for an extended reaction-diffusion system on the real line*, arXiv:2106.15137 (2021).

Primary text: <https://arxiv.org/pdf/2106.15137>.

The system describes the reversible reaction \(A\leftrightarrow2B\) on the line, with positive possibly unequal diffusion coefficients and bounded nonnegative initial data. Propositions 1.1–1.2 estimate spatial derivatives and the chemical-equilibrium defect; Corollary 1.3 gives convergence on bounded intervals to the manifold of homogeneous chemical equilibria. The proof uses localized entropy and additional system-specific structure. The introduction distinguishes time-average closeness from full quasiconvergence and notes that the general extended-dissipation framework alone need not imply the latter.

Use: a model for the extra step needed after an occupation-time estimate. The reaction system and equilibrium manifold differ from KS, so its explicit rates do not transfer automatically.

## Research decisions supported by the comparison

1. Seek an exact local balance with an identifiable temporal defect. A positivity proof for the complete window is the main potential advance; adding known entropy, Fisher-information, or splitting terminology does not supply that proof.
2. On a fixed torus, finite total energy makes a global window estimate meaningful directly. On the whole space, the corresponding estimate must be uniform over spatial centers, and the argument must synchronize local good times before invoking the existing uniform-norm local basin.
3. Separate three targets: disappearance of a particular growth episode; small occupation density of growth times; a full-window net contraction. The earlier real-PDE decrease-to-growth construction makes their distinction material.
4. A novelty claim should identify the specific equation-level cancellation, quantitative boundary crossing, or parameter-uniform theorem. Entire-solution reduction, generalized Fisher information, and separate transport/reaction gradient steps all have substantial precedents.

No new all-data coefficient endpoint follows from this audit. It identifies a precise positive target: a center-uniform, full-window defect estimate strong enough to force entry into the existing local attraction basin.
