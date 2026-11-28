# Rare-Trough Chemotactic Widening, Large-Growth 1D PDE Diagnostics, and Divergent Static Vetoes (2026-11-28)

- **Claim type:** Exact reduced-model (moving-volume ODE) obstruction to short-window reverse-KL monotonicity (Proposition 1), numerical 1D periodic PDE diagnostics supporting the rare-trough widening heuristic, and two exact single-mode analytical vetoes for divergent Track C candidate frameworks (Propositions 2–3).
- **Review status:** `pde_reviewed: false` (no new general-data PDE stability coefficient or exact fixed-box PDE falsification certificate is claimed here).

---

## 1. Rare-trough chemotactic widening in the moving-volume model and PDE diagnostics

Consider the normalized 1D periodic system in reaction time $\tau = \lambda t$ ($\varepsilon = \lambda^{-1}$, $\beta = 1 - \alpha$) and, for any window length $T > 0$ on a trajectory with $\int_s^{s + T} Q(\tau)\,d\tau > 0$, the reverse-KL finite-window dissipation ratio on $\mathbb{T}_L$:
$$E(\tau) := \langle u - 1 - \log u\rangle, \qquad Q(\tau) := \langle (u - 1)^2\rangle, \qquad D_T(s) := \frac{E(s) - E(s + T)}{\int_s^{s + T} Q(\tau)\,d\tau}.$$
Exploratory finite-window tests on balanced two-level homogenization profiles and profiles adapted from PR #63 (quadratic contraction), PR #71 (signal acceleration), and PR #77 (gradient-weight obstruction) motivated testing whether $D_{20}(s) \ge \kappa > 0$ ($\kappa = 0.002$) holds uniformly on a fixed positive box at $\alpha \in \{0.925, 0.95\}$. The reduced-model mechanism below proves that fixed short windows $T$ fail in the moving-volume two-level ODE even when the limiting density stays inside $[a, 1]$, and motivates finite-volume PDE diagnostics showing negative $D_{20}(0)$.

### Exact rare-trough invariant in the moving-volume two-level model

