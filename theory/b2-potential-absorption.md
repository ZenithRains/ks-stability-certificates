# Static $B^2$ Potential Absorption Theorem (Pruning Note, 2026-11-28)

- **Claim type:** Exact negative / pruning theorem for single-time pointwise three-variable $(u, v, w)$ Lyapunov criteria.
- **Review status:** `pde_reviewed: false` (no new general-data PDE stability coefficient is claimed here).

## Scope and exact claim

- **PDE system:** One-dimensional normalized logistic Keller–Segel system
  $$u_t = u_{xx} - \alpha \lambda (u v_x)_x + \lambda u(1 - u), \qquad v = Bu, \qquad w = Bv = B^2 u, \qquad B = (I - \partial_x^2)^{-1},$$
  with $0 < \alpha < 1$, $\lambda > 0$, on a periodic torus $\mathbb{T}_L$ (zero boundary flux) or on $\mathbb{R}$ for smooth solutions with integrable unweighted pairings and vanishing boundary flux, inside an eventual comparison rectangle $u \in [a, M]$, $v, w \in [a, V]$ ($0 < a < 1 < V \le M$).
- **Exact claim:** Augmenting the one-dimensional joint entropy and positive potential functional $\mathcal{E}_2 = \int h(u)\,dx + \frac{c_1}{2}\int (u - 1)(v - 1)\,dx$ with the squared-signal ($B^2$) potential $\mathcal{P}_2 = \frac{c_2}{2}\int (v - 1)^2\,dx = \frac{c_2}{2}\langle u - 1, B^2(u - 1)\rangle$ ($c_2 \ge 0$) and additional elliptic multipliers $G_2(w)(v - w)$, $F_2(w)(u - v)$ cannot improve the pointwise dissipation margin $\delta$ or parameter endpoint $\alpha$ beyond the existing two-variable $(u, v)$ static criterion.

## Exact 1D $B^2$ chemotaxis identity

Let $w = Bv = B^2 u$, so that $u - v = -v_{xx}$ and $v - w = -w_{xx}$. Because $B$ is self-adjoint and $B(v - 1) = w - 1$, differentiating the squared-signal potential $\mathcal{P}_2 = \frac{c_2}{2}\int (v - 1)^2\,dx$ along the PDE gives
$$\frac{d\mathcal{P}_2}{dt} = c_2 \int (v - 1) B u_t\,dx = c_2 \int (w - 1) u_t\,dx,$$
which splits into three terms:
1. **Diffusion:** $c_2 \int (w - 1) u_{xx}\,dx = -c_2 \int w_x u_x\,dx = -c_2 \|B u_x\|_2^2 \le 0$ (nonpositive in $d\mathcal{P}_2/dt$, i.e. nonnegative dissipation, and dropped in the $\lambda \to \infty$ reaction-dominated scaling).
2. **Logistic reaction:** $c_2 \lambda \int u(1 - u)(w - 1)\,dx = -c_2 \lambda \int u(u - 1)(w - 1)\,dx$.
3. **Chemotactic transport:** $-c_2 \alpha \lambda \int (w - 1)(u v_x)_x\,dx = +c_2 \alpha \lambda \int u v_x w_x\,dx$.

