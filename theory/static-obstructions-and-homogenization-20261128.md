# Static Obstructions, Real-Profile Homogenization Ceilings, and Homogenized Dynamical Collapse (2026-11-28)

## Scope and claim classification

This note records four exact negative/pruning results for single-time Lyapunov criteria on the normalized logistic Keller–Segel system
$$u_t = \Delta u - \alpha \lambda \nabla \cdot (u \nabla v) + \lambda u(1 - u), \qquad v = (I - \Delta)^{-1} u = Bu, \qquad 0 < \alpha < 1,\; \lambda > 0,$$
together with one exact ODE dynamical-contraction identity contrasting the fixed-weight constant-$v$ oscillation model against single-time dissipation. All four obstructions are **negative results** delineating limits of single-time static relaxations (in particular proving exact rational real-profile homogenization ceilings at 1D $\alpha = 23/25 = 0.920$ and all-$d$ $\alpha = 159/200 = 0.795 < 0.80$); no new general-data PDE stability coefficient is claimed here (`pde_reviewed: false`).

---

## Theorem 1: Linear-Moment Dilution Obstruction

**Statement.** Assume the comparison rectangle satisfies the interior equilibrium condition $0 < a < 1 < \min(M, V)$, and let $J : [a, M] \times [a, V] \to \mathbb{R}$ be any continuous integrand vanishing to order $\ge 2$ at $(1, 1)$ (so $|J(s, r)| \le C W(s, r)$ near $(1, 1)$, where $W(s, r) = (s - 1)^2 + (r - 1)^2$). Adding the linear moment constraints
$$\mathbb{E}_\mu\big[u(1 - u)\big] = 0, \qquad \mathbb{E}_\mu\big[u - v\big] = 0$$
to the static measure relaxation over probability measures $\mu$ on $[a, M] \times [a, V]$ with $\mathbb{E}_\mu[W] > 0$ does not change the infimal dissipation ratio:
$$\inf_{\substack{\mu,\; \mathbb{E}_\mu[W] > 0 \\ \mathbb{E}_\mu[u(1 - u)] = 0,\; \mathbb{E}_\mu[u - v] = 0}} \frac{\mathbb{E}_\mu[J]}{\mathbb{E}_\mu[W]} = \inf_{\mu,\; \mathbb{E}_\mu[W] > 0} \frac{\mathbb{E}_\mu[J]}{\mathbb{E}_\mu[W]}.$$

