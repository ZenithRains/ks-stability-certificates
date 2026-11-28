# Even-Dimensional Bessel Recurrence, Riccati Bounds, and Piecewise Joint-Entropy Certificates ($d \le 6$ and $d \le 8$, 2026-11-28)

## Scope and exact claim

- **PDE system:** Normalized whole-space parabolic–elliptic logistic Keller–Segel system on $\mathbb{R}^d$,
  $$u_t = \Delta u - \alpha\lambda\nabla\cdot(u\nabla v) + \lambda u(1 - u), \qquad v = (I - \Delta)^{-1} u = Bu, \qquad \lambda > 0,$$
  with general positive initial data $u_0 \in BUC(\mathbb{R}^d)$, $\inf_{\mathbb{R}^d} u_0 > 0$, under the contract hypothesis that $(u, v)$ is a global bounded classical solution.
- **Claim type:** General-data coefficient certificates (`algebra-certified`, `pde_reviewed: false`) under the contract `ks-joint-entropy-even-radial-d6-d8-v1` ([docs/contract-even-radial-d6-d8.md](../docs/contract-even-radial-d6-d8.md)), stating conditional uniform exponential stabilization $\|u(t)-1\|_\infty + \|v(t)-1\|_{W^{1,\infty}} \le C e^{-\omega t}$ ($t \ge 1$) for all $0 < \alpha \le \alpha_{\max}$ in each stated dimension range.
- **Certified endpoints:**
  - $1 \le d \le 6$: $0 < \alpha \le 331/400 = 0.8275$ (`certificates-even-radial-d6-d8/d-le-6-08275/`, improving the borrowed $d \le 7$ bound `411/500 = 0.822` by `+11/2000 = +0.0055`).
  - $1 \le d \le 8$: $0 < \alpha \le 327/400 = 0.8175$ (`certificates-even-radial-d6-d8/d-le-8-08175/`, improving the borrowed $d \le 9$ bound `1629/2000 = 0.8145` by `+3/1000 = +0.0030`).

Together with `checker_even_radial` ($d \le 2, 4$) and `checker_piecewise_multidim` ($d \le 3, 5, 7, 9$ and all $d$), these records complete a contiguous dimension-specific general-data ladder for every $d \in \{1, 2, 3, 4, 5, 6, 7, 8, 9\}$ and all $d \ge 1$.

## Analytic kernel bounds for $D \in \{6, 8\}$