Consider the common-signal advected two-level ODE system (which respects [PR #74](periodic-mass-window-entry.md)'s exact periodic mean balance $\dot r = r(1 - r) - \operatorname{Var}_p(s)$):
$$\dot s_1 = s_1(1 - \beta s_1 - \alpha r), \qquad \dot s_2 = s_2(1 - \beta s_2 - \alpha r), \qquad \dot p = \alpha(r - s_1) p, \qquad r = p s_1 + (1 - p) s_2. \tag{1}$$
For any entropy $h$, write $E_h(\tau) := p(\tau) h(s_1(\tau)) + (1 - p(\tau)) h(s_2(\tau))$. Direct differentiation verifies:
1. **Exact mean balance:** $\dot r = p\dot s_1 + (1 - p)\dot s_2 + \dot p(s_1 - s_2) = r(1 - r) - p(1 - p)(s_2 - s_1)^2$.
2. **Exact log-ratio contraction:** $\frac{d}{d\tau}\log(s_2/s_1) = -\beta(s_2 - s_1)$ (independent of the moving phase volume $p(\tau)$).
3. **Rescaled rare-trough limit:** Fix $s_1(0) = a \in (0, 1)$, $s_2(0) = 1$, and $p(0) = p_0 > 0$, and rescale $p = p_0 P$ ($P(0) = 1$). The resulting ODE in $(s_1, s_2, P)$ is smooth through $p_0 = 0$. At $p_0 = 0$, $s_2 \equiv r \equiv 1$, while $s_1 = S(\tau)$ solves $\dot S = \beta S(1 - S)$ and $P(\tau)$ solves $\dot P = \alpha(1 - S) P$, yielding the exact limiting invariant
   $$\frac{d}{d\tau}\!\left(P(\tau)\,S(\tau)^{-\gamma}\right) = 0 \implies P(\tau) = \left(\frac{S(\tau)}{a}\right)^\gamma, \qquad \gamma := \frac{\alpha}{\beta} = \frac{\alpha}{1 - \alpha}. \tag{2}$$
   (For finite $p_0 > 0$, the exact logarithmic derivative of $p s_1^{-\gamma}$ is $\alpha(r - 1)/\beta$, and $\dot s_2(0) = \alpha p_0(1 - a) > 0$, so the background $s_2$ initially exceeds $1$ by $O(p_0)$ on compact time intervals.)

**Proposition 1 (Rare-trough entropy growth in the moving-volume two-level ODE).**
Let $0 < \alpha < 1$ and $a \in (0, s_*(\alpha))$, where $s_*(\alpha) := \frac{\gamma}{\gamma + 2} = \frac{\alpha}{2 - \alpha}$, and define
$$T_{\rm grow}(\alpha, a) := \frac{1}{1 - \alpha}\log\!\left(\frac{\alpha(1 - a)}{2(1 - \alpha)\,a}\right) > 0 \tag{3}$$
(the unique time at which the limiting logistic trajectory $S(\tau)$ reaches $s_*(\alpha)$). For any $h \in C^2((0, \infty))$ with $h(1) = h'(1) = 0$, compact-time smooth dependence of $(s_1, s_2, P)$ at $p_0 = 0$ implies that $E_h(\tau)/p_0 \to a^{-\gamma}\phi_h(S(\tau))$ in $C^1([0, T_{\rm grow}])$ with error $O(p_0)$, where $\phi_h(s) := s^\gamma h(s)$ (as the background contributes $O(p_0^2)$ to $E_h$ and $\dot E_h$). In particular:
1. For quadratic entropy $h_{\rm quad}(s) = \frac{1}{2}(s - 1)^2$, $\phi_{\rm quad}'(s) = \frac{1}{2} s^{\gamma - 1}(1 - s)(\gamma(1 - s) - 2s) > 0$ on $(0, s_*(\alpha))$ (vanishing at $s_*(\alpha)$). Thus the scaled limit increases strictly on $[0, T_{\rm grow}(\alpha, a)]$; for sufficiently small $p_0 > 0$, $E_{\rm quad}(\tau)$ increases monotonically on any compact subinterval $[0, T']$ with $T' < T_{\rm grow}(\alpha, a)$ and satisfies $E_{\rm quad}(T) > E_{\rm quad}(0)$ for every fixed $T \in (0, T_{\rm grow}(\alpha, a)]$.
2. For reverse-KL entropy $h_{\rm KL}(s) = s - 1 - \log s$, $\phi_{\rm KL}'(s) = s^{\gamma - 1}\big(\gamma(s - 1 - \log s) + (s - 1)\big)$. Because $\frac{d}{ds}[(s - 1 - \log s) - \frac{1}{2}(s - 1)^2] = -(1 - s)^2/s < 0$ on $(0, 1)$, we have $s - 1 - \log s > \frac{1}{2}(s - 1)^2$ on $(0, 1)$, hence $\phi_{\rm KL}'(s) > 0$ strictly throughout $[a, s_*(\alpha)]$. Thus for sufficiently small $p_0 > 0$, $E_{\rm KL}(\tau)$ increases strictly and monotonically throughout $[0, T_{\rm grow}(\alpha, a)]$, giving $D_T(0) < 0$ for every $T \in (0, T_{\rm grow}(\alpha, a)]$.

Numerically, at $a = 3/20 = 0.15$: $T_{\rm grow}(0.925, 0.15) \approx 47.38$ and $T_{\rm grow}(0.95, 0.15) \approx 79.72$.

### Heuristic 1D periodic PDE realization and numerical diagnostics

Heuristically, a narrow dip $u_0(x) = 1 - (1 - a_0)e^{-(x/w_0)^2}$ of width $w_0 \ll 1$ inside $u \equiv 1$ on $\mathbb{T}_L$ initially has $v = Bu \approx 1$ (since the Yukawa correlation length is $1 \gg w_0$), so outward chemotaxis widens the dip until its width reaches $O(1)$, mimicking eq. (2). Proving a rigorous PDE fixed-box theorem from this heuristic would require controlling spatial signal variation, transport, and diffusion over the window and remains open.

As a numerical diagnostic (not an exact PDE certificate; no replay dump is archived in the repository), we ran a positivity-preserving second-order SSP-RK2 / minmod finite-volume solver on $\mathbb{T}_4$ ($x \in [-2, 2)$) initialized with $u_0(x) = 1 - (1 - a_0)e^{-(x/w_0)^2}$ at $a_0 = 0.20$, $w_0 = 0.002$, $\lambda = 10^8$ ($\Delta\tau = 0.005$ at $N = 4096$, $\Delta\tau = 0.0025$ at $N = 8192$). Both grids showed the same negative sign for $D_{20}(0)$ (with an ~18% grid-refinement shift at $\alpha = 0.925$):

| Grid $N$ | $\alpha$ | $E_{\rm KL}(\text{peak})/E_{\rm KL}(0)$ | Peak time $\tau_{\rm peak}$ | $E_{\rm KL}(20)/E_{\rm KL}(0)$ | $D_{20}(0)$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4096 | 0.925 | 73.8 | 11.0 | 2.365 | $-0.00173$ |
| 8192 | 0.925 | 82.7 | 10.5 | 2.210 | $-0.00142$ |
| 4096 | 0.950 | 118.2 | 11.0 | 2.774 | $-0.00159$ |
| 8192 | 0.950 | 131.2 | 10.5 | 2.795 | $-0.00150$ |

In companion exploratory pseudospectral IMEX-midpoint and finite-volume runs across $\alpha \in \{0.92, 0.925, 0.95, 0.98, 0.99\}$, $\lambda \in [10^3, 10^8]$, $L \in [4, 60]$, and horizons $\tau_{\rm end} \in [25, 400]$ (initialized with two-level mixtures, Gaussian spikes up to $\max u_0 = 8.05$, double peaks, capacity-bad profiles, and narrow troughs), every completed subcritical run decayed to small uniform deviation by $\tau_{\rm end}$ (down to $\|u - 1\|_\infty \in [10^{-14}, 2\times 10^{-4}]$ depending on $\alpha$ and horizon); no persistent nonconstant periodic attractor was observed in these runs.

---

## 2. Two exact Track C analytical vetoes (10-minute falsification gates)

Both divergent candidate frameworks below fail an exact single-mode test on $\mathbb{T}_{2\pi}$ at linearized reaction-time first-mode decay rate $g_1(\alpha, \lambda) := \lambda^{-1} + (1 - \alpha) + \alpha/2$ (note $g_1 < 1 \iff \alpha\lambda > 2$; e.g. $g_1 = 107/200 = 0.535 < 1$ at $\alpha = 19/20, \lambda = 100$).

**Proposition 2 (Veto of one-sided 1D signal cones $v + \rho|v_x| \le 1$).**
Fix any cone slope $\rho \ge 0$ and any $(\alpha, \lambda)$ with $g_1(\alpha, \lambda) < 1$ (equivalently $\alpha\lambda > 2$). On $\mathbb{T}_{2\pi}$, consider the smooth positive initial profile (for small $\delta > 0$)
$$u_0(x) = 1 - \frac{\delta}{2}\sqrt{1 + \rho^2} + \delta \cos x, \qquad v_0(x) = Bu_0(x) = 1 - \frac{\delta}{2}\sqrt{1 + \rho^2} + \frac{\delta}{2}\cos x.$$
Then $\max_x \big(v_0(x) + \rho |v_0'(x)|\big) = 1$, attained at the contact point $x_*$ where $\cos x_* - \rho\sin x_* = \sqrt{1 + \rho^2}$ (for $\rho > 0$, $v_0'(x_*) = -\frac{\delta}{2}\sin x_* > 0$; for $\rho = 0$ the derivative term vanishes). Under the linearized PDE dynamics, the constant mode decays at reaction-time rate $1$ while the $\cos x$ mode decays at rate $g_1 < 1$, giving initial reaction-time derivative at $x_*$:
$$\left.\frac{d}{d\tau}\Big(v(x_*, \tau) + \rho |v_x(x_*, \tau)|\Big)\right|_{\tau = 0} = \frac{\delta}{2}\sqrt{1 + \rho^2}\,(1 - g_1) + O(\delta^2) > 0.$$
Hence no fixed-$\rho$ cone $v + \rho|v_x| \le 1$ is positively invariant. Any revised candidate invariant region sharing this constant-plus-first-mode boundary contact must track the spatial mean independently.

**Proposition 3 (Veto of unbalanced Wasserstein free energy with arbitrary mass repair $\Phi(m)$).**
Consider the normalized-average diffusion–attraction free energy augmented by an arbitrary $C^2$ mass-only repair $\Phi(m)$ ($m := \langle u\rangle$, $\Phi(1) = \Phi'(1) = 0$):
$$\mathcal{F}(u) := \varepsilon\langle u\log u - u + 1\rangle - \frac{\alpha}{2}\langle (u - m) B(u - m)\rangle + \Phi(m).$$
Whenever $\varepsilon < \alpha/2$ (equivalently $\alpha\lambda > 2$), evaluating on $u_0(x) = 1 + \delta\cos x$ on $\mathbb{T}_{2\pi}$ gives $m(0) = 1$, $\dot m(0) = -\langle (u_0 - 1)^2\rangle = -\delta^2/2$, so $m(\tau) - 1 = O(\delta^2)$ on compact time intervals and $\Phi(m(\tau)) = \frac{1}{2}\Phi''(1)(m - 1)^2 + o((m - 1)^2) = O(\delta^4)$ with $\frac{d}{d\tau}\Phi(m)\big|_{\tau = 0} = \Phi'(1)\dot m(0) = 0$. Pairing the first variation $\varepsilon\log u_0 - \alpha B(u_0 - 1)$ with $u_\tau(0)$ (whose quadratic term lies in modes $0$ and $2$, orthogonal to $\cos x$) yields
$$\mathcal{F}(u(\tau)) = \frac{\delta^2}{4}\left(\varepsilon - \frac{\alpha}{2}\right) e^{-2 g_1 \tau} + O(\delta^4), \qquad \left.\frac{d\mathcal{F}}{d\tau}\right|_{\tau = 0} = \frac{\delta^2}{2}\,g_1\!\left(\frac{\alpha}{2} - \varepsilon\right) + O(\delta^4) > 0.$$
Thus this functional $\mathcal{F}$ strictly increases at order $\delta^2$ for every $\lambda > 2/\alpha$ regardless of the mass-only repair $\Phi(m)$.

---

## 3. Exact algebraic smoke checks

```bash
.venv/bin/python -I verification/dynamics-beyond-static-20261128/verify_dynamics_theorems.py --output /tmp/dynamics_receipt.json
```
