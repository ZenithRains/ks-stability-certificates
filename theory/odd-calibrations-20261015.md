# Exact radial calibrations in dimensions five, seven and nine

Research date: 2026-10-15. The radial kernel and polynomial moment identities were derived by collaborating Codex AI agents and checked by a separate AI reviewer using a keyed-polynomial Fraction implementation. External PDE review has status `pending`.

The normalized whole-space model is

$$u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u),
\qquad v=(I-\Delta)^{-1}u,\qquad \alpha=\chi/\mu.$$

Every record concerns every $\lambda>0$, global bounded classical solutions with $u_0\in BUC(\mathbb R^d)$ and $\inf u_0>0$. The conclusion supported by the analytic argument and exact coefficient certificates is

$$\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}
\le Ce^{-\omega t},\qquad t\ge1.$$

The three finite-dimensional records are

| Dimensions | Endpoint $\alpha$ | Signal constant $K$ | Dual exponent $\beta$ | Fixed coefficient record |
| --- | --- | --- | --- | --- |
| $1\le d\le5$ | $33/40=0.825$ | $873/1000$ | $13/2$ | [d-le-5-0825](../certificates-odd/d-le-5-0825/coefficients.json) |
| $1\le d\le7$ | $81/100=0.81$ | $171/200$ | $6$ | [d-le-7-081](../certificates-odd/d-le-7-081/coefficients.json) |
| $1\le d\le9$ | $403/500=0.806$ | $2113/2500$ | $6$ | [d-le-9-0806](../certificates-odd/d-le-9-0806/coefficients.json) |

Each bound covers every $0<\alpha\le\alpha_0$ at its listed endpoint. The normalized initial class has bounded density and positive infimum; the argument uses translated exponentially weighted energies throughout the whole space.

## Mechanism

The [odd-dimensional contract](../docs/contract-odd.md) fixes the complete acceptance recipe. At the selected upper dimension $D$, the radial Bessel measure is

$$w_D(r)=rP_D(r)e^{-r}/c_D,$$

with

$$\begin{array}{c|c|c}
D&P_D&c_D\\\hline
5&1+r&3\\
7&3+3r+r^2&15\\
9&15+15r+6r^2+r^3&105.
\end{array}$$

Rotational averaging and the exact elliptic product identities reduce the signal quadratic to

$$\mathcal Q_\alpha(x)\ge(1-\alpha/2)v(x)^2+
\int_0^\infty w_D\{(f'')^2+D_D(f')^2+(\alpha/2)f^2\}\,dr,$$

where $f(0)=v(x)$ and

$$D_D=\mathscr D_D/(r^2P_D),\qquad
\mathscr D_D=(2-\alpha/2)r^2P_D+(D-1)P_D
+(1-\alpha)(D-1)\{rP_D+(D-2)P_D-rP_D'\}.$$

Each record supplies a degree-sixteen rational polynomial $b$. Let $W=rP_D$ and $s_0=\mathscr D_Db$. Exact division determines the polynomial $q_0$ from

$$Wq_0=(Ws_0)'-\beta Ws_0-W''+2\beta W'-\beta^2W.$$

This cancellation handles every pole of the radial expression. The normalized dual choice $p=W e^{-\beta r}/P_D(0)$ has $p'(0)=1$ and gives point evaluation at the origin by integration by parts. Weighted Cauchy–Schwarz then gives

$$\mathcal Q_\alpha(x)\ge\left(1-\alpha/2+1/J_D\right)v(x)^2,$$

$$J_D=\frac{c_D}{P_D(0)^2}\int_0^\infty rP_De^{-(2\beta-1)r}
\left\{1+r^2P_D\mathscr D_Db^2+\frac{2q_0^2}{\alpha}\right\}\,dr.$$

The integrand is an explicit polynomial times an exponential. Every moment is the rational value $(j+1)!/(2\beta-1)^{j+2}$. The claimed rational $K$ lies strictly below this exact dual-calibration bound. Its strict comparison margins provide the eventual density–signal rectangle. Dimension descent follows by extending lower-dimensional profiles constantly in extra coordinates and marginalizing the resolvent kernel.

## Fixed entropy and provenance

The $d\le5$ record uses the fixed $\alpha=33/40$ density–signal entropy from the earlier same-day coefficient search. The $d\le7$ record uses the fixed $\alpha=81/100$ entropy from the earlier four-dimensional search. The $d\le9$ record carries the fixed entropy arrays and rectangle of the retained [$d\le4$, $\alpha=403/500$ certificate](../certificates/d-le-4-0806/coefficients.json). The new kernel constants supply the dimension extensions. The common $C^2$ entropy interpretation, strict convexity, signal derivative and eight joint dissipation polynomials are reconstructed by the new established checker.

The [fresh arithmetic receipt](../verification/continuation-20261015/odd-arithmetic.json) binds all coefficient bytes, own and shared checker sources, the contract, exact calibration norms, comparison margins and complete Bernstein covers. The [infrastructure review](../verification/continuation-20261015/odd-infrastructure-review.json) identifies its source hashes and control results. The [independent calibration review](../verification/continuation-20261015/odd-calibrations-review.json) reconstructs kernel normalization, elliptic identities, point-evaluation boundaries and scalar capacities from the fixed compact objects.

## Reproduction

Run the established checker on all three fixed records:

```bash
python -m checker_odd --output verification/continuation-20261015/odd-arithmetic.json
```

The standard-library scalar review accepts the three published fixed calibration objects:

```bash
python verification/continuation-20261015/review_odd_calibration.py \
  verification/continuation-20261015/d5-calibration-0825-compact.json \
  verification/continuation-20261015/d7-calibration-081-compact.json \
  verification/continuation-20261015/d9-calibration-0806-compact.json \
  --output verification/continuation-20261015/odd-calibrations-review.json
```

The source protocol retains the historical entropy coefficients and records the new radial acceptance mechanism separately. Arithmetic certification and external PDE review retain their distinct status fields.
