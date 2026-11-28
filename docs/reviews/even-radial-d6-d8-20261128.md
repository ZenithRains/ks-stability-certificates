# Independent arithmetic and mathematical audit for dimensions 6 and 8

- `independent-stdlib-fraction-replayed: passed`
- `pde_reviewed: false`

## Scope and exact replay

The general-data records concern the normalized parabolic elliptic logistic
Keller-Segel system on $\mathbb R^d$ for each fixed $\lambda>0$. Assume a
global bounded classical solution with $u_0\in BUC(\mathbb R^d)$ and
$\inf u_0>0$. The conditional conclusion is
$\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}\le C e^{-\omega t}$ for
$t\ge1$, with $C,\omega>0$ allowed to depend on $d,\alpha,\lambda,u_0$.
The data may have $u_0-1$ without global spatial integrability.
[Model](../model.md) · [Contract](../contract-even-radial-d6-d8.md)

| Dimensions | Parameter range | Reduced $K$ | Strict lower decimal for $K_{\rm cert}$ | Checks | Leaves | Max depth |
| --- | --- | --- | --- | ---: | ---: | ---: |
| $1\le d\le6$ | $0<\alpha\le331/400$ | $21737/25000$ | $0.8694917$ | 223 | 705 | 11 |
| $1\le d\le8$ | $0<\alpha\le327/400$ | $42829/50000$ | $0.8565925$ | 223 | 614 | 10 |

For each witness the replay used 96 Jensen panels and 81,920 finite
quadrature cells. It reproduced both outward tails, every coefficient of
$q_0$, both $J^+$ values, all comparison margins, and the source and data
hashes. It regenerated all 446 checks and 1,319 Bernstein leaves from the
coefficient files. Every degree, ordered box, minimum and depth matched
both the archive and the primary receipt, and every leaf minimum was
strictly positive. Altering a comparison margin in a temporary copy of
the primary receipt triggered a field-specific error and exit status 1.
The test suite passed all 113 tests.
[Replay](../../verification/even-radial-d6-d8-20261128/independent_replay.py) · [Independent receipt](../../verification/even-radial-d6-d8-20261128/independent-review.json) · [Primary receipt](../../verification/even-radial-d6-d8-20261128/arithmetic.json)

## Corrections for the theory note

