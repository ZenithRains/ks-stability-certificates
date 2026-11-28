# Explicit Large-Growth Rigidity of Positive Periodic Steady States and Slow Traveling Waves (2026-11-28)

- **Claim type:** Analytical PDE rigidity theorem for positive classical stationary solutions and slow traveling waves on rectangular flat tori $\mathbb{T}_L^d = \prod_{j=1}^d (\mathbb{R}/L_j\mathbb{Z})$ ($d \ge 1$, $L_j > 0$), extending [PR #70](steady-rigidity-and-curvature.md) from zero diffusion ($\lambda = \infty$) to explicit finite thresholds $\lambda > \lambda_0(\alpha, a, d)$ and $|c| \le c_0(\alpha, a, d)$ uniformly in the periods $L_j$.
- **Scope:** Positive classical periodic traveling-wave solutions $u(x, \tau) = U(x - c\tau)$ ($0 < a \le U \le M$) for any $0 < \alpha < 1$, with a prescribed positive density floor $a \in (0, 1)$ and bounded reaction-time wave speed $|c| \le c_0(\alpha, a, d)$. This does not establish convergence of arbitrary time-dependent trajectories or exclude hypothetical large-$\lambda$ families with $\min U \to 0$.
- **Review status:** `pde_reviewed: false` (fixed-input algebraic smoke checks verified in exact rational arithmetic; external human PDE review pending).

---

## 1. Traveling-wave equation and exact periodic signal gap

Write the normalized parabolic–elliptic logistic Keller–Segel system in reaction time $\tau = \lambda t$ with $\varepsilon := \lambda^{-1} > 0$ and $\beta := 1 - \alpha \in (0, 1)$:
$$u_\tau = \varepsilon \Delta u - \alpha \nabla \cdot (u \nabla v) + u(1 - u), \qquad v = (I - \Delta)^{-1} u = Bu.$$
A periodic traveling wave $u(x, \tau) = U(x - c\tau)$ with velocity $c \in \mathbb{R}^d$ (steady state when $c = 0$) satisfies
$$-c \cdot \nabla U = \varepsilon \Delta U - \alpha \nabla \cdot (U \nabla V) + U(1 - U), \qquad V = BU. \tag{1}$$
Dividing by $U > 0$ and setting $H := \log U$ (so $\nabla U/U = \nabla H$, $\Delta U/U = \Delta H + |\nabla H|^2$, and $\nabla\cdot(U\nabla V)/U = \nabla H\cdot\nabla V + \Delta V = \nabla H\cdot\nabla V + V - U$) yields the exact log-density equation
$$\beta U + \alpha V - 1 = \varepsilon \big(\Delta H + |\nabla H|^2\big) + (c - \alpha \nabla V) \cdot \nabla H. \tag{2}$$

**Lemma 1 (Exact periodic traveling-wave ceiling and signal gap).**
Let $d \ge 1$, $0 < \alpha < 1$, $\lambda > 0$, $c \in \mathbb{R}^d$, and let $U > 0$ be any classical periodic solution of eq. (1) on a rectangular flat torus $\mathbb{T}_L^d$. Then:
- **(i) Amplitude bounds:** $\max U \le 1/\beta$ and $\|U - 1\|_\infty \le \frac{\alpha}{\beta}\|V - 1\|_\infty$.
- **(ii) Nonconstant signal gap:** If $U$ is nonconstant, then
  $$\|U - 1\|_\infty \ge g(\alpha, \lambda) \ge \beta, \qquad \|V - 1\|_\infty \ge \frac{\beta}{\alpha}\,g(\alpha, \lambda) \ge \frac{\beta^2}{\alpha}, \tag{3}$$
  where $g(\alpha, \lambda) := \min_{s \ge 0}\big\{\varepsilon s + \beta + \alpha/(1 + s)\big\} \ge \beta$ is independent of the torus periods $L_j$ and wave velocity $c$.

**Proof.** At a spatial maximum of $U$, $\nabla U = 0$ and $\Delta U \le 0$, so eq. (2) gives $\beta \max U + \alpha V \le 1$, hence $\max U \le (1 - \alpha \min V)/\beta \le 1/\beta$ and $\max U - 1 \le (\alpha/\beta)(1 - \min V)$. At a minimum of $U$, the reverse inequality gives $1 - \min U \le (\alpha/\beta)(\max V - 1)$, proving item (i).

For item (ii), write $q := U - 1$ (so $V - 1 = Bq$). Multiplying eq. (1) by $q$ and taking the normalized torus average $\langle\cdot\rangle$, the traveling-wave drift vanishes identically: $\langle (-c\cdot\nabla q)\,q\rangle = -\frac{1}{2}\langle c\cdot\nabla(q^2)\rangle = 0$. The remaining terms reproduce equation (12) of [PR #70](steady-rigidity-and-curvature.md):
$$0 = -\varepsilon\langle|\nabla q|^2\rangle - \beta\langle q^2\rangle - \alpha\langle q Bq\rangle - \left(1 - \frac{\alpha}{2}\right)\langle q^3\rangle - \frac{\alpha}{2}\langle q^2 Bq\rangle.$$
By Plancherel, the quadratic part is at most $-g(\alpha, \lambda)\langle q^2\rangle$. By the Markov property $\|Bq\|_\infty \le \|q\|_\infty$ and nonnegativity of $1 - \alpha/2$ and $\alpha/2$ (summing to $1$), the cubic part is at most $\|q\|_\infty\langle q^2\rangle$. Since $q \not\equiv 0$, $\langle q^2\rangle > 0$ implies $\|q\|_\infty \ge g(\alpha, \lambda) \ge \beta$. Combining with item (i) gives eq. (3). $\square$

---

## 2. Uniform $C^{0,\gamma}$ Hölder bound and explicit finite-$\lambda$ rigidity in 1D

**Theorem 1 (1D uniform Hölder regularity for all $\lambda > 0$, $L > 0$, $c \in \mathbb{R}$).**
Let $d = 1$, $0 < \alpha < 1$, $\lambda > 0$, $L > 0$, and $c \in \mathbb{R}$. Suppose $U$ is a positive classical $L$-periodic solution of eq. (1) with $0 < a \le U \le M$ (where $M \le 1/\beta$ by Lemma 1). If $M = a$, then $U$ is constant and $H = \log U$ has zero oscillation. For $M > a$, define the explicit parameters
$$\gamma := \min\!\left(\frac{1}{2},\; \frac{\beta a}{2\alpha(M - a)}\right) \in \left(0, \frac{1}{2}\right], \qquad A := \frac{2^{1 - \gamma}\,\alpha(M - a)}{\beta a}. \tag{4}$$
Then $H = \log U$ satisfies the $\lambda$-, $L$-, and $c$-independent Hölder bound
$$|H(x) - H(y)| \le A |x - y|^\gamma \qquad \forall x, y \in \mathbb{R}. \tag{5}$$

**Proof.** Assume $M > a$. Lift $U, V, H$ periodically to $\mathbb{R}$ and consider $\Phi(x, y) := H(x) - H(y) - A|x - y|^\gamma$ on $\mathbb{R} \times \mathbb{R}$. Because $\Phi(x + L, y + L) = \Phi(x, y)$, $|H(x) - H(y)| \le \log(M/a)$, and $A|x - y|^\gamma \to +\infty$ as $|x - y| \to \infty$, restricting $x$ to $[0, L]$ and $|x - y|$ to a compact interval shows that $\Phi$ attains its global supremum at some point $(x_0, y_0) \in [0, L] \times \mathbb{R}$. Suppose for contradiction that $\Phi(x_0, y_0) > 0$. Then $x_0 \neq y_0$, so $r := |x_0 - y_0| > 0$ and $\Phi$ is $C^2$ near $(x_0, y_0)$.

At $(x_0, y_0)$, setting $\sigma := \operatorname{sgn}(x_0 - y_0) \in \{\pm 1\}$:
- First-order stationarity gives $H'(x_0) = H'(y_0) = A\gamma r^{\gamma - 1}\sigma$, so both $\varepsilon(H'(x_0)^2 - H'(y_0)^2) = 0$ and $c(H'(x_0) - H'(y_0)) = 0$ cancel identically.
- Simultaneous translation $t \mapsto \Phi(x_0 + t, y_0 + t)$ gives $H''(x_0) - H''(y_0) \le 0$.

Subtracting eq. (2) at $y_0$ from eq. (2) at $x_0$ yields
$$\beta\big(U(x_0) - U(y_0)\big) + \alpha\big(V(x_0) - V(y_0)\big) \le -\alpha\big(V'(x_0) - V'(y_0)\big) H'(x_0) \le \alpha|V'(x_0) - V'(y_0)|\,A\gamma r^{\gamma - 1}.$$
Because $H(x_0) - H(y_0) > A r^\gamma > 0$ and $U(y_0) \ge a$, the mean value theorem gives $U(x_0) - U(y_0) = U(y_0)(e^{H(x_0) - H(y_0)} - 1) > a A r^\gamma$. In 1D, $V(x) = \frac{1}{2}\int_{\mathbb{R}} e^{-|z|} U(x - z)\,dz$ satisfies $a \le V \le M$, $\|V'\|_\infty \le \frac{1}{2}(M - a)$ (centering $U$ around $\frac{M+a}{2}$), and $\|V''\|_\infty = \|V - U\|_\infty \le M - a$. Consequently:
$$|V(x_0) - V(y_0)| \le (M - a)\min\!\left(1, \frac{r}{2}\right) \le (M - a)\left(\frac{r}{2}\right)^\gamma, \qquad |V'(x_0) - V'(y_0)| \le (M - a)\min(1, r) \le (M - a) r,$$
using $\min(1, t) \le t^\gamma$ for all $t > 0$ and $\gamma \in (0, 1]$. Substituting these bounds and eq. (4) gives
$$\beta a A r^\gamma < \frac{\alpha(M - a)}{2^\gamma} r^\gamma + \alpha(M - a)\gamma A r^\gamma \le \frac{1}{2}\beta a A r^\gamma + \frac{1}{2}\beta a A r^\gamma = \beta a A r^\gamma,$$
a contradiction. Hence $\Phi \le 0$ on $\mathbb{R} \times \mathbb{R}$, and swapping $(x, y)$ gives eq. (5). $\square$

---

**Theorem 2 (1D explicit finite-$\lambda$ rigidity of periodic steady states and slow traveling waves).**
Fix $0 < \alpha < 1$ and a density floor $a \in (0, 1)$, and set $M := 1/\beta > 1 > a$, $\delta := \beta^2/\alpha$, and $\gamma, A$ as in eq. (4). Choose any explicit radius $\rho > 0$ satisfying
$$\beta M A \rho^\gamma \le \frac{\delta}{4}, \qquad \frac{\alpha(M - a)}{2}\rho \le \frac{\delta}{4}, \qquad 2\alpha(M - a) A \rho^\gamma \le \frac{\delta}{4}, \tag{6}$$
and define $B := A \rho^{\gamma - 2}$ and
$$\lambda_0(\alpha, a) := \frac{8}{\delta}\big(2B + 4B^2\rho^2\big), \qquad c_0(\alpha, a) := \frac{\delta}{16 B \rho}. \tag{7}$$
Then for every $\lambda > \lambda_0(\alpha, a)$, every period $L > 0$, and every wave speed $|c| \le c_0(\alpha, a)$, the only positive classical $L$-periodic solution of eq. (1) satisfying $\min U \ge a$ is the constant equilibrium $U \equiv 1$.

**Proof.** Suppose $U$ is nonconstant with $\min U \ge a$ (so $a \le U \le M$ by Lemma 1). By Lemma 1, $\|V - 1\|_\infty \ge \delta$.

*Case 1: $\max V \ge 1 + \delta$.* Choose $x_* \in \mathbb{R}$ maximizing $V$, so $V(x_*) \ge 1 + \delta$, $V'(x_*) = 0$, and $U(x_*) = V(x_*) - V''(x_*) \ge V(x_*) \ge 1 + \delta$. Hence $\beta U(x_*) + \alpha V(x_*) - 1 \ge \delta$. For every $x \in [x_* - \rho, x_* + \rho]$, Theorem 1 and the mean value theorem for $e^H$ ($U \le M$) give $|U(x) - U(x_*)| \le M|H(x) - H(x_*)| \le M A \rho^\gamma$ and $|V(x) - V(x_*)| \le \frac{M - a}{2}\rho$, so eq. (6) implies
$$\beta U(x) + \alpha V(x) - 1 \ge \delta - \beta M A \rho^\gamma - \frac{\alpha(M - a)}{2}\rho \ge \frac{\delta}{2} \qquad \forall x \in [x_* - \rho, x_* + \rho].$$
Consider $\Psi_+(x) := H(x) - B(x - x_*)^2$ on $[x_* - \rho, x_* + \rho]$. At the endpoints $|x - x_*| = \rho$, Theorem 1 gives $\Psi_+(x) \le H(x_*) + A\rho^\gamma - B\rho^2 = H(x_*) = \Psi_+(x_*)$. If $\max_{[x_* - \rho, x_* + \rho]} \Psi_+ > \Psi_+(x_*)$, every maximizer is strictly interior; if the maximum equals $\Psi_+(x_*)$, then $x_*$ itself is an interior maximizer. In either case, $\Psi_+$ has an interior maximizer $\tilde x \in (x_* - \rho, x_* + \rho)$, where $H'(\tilde x) = 2B(\tilde x - x_*)$ (so $|H'(\tilde x)| \le 2B\rho$) and $H''(\tilde x) \le 2B$. Since $V'(x_*) = 0$ and $\|V''\|_\infty \le M - a$, $|V'(\tilde x)| \le (M - a)\rho$. Evaluating eq. (2) at $\tilde x$ gives
$$\frac{\delta}{2} \le \varepsilon\big(2B + 4B^2\rho^2\big) + |c|(2B\rho) + \alpha(M - a)\rho\,(2B\rho) < \frac{\delta}{8} + \frac{\delta}{8} + \frac{\delta}{4} = \frac{\delta}{2},$$
using $\varepsilon = \lambda^{-1} < \lambda_0^{-1}$, $|c| \le c_0$, and $2B\rho^2 = 2A\rho^\gamma$ in eq. (6). Contradiction.

*Case 2: $\min V \le 1 - \delta$.* Choose $x_*$ minimizing $V$, so $V(x_*) \le 1 - \delta$, $V'(x_*) = 0$, $U(x_*) \le V(x_*) \le 1 - \delta$, and hence $\beta U(x) + \alpha V(x) - 1 \le -\delta/2$ on $[x_* - \rho, x_* + \rho]$ by eq. (6). By the symmetric boundary-comparison argument for $\Psi_-(x) := H(x) + B(x - x_*)^2$ (whose boundary values are at least $\Psi_-(x_*)$), $\Psi_-$ has an interior minimizer $\tilde x \in (x_* - \rho, x_* + \rho)$ where $H'(\tilde x) = -2B(\tilde x - x_*)$ and $H''(\tilde x) \ge -2B$. Evaluating eq. (2) at $\tilde x$ (using $H''(\tilde x) + H'(\tilde x)^2 \ge -2B$) gives
$$-\frac{\delta}{2} \ge \varepsilon(-2B) - |c|(2B\rho) - \alpha(M - a)\rho\,(2B\rho) > -\frac{\delta}{8} - \frac{\delta}{8} - \frac{\delta}{4} = -\frac{\delta}{2},$$
again a contradiction. Thus $U \equiv 1$. $\square$

---

## 3. Explicit finite-$\lambda$ extension to every dimension $d \ge 1$

In any dimension $d \ge 1$, the Bessel potential $V = BU = \int_0^\infty e^{-t} (G_t * U)\,dt$ (where $G_t(z) = (4\pi t)^{-d/2} e^{-|z|^2/(4t)}$) obeys dimension-independent directional heat-kernel $L^1$ bounds $\|\partial_e G_t\|_1 = 1/\sqrt{\pi t}$ and $\|\partial_{ee} G_t\|_1 \le 1/t$ for every unit vector $e \in \mathbb{R}^d$. Centering $U$ around $\frac{M+a}{2}$ yields $\|\nabla V\|_\infty \le \frac{1}{2}(M - a)$ and, by splitting the $t$-integral at $r^2$ for $r < 1$ (and using $2\|\nabla V\|_\infty \le M - a$ with $r\log(e + 1/r) \ge 1$ for $r \ge 1$), yields the explicit dimension-independent bounds ($C_1 := 1$, $C_2 := 4$) for all $x, y \in \mathbb{R}^d$ ($r = |x - y| > 0$):
$$|V(x) - V(y)| \le C_1 (M - a)\min(1, r), \qquad |\nabla V(x) - \nabla V(y)| \le C_2 (M - a)\,r\log\!\left(e + \frac{1}{r}\right). \tag{8}$$

**Theorem 3 (Multidimensional smooth log-modulus and explicit finite-$\lambda$ rigidity).**
Fix $d \ge 1$, $0 < \alpha < 1$, and $a \in (0, 1)$, and set $M := 1/\beta$, $\delta := \beta^2/\alpha$, $C_1 = 1$, $C_2 = 4$.
- **(i) Uniform smooth log-modulus for all $\lambda > 0$, all periods, and all $c \in \mathbb{R}^d$:** Define
  $$\theta := \min\!\left(\frac{1}{2},\; \frac{\beta a}{2\alpha C_2 (M - a)}\right), \qquad A := \max\!\left(2\log\frac{M}{a},\; \frac{4\alpha C_1 (M - a)}{\beta a}\right), \qquad \tilde\omega(r) := A\big[\log(e + 1/r)\big]^{-\theta} \tag{9}$$
  for $r > 0$, extended continuously by $\tilde\omega(0) := 0$. Then every positive classical periodic traveling wave $U$ of eq. (1) with $a \le U \le M$ satisfies
  $$|H(x) - H(y)| \le \tilde\omega(|x - y|) \qquad \forall x, y \in \mathbb{R}^d. \tag{10}$$
- **(ii) Explicit finite-$\lambda$ exclusion:** Choose $\rho > 0$ small enough that
  $$\beta M \tilde\omega(\rho) + \alpha C_1 (M - a)\min(1, \rho) \le \frac{\delta}{2}, \qquad 2\alpha\theta C_2 (M - a)\,\tilde\omega(\sqrt{2}\,\rho) \le \frac{\delta}{4}, \tag{11}$$
  then choose $\eta \in (0, \rho)$ small enough that $2\tilde\omega(\eta) < \tilde\omega(\rho)$, and set $\psi_\eta(x) := 2\tilde\omega\big(\sqrt{|x - x_*|^2 + \eta^2}\big) \in C^\infty(\mathbb{R}^d)$. With the finite constants $K_1(\eta) := \sup_{B_\rho(x_*)}|\nabla\psi_\eta|$ (e.g. $K_1 \le 2A\theta/\eta$) and $K_2(\eta, d) := \sup_{B_\rho(x_*)}(|\Delta\psi_\eta| + |\nabla\psi_\eta|^2)$ (e.g. $K_2 \le [2A\theta(d + \theta + 3) + 4A^2\theta^2]/\eta^2$), define
  $$\lambda_0(\alpha, a, d) := \frac{8}{\delta}\,K_2(\eta, d), \qquad c_0(\alpha, a, d) := \frac{\delta}{8 K_1(\eta)}. \tag{12}$$
  Then for every $\lambda > \lambda_0(\alpha, a, d)$, every rectangular torus $\mathbb{T}_L^d$, and every velocity $|c| \le c_0(\alpha, a, d)$, the only positive classical periodic solution of eq. (1) with $\min U \ge a$ is $U \equiv 1$.

**Proof.**
*Part (i).* Extend $\tilde\omega(0) = 0$. Because $\tilde\omega$ is continuous on $[0, \infty)$, smooth and strictly increasing on $(0, \infty)$, and satisfies $\lim_{r\to\infty}\tilde\omega(r) = A \ge 2\log(M/a) > \log(M/a) \ge \sup(H(x) - H(y))$, reducing $x$ to a single period cell by simultaneous translation shows that any positive supremum of $\Phi(x, y) := H(x) - H(y) - \tilde\omega(|x - y|)$ over $\mathbb{R}^d \times \mathbb{R}^d$ is attained at a pair $(x_0, y_0)$ with $r = |x_0 - y_0| > 0$. At $(x_0, y_0)$, $\nabla H(x_0) = \nabla H(y_0) = \tilde\omega'(r)\frac{x_0 - y_0}{r}$ and simultaneous translation gives $\Delta H(x_0) - \Delta H(y_0) \le 0$, so both $\varepsilon|\nabla H|^2$ and $c\cdot\nabla H$ cancel identically. Subtracting eq. (2) at $y_0$ from $x_0$ yields
$$\beta a \tilde\omega(r) < \alpha C_1 (M - a)\min(1, r) + \alpha C_2 (M - a)\,r\log\!\left(e + \frac{1}{r}\right)\tilde\omega'(r).$$
Direct differentiation gives the exact identity
$$r\log\!\left(e + \frac{1}{r}\right)\tilde\omega'(r) = \frac{\theta}{1 + e r}\,\tilde\omega(r) \le \theta\tilde\omega(r) \qquad \forall r > 0. \tag{13}$$
Furthermore, $\min(1, r) \le 2[\log(e + 1/r)]^{-\theta} = \frac{2}{A}\tilde\omega(r)$ holds for all $r > 0$ and $\theta \in (0, 1]$: because $\frac{d}{dr}(r\log(e + 1/r)) = \log(e + 1/r) - \frac{1}{1 + er} > 1 - 1 = 0$, we have $r\log(e + 1/r) \le \log(e + 1) < 2$ for $0 < r \le 1$, while $\log(e + 1/r) \le \log(e + 1) < 2$ for $r \ge 1$; in both cases $\log(e + 1/r) > 1$, so raising to $\theta \in (0, 1]$ gives $\min(1, r)[\log(e + 1/r)]^\theta \le \min(1, r)\log(e + 1/r) < 2$. By eq. (9), the right-hand side is at most $\frac{1}{2}\beta a\tilde\omega(r) + \frac{1}{2}\beta a\tilde\omega(r) = \beta a\tilde\omega(r)$, a contradiction.

*Part (ii).* Suppose $U$ is nonconstant with $\min U \ge a$. By Lemma 1, $\|V - 1\|_\infty \ge \delta$.

*Case 1: $\max V \ge 1 + \delta$.* Choose $x_*$ maximizing $V$, so $\nabla V(x_*) = 0$ and $\beta U + \alpha V - 1 \ge \delta/2$ throughout $\overline{B_\rho(x_*)}$ by eq. (10) and the first bound in eq. (11). On $\partial B_\rho(x_*)$, $H(x) - \psi_\eta(x) \le H(x_*) + \tilde\omega(\rho) - 2\tilde\omega(\sqrt{\rho^2+\eta^2}) < H(x_*) - \tilde\omega(\rho) < H(x_*) - 2\tilde\omega(\eta) = (H - \psi_\eta)(x_*)$, so $H - \psi_\eta$ attains an interior maximum at some $\tilde x \in B_\rho(x_*)$, where $\nabla H(\tilde x) = \nabla\psi_\eta(\tilde x)$ and $\Delta H(\tilde x) \le \Delta\psi_\eta(\tilde x)$. Let $r := |\tilde x - x_*| < \rho$ and $s := \sqrt{r^2 + \eta^2} \in (r, \sqrt{2}\,\rho)$. If $r = 0$, then $\nabla V(\tilde x) = \nabla\psi_\eta(\tilde x) = 0$. If $r > 0$, monotonicity of $t \mapsto t\log(e + 1/t)$ gives $r\log(e + 1/r) < s\log(e + 1/s)$, so eq. (8), eq. (13), and eq. (11) yield the $\eta$-independent weighted drift bound
$$\alpha|\nabla V(\tilde x)|\,|\nabla\psi_\eta(\tilde x)| \le \alpha C_2(M - a)\,r\log\!\left(e + \frac{1}{r}\right) \cdot 2\tilde\omega'(s)\frac{r}{s} < 2\alpha\theta C_2(M - a)\,\tilde\omega(s) \le \frac{\delta}{4}.$$
Evaluating eq. (2) at $\tilde x$ with $\lambda > \lambda_0(\alpha, a, d)$ and $|c| \le c_0(\alpha, a, d)$ yields
$$\frac{\delta}{2} \le \varepsilon K_2(\eta, d) + |c| K_1(\eta) + \frac{\delta}{4} < \frac{\delta}{8} + \frac{\delta}{8} + \frac{\delta}{4} = \frac{\delta}{2},$$
a contradiction.

*Case 2: $\min V \le 1 - \delta$.* Choose $x_*$ minimizing $V$, so $\nabla V(x_*) = 0$ and $\beta U + \alpha V - 1 \le -\delta/2$ on $\overline{B_\rho(x_*)}$. On $\partial B_\rho(x_*)$, $H(x) + \psi_\eta(x) > H(x_*) + 2\tilde\omega(\eta) = (H + \psi_\eta)(x_*)$, so $H + \psi_\eta$ attains an interior minimum at $\tilde x \in B_\rho(x_*)$, where $\nabla H(\tilde x) = -\nabla\psi_\eta(\tilde x)$ and $\Delta H(\tilde x) \ge -\Delta\psi_\eta(\tilde x) \ge -|\Delta\psi_\eta(\tilde x)|$. Dropping $+\varepsilon|\nabla H(\tilde x)|^2 \ge 0$ and using the same weighted drift bound $\alpha|\nabla V(\tilde x)|\,|\nabla\psi_\eta(\tilde x)| \le \delta/4$ gives
$$-\frac{\delta}{2} \ge -\varepsilon K_2(\eta, d) - |c| K_1(\eta) - \frac{\delta}{4} > -\frac{\delta}{8} - \frac{\delta}{8} - \frac{\delta}{4} = -\frac{\delta}{2},$$
a contradiction. Thus $U \equiv 1$. $\square$

---

## 4. Open gaps and algebraic smoke checks

Relative to the small-growth bound $\alpha^2\lambda < 16$ and Theorems 1–3, the remaining open stationary/wave regimes are: (i) intermediate growth rates $\lambda \in [16/\alpha^2, \lambda_0(\alpha, a, d)]$ (when not already excluded by other arguments such as $\alpha \le 1/2$ via Lemma 1's amplitude comparison and strict Markov contraction), (ii) traveling waves with speed $|c| > c_0(\alpha, a, d)$, (iii) hypothetical large-$\lambda$ stationary families whose density infimum tends to zero ($\min U \to 0$), and (iv) genuinely time-dependent non-translating entire trajectories.

Fixed-input exact rational smoke checks for the traveling-wave log-density identity, cubic coefficient partition, sample 1D Hölder budget, barrier fractions, and formal log-modulus cancellation formula are recorded in `verification/dynamics-beyond-static-20261128/verify_dynamics_theorems.py`.