For even dimension $D = 2\nu + 2$ ($\nu = 2$ for $D = 6$; $\nu = 3$ for $D = 8$), the normalized radial Yukawa weight is
$$w_D(r) = \frac{r^{\nu + 1}\mathrm{K}_\nu(r)}{2^\nu \nu!}, \qquad \int_0^\infty w_D(r)\,dr = 1, \qquad \frac{w_D'(r)}{w_D(r)} = \frac{D - 1}{r} - L_D(r),$$
where $L_D(r) = \mathrm{K}_{\nu+1}(r)/\mathrm{K}_\nu(r)$ satisfies the Riccati ODE $L_D' - L_D^2 + \frac{D - 1}{r} L_D + 1 = 0$ with $L_D(r) \to 1$ as $r \to \infty$ and $r L_D(r) \to 2\nu = D - 2$ as $r \to 0^+$.

1. **Positive Bessel recurrences and shared 96-panel Jensen lower bounds:** Using $\mathrm{K}_2(r) = \mathrm{K}_0(r) + \frac{2}{r}\mathrm{K}_1(r)$ and $\mathrm{K}_3(r) = \mathrm{K}_1(r) + \frac{4}{r}\mathrm{K}_2(r) = \frac{4}{r}\mathrm{K}_0(r) + \left(1 + \frac{8}{r^2}\right)\mathrm{K}_1(r)$ for $r > 0$,
   $$w_6(r) = \frac{r^2 e^{-r}}{8}\big(r e^r\mathrm{K}_0(r) + 2 e^r\mathrm{K}_1(r)\big), \qquad w_8(r) = \frac{r^2 e^{-r}}{48}\big(4 r e^r\mathrm{K}_0(r) + (r^2 + 8) e^r\mathrm{K}_1(r)\big).$$
   For $r > 0$, the 96-panel Jensen bounds $A_2(r) \le e^r\mathrm{K}_0(r)$ and $A_4(r) \le e^r\mathrm{K}_1(r)$ (with panel mass $b_* := \sum_{j=0}^{95} b_j$) from `ks-joint-entropy-even-radial-v1` apply verbatim, strengthened for $e^r\mathrm{K}_1(r)$ by the elementary integral bound
   $$e^r\mathrm{K}_1(r) = \int_0^\infty e^{-r(\cosh t - 1)}\cosh t\,dt = \int_0^\infty e^{-r(\sqrt{1 + y^2} - 1)}\,dy > \int_0^\infty e^{-r y}\,dy = \frac{1}{r} \qquad (r > 0),$$
   yielding $\tilde A_4(r) := \max(A_4(r), 1/r) \le e^r\mathrm{K}_1(r)$ for $r > 0$. Setting $W_D(r) := e^{-r} r^2 / w_D(r)$ for $r > 0$ and $W_D(0) := 0$ by continuity (since $w_D(r) \sim r/(D - 2)$ as $r \to 0^+$), on each finite quadrature cell $[r_L, r_R] = [(i-1)/N, i/N]$ the nondecreasing polynomial factors $r$, $4r$, and $r^2 + 8$ are evaluated at $r_L$ while the decreasing lower bounds $A_2, \tilde A_4$ are evaluated at $r_R$:
   $$W_6(r) \le \frac{8}{r_L A_2(r_R) + 2 \tilde A_4(r_R)}, \qquad W_8(r) \le \frac{48}{4 r_L A_2(r_R) + (r_L^2 + 8) \tilde A_4(r_R)}.$$
   On the tail $[T, \infty)$, monotonicity of the polynomial factors together with $A_4(r) \ge A_2(r) \ge b_*/(r + 3)$ yields the linear majorants $\frac{8}{T + 2}\frac{r + 3}{b_*}$ ($D = 6$) and $\frac{48}{T^2 + 4T + 8}\frac{r + 3}{b_*}$ ($D = 8$).

2. **Exact backward-Riccati rational lower bounds:** The rational functions
   $$\ell_6(r) = 1 + \frac{5}{2r} + \frac{15}{8r(r + 3/2)}, \qquad \ell_8(r) = 1 + \frac{7}{2r} + \frac{35}{8r(r + 9/4)}$$
   satisfy strictly positive Riccati residuals on $(0, \infty)$,
   $$\ell_6' - \ell_6^2 + \frac{5}{r}\ell_6 + 1 = \frac{15(8r + 9)}{16 r^2 (2r + 3)^2} > 0, \qquad \ell_8' - \ell_8^2 + \frac{7}{r}\ell_8 + 1 = \frac{35(5r + 7)}{r^2 (4r + 9)^2} > 0,$$
   with $\ell_D(r) > 0$, $\ell_D'(r) < 0$, $(r\ell_D(r))' > 0$, $\lim_{r\to\infty}\ell_D(r) = 1$, and $\lim_{r\to 0^+} r\ell_D(r) < D - 2$ ($15/4 < 4$ for $D = 6$; $49/9 < 6$ for $D = 8$). Backward Riccati comparison gives $L_D(r) \ge \ell_D(r)$ for all $r > 0$, so $D_*(r) = (2 - \alpha/2) + (D - 1)/r^2 + (1 - \alpha)(D - 1)\ell_D(r)/r$ is strictly decreasing and bounded below on $[r_L, r_R]$ by $D_*(r_R)$.

3. **Generalized dual point evaluation and piecewise $C^{1,1}$ entropy:** Set $G(r) = r e^{-\beta r} g(r)$ and $S(r) = r e^{-\beta r} s(r)$ with $g(0) = 1$ and origin cancellation $s(0) = 2(g'(0) - \beta)$, and define the polynomial $q_0(r)$ by $r e^{-\beta r} q_0(r) := S'(r) - G''(r)$ (which is divisible by $r$ precisely by origin cancellation). Integrating $\int_0^\infty (G f'' + S f' + Q f)\,dr$ ($Q = r e^{-\beta r} q_0$) by parts against $f(r)$ ($f'(0) = 0$) cancels the $G(0) f'(0)$, $S(0) f(0)$, and infinity boundary terms while retaining the exact origin evaluation $+G'(0) f(0) = +f(0)$, certifying $\mathcal{Q}_\alpha \ge K v^2$ strictly below the outward-certified capacity. The eventual rectangle $[a, M] \times [a, V]$, dimension descent ($1 \le d \le D$), smaller-$\alpha$ descent, and localized piecewise $C^{1,1}$ entropy with $F = 0$ positive potential follow [docs/contract-even-radial-d6-d8.md](../docs/contract-even-radial-d6-d8.md).

## Certified parameter summary and verification

| Certificate | Dimensions | Exact $\alpha$ | Signal $K$ | Certified capacity | Checks | Bernstein leaves | Max depth |
| --- | --- | --- | --- | --- | ---: | ---: | ---: |
| `d-le-6-08275` | $1 \le d \le 6$ | `331/400` (`0.8275`) | `21737/25000` | `> 0.8694917` | 223 | 705 | 11 |
| `d-le-8-08175` | $1 \le d \le 8$ | `327/400` (`0.8175`) | `42829/50000` | `> 0.8565925` | 223 | 614 | 10 |

- Primary exact arithmetic receipt: `verification/even-radial-d6-d8-20261128/arithmetic.json`
- Independent pure-stdlib `Fraction` replay: `verification/even-radial-d6-d8-20261128/independent_replay.py` $\to$ `verification/even-radial-d6-d8-20261128/independent-review.json`
- Independent adversarial review record: `docs/reviews/even-radial-d6-d8-20261128.md` (`pde_reviewed: false`)

## Exact reproduction commands

```bash
.venv/bin/python -m checker_even_radial_d6_d8 --output /tmp/even-d6-d8-arithmetic.json
.venv/bin/python -I verification/even-radial-d6-d8-20261128/independent_replay.py --output /tmp/even-d6-d8-independent.json
.venv/bin/python -m unittest discover -s tests -q
```
