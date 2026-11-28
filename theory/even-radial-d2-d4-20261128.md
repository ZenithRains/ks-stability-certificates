# Even-Dimensional Jensen–Bessel and Piecewise Joint Entropy Certificates ($d \le 2$ and $d \le 4$, 2026-11-28)

## Scope and exact claim

- **PDE system:** Normalized whole-space logistic Keller–Segel system
  $$u_t = \Delta u - \alpha \lambda \nabla \cdot (u \nabla v) + \lambda u(1 - u), \qquad v = (I - \Delta)^{-1} u = Bu$$
  on $\mathbb{R}^d$, with arbitrary $\lambda > 0$.
- **Initial-data class and solution hypothesis:** General bounded uniformly continuous positive data $u_0 \in BUC(\mathbb{R}^d)$ with $\inf_{\mathbb{R}^d} u_0 > 0$, under the explicit contract hypothesis that $(u, v)$ is a global bounded classical solution.
- **Exact claim (conditional on separate PDE review):** For `dimension_bound: "2"` ($1 \le d \le 2$, $0 < \alpha \le 437/500$) and `dimension_bound: "4"` ($1 \le d \le 4$, $0 < \alpha \le 843/1000$),
  $$\|u(t) - 1\|_\infty + \|v(t) - 1\|_{W^{1,\infty}} \le C e^{-\omega t}, \qquad t \ge 1,$$
  with constants $C, \omega > 0$ depending on $(d, \alpha, \lambda, u_0)$.
- **Verification contract:** `ks-joint-entropy-even-radial-v1` ([`docs/contract-even-radial.md`](../docs/contract-even-radial.md)), verified by `checker_even_radial`.
- **Status separation:** Both witnesses below are **`algebra-certified`** by exact rational arithmetic and independently replayed with pure standard-library `Fraction` arithmetic; **`pde_reviewed: false`** is strictly retained pending external PDE review.

## New analytic mechanisms

Even dimensions lack closed-form elementary Bessel resolvent weights ($w_2(r) = r\,\mathrm{K}_0(r)$ and $w_4(r) = \tfrac{1}{2} r^2 \mathrm{K}_1(r)$). This family introduces a unified, elementary, ultra-tight Jensen–Riccati signal calibration coupled to the multidimensional piecewise $C^{1,1}$ entropy and $F = 0$ positive potential framework:

