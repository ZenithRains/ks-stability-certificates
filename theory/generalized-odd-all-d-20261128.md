# Multidimensional Piecewise Entropy and Generalized Odd-Kernel Certificates (2026-11-28)

## Scope and exact claim

- **PDE system:** Normalized whole-space logistic Keller–Segel system
  $$u_t = \Delta u - \alpha \lambda \nabla \cdot (u \nabla v) + \lambda u(1 - u), \qquad v = (I - \Delta)^{-1} u = Bu$$
  on $\mathbb{R}^d$, with arbitrary $\lambda > 0$.
- **Initial-data class and solution hypothesis:** General bounded uniformly continuous positive data $u_0 \in BUC(\mathbb{R}^d)$ with $\inf_{\mathbb{R}^d} u_0 > 0$, under the explicit contract hypothesis that $(u, v)$ is a global bounded classical solution.
- **Exact claim (conditional on separate PDE review):** For each dimension bound below and every $0 < \alpha \le \alpha_{\max}$,
  $$\|u(t) - 1\|_\infty + \|v(t) - 1\|_{W^{1,\infty}} \le C e^{-\omega t}, \qquad t \ge 1,$$
  with constants $C, \omega > 0$ depending on $(d, \alpha, \lambda, u_0)$.
- **Verification contract:** `ks-joint-entropy-piecewise-multidim-v1` ([`docs/contract-piecewise-multidim.md`](../docs/contract-piecewise-multidim.md)), verified by `checker_piecewise_multidim`.
- **Status separation:** All five witnesses below are **`algebra-certified`** by exact rational arithmetic and independently replayed with pure standard-library `Fraction` arithmetic; **`pde_reviewed: false`** is strictly retained pending external PDE review.

## New analytic mechanisms

This family advances the multidimensional general-data stability records through three combined upgrades (the $F = 0$ joint-entropy dissipation avoids the 1D gradient and Bochner-trace $F$-coupling terms, while the radial signal equation retains the flat Bochner identity and radial Hessian):

1. **Generalized odd-dimensional radial dual with polynomial multiplier $g_0(r)$:**
   In odd dimensions $D \in \{3, 5, 7, 9\}$, the normalized radial Bessel weight $w_D(r) = \frac{1}{c_D} W_D(r) e^{-r}$ has polynomial $W_D(r) = r P_D(r)$. Previous contracts (`ks-joint-entropy-radial-v1`, `ks-joint-entropy-odd-v1`) fixed $w_D g = W_D(r) e^{-\beta r}/P_D(0)$. Unlocking a polynomial prefactor $g_0(r)$ with $g_0(0) = 1$,
   $$w_D g = \frac{W_D(r) g_0(r) e^{-\beta r}}{P_D(0)}, \qquad w_D s = \frac{W_D(r) D_D^{\rm poly}(r) b(r) e^{-\beta r}}{P_D(0)}, \qquad w_D q = (w_D s)' - (w_D g)'',$$
   together with the independent exact divisibility constraint $W_D \mid N$ (cancelling every pole of $W_D$, not merely the origin, so $q_0 = N/W_D$ is a polynomial), yields exact closed-form factorial Laplace moments $\int_0^\infty r^{k+1} e^{-(2\beta-1)r}\,dr = (k+1)!/(2\beta-1)^{k+2}$, substantially tightening the radial signal capacity lower bound $K_D(\alpha) = 1 - \frac{\alpha}{2} + \frac{1}{J_D}$.
2. **Piecewise $C^{1,1}$ density entropy $h$ and piecewise $C^1$ signal multiplier $G$:**
   Expressing $h''$ and $m = G' - c\alpha M$ as local Legendre polynomials on rational knot partitions containing $1$ (with $h(1) = h'(1) = G(1) = 0$ and mean equilibrium curvature normalization $h''(1^-) + h''(1^+) = 2$) gives sharp local control near the lower-density floor $a$ and equilibrium $1$ while remaining exactly verifiable via complete bivariate Bernstein covers and second-order equilibrium blowup triangles.
3. **Universal $F = 0$ positive potential coupling on $\mathbb{R}^d$:**
   Adding the localized positive potential $\frac{c}{2}\int \phi_y (u - 1)(v - 1)$ ($c \ge 0$, which expands elliptically into $\frac{c}{2}\int \phi_y((v - 1)^2 + |\nabla(v - 1)|^2)$ plus a weight flux) with $F \equiv 0$ adds $c s(s-1)(r-1)$ to the joint dissipation polynomial $J(s, r)$. Because the chemotactic transport term from the potential contributes $+c\alpha\lambda u|\nabla v|^2$ to the energy time derivative, the combined signal gradient dissipation carries the factor $\lambda[G'(v) - c\alpha u]$, which is bounded below by $\lambda m(v) = \lambda[G'(v) - c\alpha M] \ge \lambda m_0 > 0$ on $[a, V]$ once $u \le M$. Unlike the 1D Bochner affine-$F$ trick, this absorption is purely pointwise and holds identically in every dimension $d \ge 1$ (including the dimension-free `"all"` case).

## Certified general-data records

| Certificate | Dimensions | Previous record | New $\alpha_{\max}$ | Gain | Signal $K$ | Comparison rectangle $(a, V, M)$ | Potential $c$ | Margin $\delta$ | Leaves / max depth |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `all-d-0783` | All $d \ge 1$ | `1563/2000` (`0.7815`) | **`783/1000`** (`0.7830`) | `+0.0015` | `811009/1000000` | `(1989/12500, 123307/100000, 201709/50000)` | `100259/500000` | `133/250000` | `583` / `10` |
| `d-le-3-08555` | $1 \le d \le 3$ | `169/200` (`0.8450`) | **`1711/2000`** (`0.8555`) | `+0.0105` | `45281/50000` | `(4787/12500, 4417/4000, 465317/100000)` | `3092/15625` | `649/1000000` | `429` / `8` |
| `d-le-5-0834` | $1 \le d \le 5$ | `33/40` (`0.8250`) | **`417/500`** (`0.8340`) | `+0.0090` | `87853/100000` | `(30531/100000, 11383/10000, 224511/50000)` | `98779/500000` | `333/1000000` | `397` / `8` |
| `d-le-7-0822` | $1 \le d \le 7$ | `81/100` (`0.8100`) | **`411/500`** (`0.8220`) | `+0.0120` | `1079/1250` | `(26811/100000, 28963/25000, 437989/100000)` | `197473/1000000` | `831/1000000` | `388` / `8` |
| `d-le-9-08145` | $1 \le d \le 9$ | `403/500` (`0.8060`) | **`1629/2000`** (`0.8145`) | `+0.0085` | `85331/100000` | `(4903/20000, 58597/50000, 215723/50000)` | `99169/500000` | `257/100000` | `492` / `9` |

## Exact reproduction commands

```bash
.venv/bin/python -m checker_piecewise_multidim --output verification/multidim-20261128/arithmetic.json
.venv/bin/python verification/multidim-20261128/independent_replay.py --output verification/multidim-20261128/independent-review.json
.venv/bin/python -m unittest discover -s tests -q
```
