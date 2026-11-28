# External PDE Review Checklist (1D `0.91301`, Multidimensional Piecewise, and Even-Radial Contracts, 2026-11-28)

- **Arithmetic verification status:** Independently verified in exact rational arithmetic (and pure standard-library `Fraction` replays) on the respective branches.
- **External PDE review status:** `pde_reviewed: false` across all three items (strictly pending human domain-expert review; no automatic promotion to a reviewed theorem).

## Scope of items awaiting external PDE review

All three families concern the normalized whole-space logistic Keller–Segel system
$$u_t = \Delta u - \alpha \lambda \nabla \cdot (u \nabla v) + \lambda u(1 - u), \qquad v = (I - \Delta)^{-1} u = Bu$$
on $\mathbb{R}^d$, with arbitrary $\lambda > 0$ and general positive data $u_0 \in BUC(\mathbb{R}^d)$ with $\inf_{\mathbb{R}^d} u_0 > 0$.

1. **Conditional whole-space stabilization contracts (Phase 1 & Phase 2 sibling branches):** Under the explicit contract hypothesis that $(u, v)$ is a global bounded classical solution, each sibling contract states conditional uniform exponential stabilization $\|u(t) - 1\|_\infty + \|v(t) - 1\|_{W^{1,\infty}} \le C e^{-\omega t}$ ($t \ge 1$) for all $0 < \alpha \le \alpha_{\max}$ in its stated dimension range.
2. **Prospective analytic bridge (1D `0.91301` continuum-feasibility witness on `main`):** The `91301/100000` record on `main` establishes continuum entropy feasibility on a verified seven-stage shifted comparison rectangle; its source (`docs/reviews/shifted-positive-091301-20261016.md`) expressly reserves general-data PDE stabilization for a separate accepted PDE coefficient contract.

| Family / Contract | Branch / Location | Dimension range | Exact $\alpha_{\max}$ | Scope & Status |
| --- | --- | --- | --- | --- |
| 1D shifted-positive continuum witness | `main` (`theory/shifted-positive-continuum-091301.md`) | $d = 1$ | `91301/100000` (`0.91301`) | Continuum-feasibility witness (prospective PDE bridge); `pde_reviewed: false` |
| `ks-joint-entropy-piecewise-multidim-v1` | `research/generalized-odd-all-d-20261128` (`099c71d`) | All $d \ge 1$; $d \le 3, 5, 7, 9$ | `783/1000`, `1711/2000`, `417/500`, `411/500`, `1629/2000` | Conditional whole-space contract; `algebra-certified`, `pde_reviewed: false` |
| `ks-joint-entropy-even-radial-v1` | `research/even-radial-d2-d4-20261128` (`477f857`) | $d \le 2$; $d \le 4$ | `437/500`, `843/1000` | Conditional whole-space contract; `algebra-certified`, `pde_reviewed: false` |

---

## Four shared analytic PDE obligations for external review

1. **Whole-space eventual comparison rectangle $[a, M] \times [a, V]$ and dimension/parameter descent:**
   - For the two sibling contracts (`piecewise-multidim-v1` and `even-radial-v1`): verify the passage from the pointwise quadratic signal lower bound $\mathcal{Q}_\alpha(x) \ge K v(x)^2$ (with strict margins $K > 1/V$, $K > \alpha/(1 - (1 - \alpha)a)$, $M > (1 - \alpha a)/(1 - \alpha)$) to eventual containment $(u(x, t), v(x, t)) \in [a, M] \times [a, V]$ for all $x \in \mathbb{R}^d$ and $t \ge T_0(u_0)$ on the unbounded space $\mathbb{R}^d$ without assuming attainment of spatial extrema.
   - Verify dimension descent ($1 \le d \le D$ via constant extension in extra coordinates and resolvent heat-semigroup marginalization) and smaller-$\alpha$ descent ($0 < \alpha' \le \alpha_{\max}$ via affine signal descent and scaling $(c, G) \mapsto (\theta c, \theta G)$ with $\theta = \alpha' / \alpha_{\max}$).
   - For the prospective 1D `0.91301` promotion interface (`verification/continuum-20261016/shifted-positive-091301/`): verify the seven-stage shifted-floor comparison chain (which uses stage-dependent shifted capacities rather than a single global $K$) and its passage from finite-step strict margins to eventual rectangle entry.