1. **Shared 96-panel Jensen integral lower bounds for $\mathrm{K}_0$ and $\mathrm{K}_1$:**
   From the exact identities
   $$e^r \mathrm{K}_0(r) = 2 \int_0^\infty \frac{e^{-2 z^2}}{\sqrt{r + z^2}}\,dz, \qquad e^r \mathrm{K}_1(r) = 2 \int_0^\infty e^{-2 z^2}\!\left(\frac{1}{\sqrt{r + z^2}} + \frac{1}{2(r + z^2)^{3/2}}\right) dz$$
   and convexity of $y \mapsto e^{-2y}(r + y)^{-p}$ ($p \in \{1/2, 3/2\}$) on $y \ge 0$, applying Jensen's inequality on each of the 96 intervals $[j/32, (j+1)/32]$ ($y_j = (3j^2 + 3j + 1)/3072 < 9$) and Taylor's integral remainder for the odd-degree partial sum $b_j = \lfloor 10^{24} T_{79}(-2 y_j)/16 \rfloor / 10^{24} > 0$ gives elementary strictly decreasing lower bounds $A_2(r) \le e^r \mathrm{K}_0(r)$ and $A_4(r) \le e^r \mathrm{K}_1(r)$. In $d = 2$ this bypasses the global ODE subsolution obstruction (no positive subsolution $f \le \mathrm{K}_0$ of $f'' + r^{-1}f' - f \ge 0$ can satisfy $f/\mathrm{K}_0 \to 0$ as $r \to 0^+$ while remaining bounded relative to $\mathrm{K}_0$ at $\infty$); in $d = 4$ it sharply reduces the relative kernel error across the bulk quadrature range $r \in [0.1, 10]$ compared with the earlier algebraic subsolution $R_4$.
2. **Exact rational Riccati lower bounds for $L_D = -K_D'/K_D$:**
   $$\ell_2(r) = 1 + \frac{r + 1/2}{2r^2 + \frac{3}{2}r + \frac{1}{32}} \le L_2(r) = \frac{\mathrm{K}_1(r)}{\mathrm{K}_0(r)}, \qquad \ell_4(r) = 1 + \frac{3}{2r} + \frac{3}{8r(r + 1)} \le L_4(r) = \frac{2}{r} + \frac{\mathrm{K}_0(r)}{\mathrm{K}_1(r)},$$
   verified by exact strictly positive Riccati residuals $\frac{320(r - 1/5)^2 + 21/5}{r(64r^2 + 48r + 1)^2}$ and $\frac{15}{64 r^2 (r + 1)^2}$, together with $\ell_D > 0$, $\ell_D' < 0$, and $(r\ell_D)' > 0$.
3. **Generalized polynomial dual $(g_0, s_0)$ and exact outward quadrature:**
   Setting $w_D \mathfrak{g} = r g_0(r) e^{-\beta r}$ ($g_0(0) = 1$), $w_D \mathfrak{s} = r s_0(r) e^{-\beta r}$ with exact origin cancellation $s_0(0) = 2(g_0'(0) - \beta)$, and dividing $r q_0 = \mathcal{D}_\beta(r s_0) - \mathcal{D}_\beta^2(r g_0)$ exactly by $r$ yields a polynomial $q_0$. Exact nested-Horner cell enclosures, integer `isqrt` upper square-root bounds for $A_D(r_{i+1})$, outward exponential step bounds on $[0, T]$, and a nonnegative majorant tail integral on $[T, \infty)$ certify a strict lower bound $K < 1 - \alpha/2 + 1/J_D^+$.
4. **Piecewise $C^{1,1}$ entropy with localized $F = 0$ positive potential:**
   Following the multidimensional $F = 0$ positive-potential criterion ([`theory/dimension-dependent-potential-criterion.md`](dimension-dependent-potential-criterion.md), [`docs/contract-even-radial.md`](../docs/contract-even-radial.md)), the localized potential $\frac{c}{2}\int \phi_y(u - 1)(v - 1)$ ($c \ge 0$) adds $c s(s - 1)(r - 1)$ to $J(s, r)$ while the combined signal gradient dissipation carries $\lambda[G'(v) - c\alpha u] \ge \lambda m(v) = \lambda[G'(v) - c\alpha M] \ge \lambda m_0 > 0$ on $[a, V]$ (with piecewise derivatives interpreted almost everywhere), certified via complete bivariate Bernstein covers and second-order equilibrium blowup triangles.

## Certified general-data records

| Certificate | Dimensions | Previous record | New $\alpha_{\max}$ | Gain | Signal $K$ | Comparison rectangle $(a, V, M)$ | Potential $c$ | Margin $\delta$ | Calibration $(N, T, \deg g, \deg s)$ | Leaves / max depth |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `d-le-2-0874` | $1 \le d \le 2$ | `169/200` (`0.8450`, borrowed $d \le 3$) | **`437/500`** (`0.8740`) | `+0.0290` | `18543/20000` | `(45493/100000, 107861/100000, 119523/25000)` | `199413/1000000` | `113/1250000` | `(16384, 8, 18, 20)` | `593` / `14` |
| `d-le-4-0843` | $1 \le d \le 4$ | `33/40` (`0.8250`, borrowed $d \le 5$; dedicated `409/500` = `0.8180`) | **`843/1000`** (`0.8430`) | `+0.0180` (`+0.0250` vs dedicated) | `3559/4000` | `(33463/100000, 22479/20000, 457269/100000)` | `196623/1000000` | `11/62500` | `(8192, 8, 12, 14)` | `519` / `12` |

## Exact reproduction commands

```bash
.venv/bin/python -m checker_even_radial --output verification/even-radial-20261128/arithmetic.json
.venv/bin/python verification/even-radial-20261128/independent_replay.py --output verification/even-radial-20261128/independent-review.json
.venv/bin/python -m unittest discover -s tests -q
```