1. **State the full claim.** Include $0<\alpha$ in both parameter ranges
   and give the conditional decay inequality and its time range. The
   endpoint gains $11/2000$ and $3/1000$ are correct against the named
   $d\le7$ and $d\le9$ baselines. If describing the full ladder, include
   the dedicated $d=1$ record $1141/1250$ explicitly.
   [Scope and endpoints](../../theory/even-radial-d6-d8-20261128.md#scope-and-exact-claim) · [Baseline records](../../README.md#general-data-coefficient-certificates-and-static-ceilings)
2. **Specify the radial domains and the tail mass.** Use $r>0$ in the
   Jensen inequalities, since both Bessel functions diverge at zero.
   Define $W_D=e^{-r}r^2/w_D$ on $r>0$ and $W_D(0)=0$ to include the
   first cell endpoint. Use $b_*=\sum_{j=0}^{95} b_j$ for the currently
   undefined $M_0$. Both displayed tail factors are correct. The
   decreasing $D_*$ bound applies on $[r_L,r_R]\cap(0,\infty)$.
   [Theory note](../../theory/even-radial-d6-d8-20261128.md) · [Finite cells and tail](../contract-even-radial-d6-d8.md#dual-point-evaluation-and-outward-integration)
3. **Correct the dual boundary sign and identify $q_0$.** Let
   $P=re^{-\beta r}g_0$, $S=re^{-\beta r}s_0$, and
   $Q=S'-P''=re^{-\beta r}q_0$. Then
   $\int(P f''+S f'+Qf)=[P f'-P'f+S f]_0^\infty=f(0)$.
   The expression evaluated at zero is $-f(0)$ because $P'(0)=1$ and
   $P(0)=S(0)=0$. At infinity it vanishes. Origin cancellation makes
   $q_0$ a polynomial. Using $P$ here keeps $G$ available for the entropy
   multiplier. State $K<K_{\rm cert}$ and $\mathcal Q_\alpha\ge Kv^2$
   as separate inequalities.
   [Dual evaluation](../contract-even-radial-d6-d8.md#dual-point-evaluation-and-outward-integration)
4. **Print the canonical fractions.** Replace `86948/100000` and
   `85658/100000` with `21737/25000` and `42829/50000`, respectively.
   The strict capacity decimals and all counts in the table are correct.
   [Parameter table](../../theory/even-radial-d6-d8-20261128.md#certified-parameter-summary-and-verification)

## Contract audit

- **Signal and radial reduction.** Expanding $u=v-\Delta v$ gives
  $B(u^2)=v^2+2B|\nabla v|^2+B(\Delta v)^2$. Expanding
  $\nabla\cdot[(v-\Delta v)\nabla v]$ with Bochner's identity gives the
  stated $\mathcal Q_\alpha$, including the $+3\alpha/2$ coefficient of
  $B|\nabla v|^2$. Rotational averaging preserves $f(0)$ and Jensen
  applies to the squared norms of the rotated derivatives. With
  $m=D-1$, integration of the cross term subtracts
  $(1-\alpha)m(w_D/r)'(f')^2$ from the integrand and gives the stated
  positive $L_D/r$ term. The boundary vanishes using $f'=O(r)$,
  $w_D\sim r/(D-2)$ and positive-time derivative bounds. The resolvent
  heat representation gives unit mass and the displayed Yukawa
  normalization. The Bessel recurrences, $w_D'/w_D$ and both limits of
  $L_D$ agree with the standard identities.
  [Bessel derivatives and recurrences](https://dlmf.nist.gov/10.29) · [Bessel limiting forms](https://dlmf.nist.gov/10.30)
- **Riccati, Jensen and quadrature.** Both residuals and product derivatives
  have the stated signs. With $b\to2$ and bounded $L_D-\ell_D$, backward
  integration kills the terminal term and gives the positive residual
  integral. The origin limits of $r\ell_D$ are $15/4$ and $49/9$.
  Under $\cosh t=1+2z^2/r$, the extra $\mathrm K_1$ factor is handled by
  $(z/\sqrt{r+z^2})'=r/(r+z^2)^{3/2}$. The Jensen integrands have positive
  second derivatives, and the degree 79 Taylor remainder is positive
  for negative arguments. The substitution $y=\sinh t$ proves the
  strict $1/r$ bound. The root enclosure rounds upward, so its reciprocal
  rounds the kernel bounds downward. The $A_4$ panel is rounded as a
  single term. Since $D_*$ decreases, its reciprocal is bounded above
  at the right endpoint. The three energy terms are individually rounded
  upward before summation, followed by upward rounding of each cell
  integral. The reciprocal of $T_{16}(\gamma h)$ is an upper bound on
  $e^{-\gamma h}$. Rounding the step and its iterates upward preserves
  this comparison. The integrated quadratic majorant gives the factor
  $h[1-\gamma h/2+(\gamma h)^2/6]$. On the tail the factors at $T$ sum
  to $T+2$ and $T^2+4T+8$. The moment $k!/\gamma^{k+1}$, the single exponential
  factor at $T$, and the final upward rounding give the stated bound.
  [Bessel integral representation](https://dlmf.nist.gov/10.32.E9) · [Quadrature contract](../contract-even-radial-d6-d8.md#dual-point-evaluation-and-outward-integration)
- **Rectangle and parameter descent.** Constant extension preserves the
  squared Hessian and gradient norms and the resolvent by heat
  marginalization. The affine signal formula and $B(u^2)\ge v^2$ give
  the same $K$ at smaller parameters. For $\bar V>1$ and $a<1$, the
  lower capacity $(1-\alpha'\bar V)/(1-\alpha')$ decreases with
  $\alpha'$ and the upper capacity $(1-\alpha'a)/(1-\alpha')$
  increases. The endpoint strict inequalities therefore suffice.
  Bounded drift and reaction give a positive finite-time floor from
  $\inf u_0>0$. Whole-space scalar comparisons give the signal upper
  bound first, then the density lower bound, then the density upper bound.
  The signal floor follows from $B1=1$ and positivity.
  [Comparison contract](../contract-even-radial-d6-d8.md#comparison-rectangle-and-smaller-parameters)
- **Entropy and analytic bridge.** The Legendre convention, anchors, mean
  curvature normalization, continuity and one-sided shape inequalities
  agree with the reconstructed pieces. For each equilibrium product the
  two maps cover the product and division by $\rho^2$ retains the
  directional quadratic term at $\rho=0$. The two scaling identities
  preserve strict margins since $R\ge0$ and $c\ge0$. With $F=0$, the
  chemotactic potential term is $+c\alpha\lambda\int\phi u|\nabla v|^2$
  and the potential reaction
  is $-c\lambda\int\phi u(u-1)(v-1)$. The weighted elliptic test gives
  $\int\phi G(v)(u-v)=\int\phi G'(v)|\nabla v|^2+\int G(v)\nabla\phi\cdot\nabla v$,
  which yields the sign of $G$ in $\mathcal J$ and the gradient coefficient
  $G'-c\alpha u$. The closed-segment derivative inequalities are
  one-sided at knots. Vanishing spatial gradients on knot level sets
  permit the almost-everywhere chain rules. The potential coercivity
  follows from the exact identity
  $\int\phi qz=\int\phi(z^2+|\nabla z|^2)-\tfrac12\int\Delta\phi\,z^2$.
  The first and second derivatives of $\phi$ are bounded by
  $O(\varepsilon)\phi$ uniformly in the center. For
  $w=B(\phi q)-\phi z$, the source in
  $(I-\Delta)w=2\nabla\phi\cdot\nabla z+z\Delta\phi$ is therefore
  $O(\varepsilon)$ in weighted $L^2(\phi^{-1}dx)$ relative to
  $\|(z,\nabla z)\|_{L^2(\phi dx)}$. The exponential moments of the
  resolvent kernel and its gradient supply the corresponding commutator
  bounds by weighted Young's inequality. A uniform positive-time
  Hölder bound allows interpolation on translated unit balls to obtain
  uniform density decay. Convolution then gives signal decay in
  $W^{1,\infty}$. Whole-space comparison, regularity, weighted
  absorption and these passages remain subjects of external PDE review.
  [Positive-potential criterion](../../theory/dimension-dependent-potential-criterion.md) · [Analytic bridge](../contract-even-radial-d6-d8.md#analytic-bridge-and-receipts)