Using $u = v - v_{xx}$ and $w_{xx} = w - v$, exact one-dimensional integration by parts yields
$$\int u v_x w_x\,dx = \int v v_x w_x\,dx - \int v_{xx} v_x w_x\,dx = \int v v_x w_x\,dx + \frac{1}{2}\int (v_x)^2 w_{xx}\,dx = \int v v_x w_x\,dx + \frac{1}{2}\int (w - v)(v_x)^2\,dx.$$
In the **dissipation** $-\frac{1}{\lambda}\frac{d}{dt}(\mathcal{E}_2 + \mathcal{P}_2)$, adding the exact identities
$$\int G_1(v)(u - v)\,dx = \int G_1'(v)(v_x)^2\,dx, \qquad \int G_2(w)(v - w)\,dx = \int G_2'(w)(w_x)^2\,dx, \qquad \int F_2(w)(u - v)\,dx = \int F_2'(w) w_x v_x\,dx$$
(with $G_1(1) = G_2(1) = F_2(1) = 0$) splits the reaction–taxis dissipation into a gradient quadratic form $\int (v_x, w_x)\,M(v, w)\,(v_x, w_x)^T\,dx$ plus $\int J_3(u, v, w)\,dx$, where the exact symmetric $2 \times 2$ **dissipation** matrix is
$$M(r, w) = \begin{pmatrix} G_1'(r) - c_1 \alpha r + \frac{c_2 \alpha}{2}(r - w) & -\frac{c_2 \alpha}{2} r + \frac{1}{2} F_2'(w) \\ -\frac{c_2 \alpha}{2} r + \frac{1}{2} F_2'(w) & G_2'(w) \end{pmatrix}$$
and the three-variable pointwise dissipation density is
$$J_3(s, r, w) = R(s) - \big(\alpha H(s) + G_1(r) + F_2(w)\big)(s - r) - G_2(w)(r - w) + c_1 s(s - 1)(r - 1) + c_2 s(s - 1)(w - 1),$$
with $R(s) = s(s - 1) h'(s)$ and $H(s) = s h'(s) - h(s)$.

## Two-line absorption theorem

**Theorem (Static $B^2$ 3-Variable Absorption).**
Suppose $(h, G_1, G_2, F_2, c_1, c_2)$ with $c_1, c_2 \ge 0$, $h(1) = h'(1) = 0$, $h'' \ge 0$, and $G_1(1) = G_2(1) = F_2(1) = 0$ satisfies:
1. $M(r, w) \succeq 0$ for all $(r, w) \in [a, V]^2$;
2. $J_3(s, r, w) \ge \delta \big((s - 1)^2 + (r - 1)^2 + \gamma (w - 1)^2\big)$ for all $(s, r, w) \in [a, M] \times [a, V]^2$ (for any $\gamma \ge 0$).

Then the reduced two-variable tuple $(h, G_1, c_1)$ satisfies the original two-variable static criterion on $[a, M] \times [a, V]$ with the exact same margin $\delta$:
$$G_1'(r) - c_1 \alpha r \ge 0 \quad \forall r \in [a, V], \qquad J_2(s, r) \ge \delta\big((s - 1)^2 + (r - 1)^2\big) \quad \forall (s, r) \in [a, M] \times [a, V].$$

**Proof (two lines).**
1. Evaluating the $(1, 1)$ diagonal entry of $M(r, w) \succeq 0$ on the diagonal $w = r \in [a, V]$ gives
   $$M_{11}(r, r) = G_1'(r) - c_1 \alpha r + \frac{c_2 \alpha}{2}(r - r) = G_1'(r) - c_1 \alpha r \ge 0.$$
2. Evaluating the pointwise dissipation inequality at $w = 1 \in [a, V]$ (where $F_2(1) = G_2(1) = 0$ and $w - 1 = 0$) gives
   $$J_3(s, r, 1) = R(s) - \big(\alpha H(s) + G_1(r)\big)(s - r) + c_1 s(s - 1)(r - 1) = J_2(s, r) \ge \delta\big((s - 1)^2 + (r - 1)^2\big). \quad \square$$

*Remark (scope of generalization).* The same two-line restriction ($w_k = r$ in the $(1, 1)$ gradient entry, $w_k = 1$ in the algebraic dissipation density) eliminates any additional anchored resolvent variable $w_k = B^k u$ ($k \ge 2$) in any product-box static criterion whose $(1, 1)$ gradient coefficient reduces to the two-variable entry along the diagonal $w_k = r$ and whose full algebraic dissipation density (including all extra multipliers and reaction terms) reduces to the two-variable density along the anchored slice $w_k = 1$. (In $d \ge 2$, the integration-by-parts correction for $\int u \nabla v \cdot \nabla w$ involves the tensor $D^2 w - \frac{1}{2}\Delta w\,I$ rather than a scalar factor, so the 1D identity above does not transfer verbatim without a specified multidimensional product-box gradient criterion.)

## Exact algebraic smoke check

```bash
.venv/bin/python verification/beyond-0914-20261128/verify_phase3_theorems.py
```