*Context.* On a periodic torus $\mathbb{T}_L$, $\mathbb{E}[u - v] = 0$ holds at every time, while $\mathbb{E}[u(1 - u)] = 0$ holds at stationary states or in long-time Cesàro averages of bounded trajectories (at a general single time it equals the reaction-time derivative of the spatial mean; see PR #74).

**Proof.** Let $\nu$ be any probability measure on $[a, M] \times [a, V]$ with $\mathbb{E}_\nu[W] > 0$, and set $c_1 = \mathbb{E}_\nu[u(1 - u)]$ and $c_2 = \mathbb{E}_\nu[u - v]$. For small $\theta > 0$, define the diluted probability measure
$$\mu_\theta = \theta \nu + (1 - \theta) \delta_{(1 + \varepsilon_1, 1 + \varepsilon_2)},$$
where $\varepsilon_1, \varepsilon_2 = O(\theta)$ solve $(1 - \theta)(-\varepsilon_1 - \varepsilon_1^2) + \theta c_1 = 0$ and $(1 - \theta)(\varepsilon_1 - \varepsilon_2) + \theta c_2 = 0$ (explicitly $\varepsilon_1 = \theta c_1 + O(\theta^2)$, $\varepsilon_2 = \theta(c_1 + c_2) + O(\theta^2)$). Because $1 \in (a, \min(M, V))$ is strictly interior, $(1 + \varepsilon_1, 1 + \varepsilon_2) \in [a, M] \times [a, V]$ for all sufficiently small $\theta > 0$, and $\mu_\theta$ satisfies both moment equalities identically. Since both $J$ and $W$ vanish to order $\ge 2$ at $(1, 1)$, the atom contributes $(1 - \theta) O(\theta^2) = O(\theta^2)$ to both $\mathbb{E}_{\mu_\theta}[J]$ and $\mathbb{E}_{\mu_\theta}[W]$. Dividing by $\theta$ and sending $\theta \to 0^+$ yields
$$\lim_{\theta \to 0^+} \frac{\mathbb{E}_{\mu_\theta}[J]}{\mathbb{E}_{\mu_\theta}[W]} = \frac{\mathbb{E}_\nu[J]}{\mathbb{E}_\nu[W]}.$$
Since this holds for every trial measure $\nu$ with $\mathbb{E}_\nu[W] > 0$, the constrained and unconstrained infima coincide. $\square$

---

## Theorem 2: Bregman Domination of Jensen Resolvent Inequalities

**Statement.** Let $d \ge 1$, assume $V \le M$ (so $[a, V] \subseteq [a, M]$), let $\psi : [a, M] \to \mathbb{R}$ be convex and $C^1$ with $\psi(1) = \psi'(1) = 0$, and consider smooth solutions $(u, v = Bu)$ on $\mathbb{T}_L^d$ (or on $\mathbb{R}^d$ with convergent integrals and vanishing boundary flux). The integral Jensen resolvent inequality $\int (\psi(u) - \psi(v))\,dx \ge 0$ (which follows from $\psi(Bu) \le B[\psi(u)]$ and $\int B f = \int f$) is pointwise weakly dominated by the elliptic signal multiplier $\int \psi'(v)(u - v)\,dx \ge 0$ (which equals $\int \psi''(v)|\nabla v|^2\,dx \ge 0$ for $\psi \in C^{1,1}$, and is nonnegative for general convex $C^1$ $\psi$ by smooth convex mollification). Consequently, subtracting nonnegative combinations of Jensen resolvent gaps $\psi(u) - \psi(v)$ inside any static $(u, v)$ criterion that already admits monotone multipliers $G = \psi'$ yields zero improvement in any dimension.

**Proof.** By convexity of $\psi$, the Bregman divergence satisfies
$$D_\psi(u \,\|\, v) := \psi(u) - \psi(v) - \psi'(v)(u - v) \ge 0 \qquad \forall (u, v) \in [a, M] \times [a, V],$$
with equality at $u = v$ or along affine stretches of $\psi$. Subtracting $\psi(u) - \psi(v)$ from the dissipation integrand therefore yields a pointwise weakly smaller lower bound than subtracting $G(v)(u - v)$ with the monotone multiplier $G = \psi'$:
$$-\big(\psi(u) - \psi(v)\big) = -\psi'(v)(u - v) - D_\psi(u \,\|\, v) \le -\psi'(v)(u - v). \qquad \square$$

---

## Theorem 3: Local Boundary-Layer Obstruction for Non-Separable Signal-Coupled Entropies

**Statement.** Consider augmenting a Lyapunov density by a $C^{1,1}$ non-separable term $\Psi_{\rm ex}(u, v) = A(v)(u - 1) + b(v)$ supported on $v \in [r_0, V]$ ($1 \le r_0 < V$, $A(r_0) = A'(r_0) = b(r_0) = b'(r_0) = 0$):
1. **Separately jointly convex $\Psi_{\rm ex}$ (degenerate subclass):** If $\Psi_{\rm ex}$ itself is required to be jointly convex on $[a, M] \times [r_0, V]$, its Hessian has $(u, u)$-entry $0$ and mixed entry $A'(v)$, forcing $A' \equiv 0$, hence $A \equiv 0$ and $b$ convex nondecreasing. Under the comparison-based lower bound $\mathcal{Q}_\alpha \ge K v^2$ substituted into the reaction dissipation $+\partial_v \Psi_{\rm ex}(\mathcal{Q}_\alpha - v)$ on $V = 1/K$, the resulting increment $-b'(r) K r(1/K - r) \le 0$ is everywhere nonpositive and is pruned directly.
2. **Total-density convexity with $A' \le 0$ (local boundary-layer obstruction):** If instead only the *total* density $h(u) + \Psi_{\rm ex}(u, v)$ is jointly convex, with $A'(v) \le 0$ (so chemotaxis contributes $\alpha \lambda u A'(v)|\nabla v|^2 \le 0$ to the energy derivative, i.e., nonnegative to dissipation, while diffusion introduces a mixed $u_x v_x$ term) and $\partial_v \Psi_{\rm ex}(u, v) = A'(v)(u - 1) + b'(v) \ge 0$ for all $u \in [a, M]$ so that $\mathcal{Q}_\alpha \ge K v^2$ may be substituted pointwise into the comparison-based reaction dissipation lower bound, then on the exact boundary $V = 1/K$ no nontrivial bounded $A \le 0$ can keep the added comparison-bound dissipation increment $J_{\rm ex}(a, r)$ nonnegative throughout $(r_0, 1/K)$.

**Proof of (2).** Nonnegativity of $\partial_v \Psi_{\rm ex}$ at $u = M$ forces $b'(r) \ge -A'(r)(M - 1) = |A'(r)|(M - 1)$, whence at $u = a$, $\partial_v \Psi_{\rm ex}(a, r) \ge |A'(r)|(M - a)$. Substituting $\mathcal{Q}_\alpha \ge K r^2$ into the added reaction dissipation yields the comparison-based upper bound at $(a, r)$:
$$J_{\rm ex}(a, r) \le a(1 - a)|A(r)| - (M - a)|A'(r)| K r\left(\frac{1}{K} - r\right).$$
Let $\theta := \frac{a(1 - a)}{M - a} \in (0, 1)$. If $J_{\rm ex}(a, r) \ge 0$ throughout $(r_0, 1/K)$, then writing $y(r) = -A(r) \ge 0$ gives
$$y'(r) \le \frac{\theta}{K r (1/K - r)} y(r) \implies \frac{d}{dr}\!\left(y(r) \left(\frac{1/K - r}{r}\right)^\theta\right) \le 0$$
on $(r_0, 1/K)$. Since $y(r_0) = 0$ and $y \ge 0$, this forces $y \equiv 0$ on $[r_0, 1/K]$. Thus every nontrivial choice necessarily produces a negative comparison-bound increment $J_{\rm ex}(a, r) < 0$ somewhere on the boundary strip $(r_0, 1/K)$. (Note: because existing positive slack in the baseline integrand could in principle absorb a small negative increment, inferring a global ceiling requires testing the full augmented integrand directly rather than $J_{\rm ex}$ alone.) $\square$

---

## Theorem 4: Exact Real-Profile Constant-$v$ Homogenization Ceilings (1D `23/25` and All-$d$ `159/200`)

**Motivation.** The static ceiling at $\alpha = 457/500 = 0.914$ (PR #58) uses a free probability measure $\mu(s, r)$ whose mean resolvent mismatch is nonzero ($\mathbb{E}_\mu[u - v] \approx -0.1895$ under `D_weight`, or $-0.002704$ under the probability-normalized weights $y_i / \sum_j y_j$, where $y_i = \texttt{D\_weight}_i / W_i$), leaving open whether restricting to **realizable spatial profiles** $u(x) \in [a, M]$ with $v = B u \in [a, V]$ (where arbitrary nonlocal spatial identities of $B$ hold identically) could yield a uniform positive single-time margin for the $(h, c)$ functional past `0.920` in 1D or `0.795` (`< 0.80`) in all-$d$.

**Growing-period macro-plateau realization and order of limits.** Consider finitely many two-level pairs $\{(s_{1,k}, s_{2,k}, r_k, p_k)\}_{k=1}^N$ with $a \le s_{1,k} < r_k < s_{2,k} \le M$, $a \le r_k \le V$, $p_k = (s_{2,k} - r_k)/(s_{2,k} - s_{1,k}) \in (0, 1)$ (exact conditional balance $p_k s_{1,k} + (1 - p_k) s_{2,k} = r_k$), and positive weights $y_k > 0$ normalized so $\sum_k y_k W_k = 1$ (set $Y := \sum_k y_k$). To realize this mixture by smooth periodic profiles in every dimension $d \ge 1$:
1. First shrink all levels slightly toward $1$ by $(1 - \eta_m)$ ($\eta_m \downarrow 0$) so the shrunk means $r_{k,m} = 1 + (1 - \eta_m)(r_k - 1)$ and shrunk density values $s_{i,k,m}$ lie strictly inside $[a + \kappa \eta_m, V - \kappa \eta_m]$ and $[a + \kappa \eta_m, M - \kappa \eta_m]$ (for a fixed $\kappa > 0$), including for rows with $r_k = V$ or $s_{1,k} = a$.
2. On a growing 1D torus $\mathbb{T}_{L_m}$ ($L_m \to \infty$), concatenate macroscopic blocks of lengths proportional to $y_k / Y$, each tiled by an integer number of complete fine cells of period $\varepsilon_m = o(\eta_m)$ oscillating between $(s_{1,k,m}, s_{2,k,m})$ with volume fraction $p_k$, and then convolve with a nonnegative mollifier of width $\ll \varepsilon_m$. Constant extension in the remaining $d - 1$ coordinates yields smooth periodic profiles $u_m \in [a, M]$ on $\mathbb{T}_{L_m}^d$.
3. **Global rectangle containment across interfaces and interior convergence:** Decompose the unmollified density as $\tilde u_m = \bar u_m + \tilde\phi_m$, where $\bar u_m$ is the piecewise-constant step function taking the shrunk block mean $r_{k,m} \in [a + \kappa\eta_m, V - \kappa\eta_m]$ on block $k$ and $\tilde\phi_m$ has zero mean on every complete fine cell. By positivity and unit mass of $B$, $B\bar u_m \in [a + \kappa\eta_m, V - \kappa\eta_m]$ globally everywhere (including across all block interfaces), while $\tilde\phi_m$ admits a global periodic primitive of size $O(\varepsilon_m)$, so integration by parts against the 1D Yukawa kernel $\frac{1}{2}e^{-|x|}$ gives $\|B\tilde\phi_m\|_\infty + \|\nabla B\tilde\phi_m\|_\infty = O(\varepsilon_m)$. Since $\varepsilon_m = o(\eta_m)$ and mollification preserves both convexity bounds and the $O(\varepsilon_m)$ fluctuation estimate, $v_m = B u_m \in [a, V]$ holds **globally everywhere** on $\mathbb{T}_{L_m}^d$ for all sufficiently large $m$. Moreover, at distance $d_x$ from the block interfaces inside block $k$, exponential kernel decay gives $v_m(x) = r_{k,m} + O(\varepsilon_m + e^{-d_x})$ and $|\nabla v_m(x)| = O(\varepsilon_m + e^{-d_x})$, confining inter-block transition layers to a vanishing volume fraction $O(\log L_m / L_m)$ of the torus.

For any fixed smooth profile $(u_m, v_m = B u_m)$, the reaction-time derivative of $\mathcal{E}(u_m) = \int \big[h(u_m) + \frac{c}{2}(u_m - 1)(v_m - 1)\big]\,dx$ ($h \in C^2$, or $h \in C^{1,1}$ via the weak chain rule, with $h(1) = h'(1) = 0$, $h'' \ge 0$, $c \ge 0$) has dissipation
$$-\frac{1}{\lambda}\frac{d\mathcal{E}}{dt} = \int J_0(u_m, v_m)\,dx - c\alpha \int u_m |\nabla v_m|^2\,dx + \lambda^{-1}\int \big(h''(u_m)|\nabla u_m|^2 + c \nabla u_m \cdot \nabla v_m\big)\,dx,$$
where $J_0(s, r) = s(s - 1) h'(s) - \alpha H(s)(s - r) + c s(s - 1)(r - 1)$ (and every fixed continuous multiplier $G(v_m)(u_m - v_m)$ has zero limiting **spatial average** by conditional balance and vanishing interface volume fraction). Taking $\lambda \to \infty$ first for each fixed smooth profile $m$ eliminates the $\lambda^{-1}$ diffusion term, and then sending $m \to \infty$ ($\varepsilon_m = o(\eta_m)$, $\eta_m \to 0$, $L_m \to \infty$) yields spatial average $W$-mass $1/Y$ and spatial-average reaction–taxis dissipation $D_{\rm homog}(h, c) / Y$, where
$$D_{\rm homog}(h, c) = \sum_{k=1}^N y_k \Big[ p_k J_0(s_{1,k}, r_k) + (1 - p_k) J_0(s_{2,k}, r_k) \Big].$$

**Theorem 4 (Exact Rational Homogenization Ceilings).**
Pure standard-library `Fraction` verification (`verification/beyond-0914-20261128/verify_phase3_theorems.py`) certifies two explicit finite constant-$v$ two-level homogenization duals (`verification/beyond-0914-20261128/homogenization_duals.json`):
1. **1D at $\alpha = 23/25 = 0.920$** inside the strictly conservative rectangle $[a_{\rm cons}, M_{\rm cons}] \times [a_{\rm cons}, V_*]$ built from PR #58's certified lower bound on generated signal ceilings $V_* = 10445253169/10^{10}$ ($a_{\rm cons} = (1 - \alpha V_*)/(1 - \alpha)$, $M_{\rm cons} = (1 - \alpha a_{\rm cons})/(1 - \alpha)$): **31 explicit rational pairs** with $s \in [61/125, 1171/1000]$, exact $p_k s_{1,k} + (1 - p_k) s_{2,k} = r_k$, exact $W$-mass $1$, **all 64 one-sided continuum density hinge traces $\le 0$** (60 strictly negative), and potential trace $< -8.19 \times 10^{-4} < 0$.
2. **All-$d$ at $\alpha = 159/200 = 0.795 < 0.80$** inside the strictly conservative square-capacity rectangle with $K_{\rm hi} = 160661/200000 = 803305/10^6 > \frac{1 + \sqrt{1 - \alpha^2}}{2}$ ($4 K_{\rm hi}^2 - 4 K_{\rm hi} + \alpha^2 = 6921/10^{10} > 0$, $V = 200000/160661$): **39 explicit rational pairs** with $s \in [332200/6587101, 1381/1000]$, exact $p_k s_{1,k} + (1 - p_k) s_{2,k} = r_k$, exact $W$-mass $1$, **all 82 one-sided continuum density hinge traces $\le 0$** (79 strictly negative), and potential trace $< -2.57 \times 10^{-4} < 0$.

**Consequence and exact scope.** For every $C^{1,1}$ convex entropy $h$ ($h(1) = h'(1) = 0$) and every $c \ge 0$, $D_{\rm homog}(h, c) \le 0$ at 1D $\alpha = 23/25$ and all-$d$ $\alpha = 159/200$ (and upward within each comparison mechanism via monotone 1D capacity bounds or decreasing all-$d$ square capacity, scaling $c \mapsto (\alpha_0/\alpha) c$ and using $R \ge 0$). Hence no single-time spatial identity of $v = Bu$ (which holds automatically on every smooth profile in the sequence) can produce a uniform positive single-time margin for the fixed $(h, c)$ energy across all smooth profiles in those comparison rectangles for arbitrarily large $\lambda$. Different Lyapunov functionals, tighter dynamically accessible profile classes, fixed short torus periods, and $\lambda$-dependent diffusion criteria fall outside this exclusion.

---

## Proposition 5: Exact Log-Ratio Collapse in the Fixed-Weight Constant-$v$ ODE Model

**Statement.** In contrast to the adverse single-time $(h, c)$ entropy traces above, consider the fixed-weight discrete reaction–taxis ODE model for finitely many positive density levels $s_i(\tau) > 0$ with fixed positive weights $p_i > 0$ ($\sum_i p_i = 1$) and mean $r(\tau) = \sum_i p_i s_i(\tau)$:
$$\dot s_i = s_i\big(1 - (1 - \alpha) s_i - \alpha r(\tau)\big), \qquad 0 < \alpha < 1.$$
Then for every pair of levels:
$$\frac{d}{d\tau} \log\!\left(\frac{s_2(\tau)}{s_1(\tau)}\right) = -(1 - \alpha)\big(s_2(\tau) - s_1(\tau)\big).$$
Consequently, ordering of $s_{\min}(\tau)$ and $s_{\max}(\tau)$ is preserved, the evolving ratio $s_{\max}(\tau)/s_{\min}(\tau)$ is nonincreasing and bounded above by $C := s_{\max}(0)/s_{\min}(0)$ (giving $r \le C s_{\min}$ and $\dot s_{\min} \ge s_{\min}[1 - (1 - \alpha + \alpha C) s_{\min}]$, hence a uniform positive lower bound $s_{\min}(\tau) \ge a_0 > 0$, while a scalar logistic upper bound controls $s_{\max}$), and $\log(s_{\max}/s_{\min})$ decays exponentially at rate at least $(1 - \alpha) a_0 > 0$ for **all** $0 < \alpha < 1$. Moreover, averaging the ODE gives
$$\dot r = r(1 - r) - (1 - \alpha)\operatorname{Var}_p(s),$$
so exponentially decaying $\operatorname{Var}_p(s)$ drives $r(\tau) \to 1$ exponentially for every $0 < \alpha < 1$.

*PDE caveat (relation to PR #74).* The fixed-weight ODE above is a diagnostic toy model rather than the exact periodic PDE limit: for the periodic PDE in reaction time, exact spatial averaging gives $\dot r = r(1 - r) - \operatorname{Var}(u)$ (PR #74), which differs from the fixed-weight law by $-\alpha\operatorname{Var}_p(s)$. In an advected piecewise-constant common-signal closure without diffusion, phase volumes evolve according to $\dot p_i = \alpha(r - s_i) p_i$ (restoring the exact periodic mean balance), while fine-scale chemotaxis $\nabla v = O(\varepsilon)$ multiplying $\nabla u = O(\varepsilon^{-1})$ and diffusion $(\lambda\varepsilon^2)^{-1}$ also enter the PDE dynamics. The ODE identity illustrates why a different observable (the log-ratio across time) can contract uniformly for all $0 < \alpha < 1$ even when single-time $(h, c)$ entropy traces are nonpositive.

**Research implication.** Together, Theorems 1–4 and Proposition 5 motivate focusing future efforts past the 1D `0.914`/`0.920` and all-$d$ `0.795` single-time $(h, c)$ ceilings onto genuinely dynamical / multi-time mechanisms (such as finite time-window net dissipation, entire-trajectory reductions as in PR #76 indexed in PR #79, alternative non-$(h, c)$ functionals, or $\lambda$-dependent diffusion–oscillation interplay).

## Exact reproduction command

```bash
.venv/bin/python verification/beyond-0914-20261128/verify_phase3_theorems.py --output /tmp/phase3_receipt.json
```