2. **Radial Bessel Hessian integration by parts and Jensen–Riccati lower bounds ($d \ge 2$):**
   - Verify rotational averaging of $v(x + \cdot)$ to $f(r)$ ($f(0) = v(x)$, $f'(0) = 0$) and convexity of $|\nabla v|^2$, $(\Delta v)^2$, $|D^2 v|^2$.
   - Verify vanishing of the origin and infinity boundary terms in both the primal radial Hessian integration by parts ($(D - 1)(1 - \alpha) w_D (f')^2 / r \to 0$, including the logarithmic case $w_2(r) = r \mathrm{K}_0(r) = O(r|\log r|)$ with $f'(r) = O(r)$) and the generalized dual point evaluation $f(0) = \int_0^\infty w_D(\mathfrak{g} f'' + \mathfrak{s} f' + \mathfrak{q} f)\,dr$ (requiring full divisibility $W_D \mid N$ in odd $D \in \{3, 5, 7, 9\}$ and origin cancellation $s_0(0) = 2(g_0'(0) - \beta)$ in even $D \in \{2, 4\}$).
   - Verify the backward Riccati ODE comparison for $L_D \ge \ell_D$ ($D \in \{2, 4\}$) and the 96-panel Jensen integral lower bounds $e^r \mathrm{K}_0(r) \ge A_2(r)$, $e^r \mathrm{K}_1(r) \ge A_4(r)$.

3. **Weak chain rule at piecewise $C^{1,1}$ knots and localized $F = 0$ (or 1D shifted-positive) energy identity:**
   - Verify the time-differentiation and integration-by-parts identities for piecewise $C^{1,1}$ convex density entropies $h(u)$ and continuous, globally Lipschitz, piecewise-smooth signal multipliers $G(v)$ (where $h''$ and $G'$ have finite jump discontinuities at the rational knots, justifying the gradient chain rules via vanishing gradients almost everywhere on the knot level sets and smooth approximation).
   - Verify the localized weighted energy identity for $\mathcal{E}_y(t) = \int_{\mathbb{R}^d} \phi_y(x) \big[h(u) + \frac{c}{2}(u - 1)(v - 1)\big]\,dx$ with exponentially decaying weight $\phi_y(x) = e^{-\varepsilon \sqrt{1 + |x - y|^2}}$, specifically:
     - Elliptic expansion of $\frac{c}{2}\int \phi_y (u - 1)(v - 1)$ into $\frac{c}{2}\int \phi_y\big((v - 1)^2 + |\nabla(v - 1)|^2\big)$ plus $O(\varepsilon)$ weight-flux terms;
     - Uniform $O(\varepsilon)$ bounds on all weight-gradient commutators (from diffusion, chemotaxis, signal multiplier $G(v)$, and resolvent $B$) against the dissipative norms so they are absorbed into the strict margins $\delta, h_0, m_0 > 0$ for sufficiently small $\varepsilon > 0$ independent of the translation center $y \in \mathbb{R}^d$.
   - For the prospective 1D `0.91301` bridge: additionally verify the 1D shifted-positive identity $\int \phi_y u (v_x)^2 = \int \phi_y v (v_x)^2 + O(\varepsilon)$ (using $u = v - v_{xx}$ and integrating $(v_x)^2 v_{xx} = \frac{1}{3}((v_x)^3)_x$ by parts against $\phi_y$).

4. **Passage from translated weighted energy decay to uniform $L^\infty \times W^{1,\infty}$ exponential decay:**
   - Verify equivalence of $\sup_{y \in \mathbb{R}^d} \mathcal{E}_y(t)$ with $\sup_{y \in \mathbb{R}^d} \int \phi_y \big((u - 1)^2 + (v - 1)^2 + |\nabla v|^2\big)\,dx$ on $[a, M] \times [a, V]$ using $h'' \ge h_0 > 0$, $c \ge 0$, and (including when $c = 0$) the weighted elliptic estimate controlling $v - 1$ and $\nabla v$ by $u - 1$.
   - Verify that uniform parabolic regularity bounds on $t \ge T_0$ (from eventual rectangle containment $[a, M] \times [a, V]$ starting at $T_0$ and elliptic regularity for $v = Bu$) together with positive-time regularity and the assumed global bound covering $[1, T_0]$ convert uniform exponential decay of $\sup_y \mathcal{E}_y(t)$ into $\|u(t) - 1\|_\infty + \|v(t) - 1\|_{W^{1,\infty}} \le C e^{-\omega t}$ ($t \ge 1$).
