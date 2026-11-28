# Phase 2B independent arithmetic review

- `independent-stdlib-fraction-replayed: passed`
- `pde_reviewed: false`

## Scope and receipt comparison

The claim is conditional uniform exponential decay of
`||u(t)-1||∞ + ||v(t)-1||W^{1,∞}` for $t\ge1$ in the normalized logistic
Keller–Segel system on $\mathbb R^d$. It assumes arbitrary $\lambda>0$, a
global bounded classical solution, and $u_0\in BUC(\mathbb R^d)$ with
$\inf u_0>0$. It permits general data without a spatial integrability
condition. The constants may depend on $d,\alpha,\lambda,u_0$. The two
parameter ranges and all table entries in the statement were checked.
[Statement](../../theory/even-radial-d2-d4-20261128.md) · [Contract](../contract-even-radial.md)

| Dimension range | Endpoint | Previous endpoint and exact gain | $K$ | $(a,V,M)$ | $c,\delta$ | $(\beta,N,T,\deg g,\deg s)$ | Checks, leaves, max depth |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $1\le d\le2$ | $437/500$ | $169/200$ through $d=3$, gain $29/1000$ | $18543/20000$ | $(45493/100000,107861/100000,119523/25000)$ | $199413/1000000,113/1250000$ | $(6,16384,8,18,20)$ | $223,593,14$ |
| $1\le d\le4$ | $843/1000$ | $33/40$ through $d=5$, gain $9/500$. Dedicated $d=4$ endpoint $409/500$, gain $1/40$ | $3559/4000$ | $(33463/100000,22479/20000,457269/100000)$ | $196623/1000000,11/62500$ | $(5,8192,8,12,14)$ | $223,519,12$ |

The ranges are $0<\alpha\le\alpha_{\max}$. The gains refer to endpoints
valid throughout the listed dimension range.
[Previous $d\le3$ endpoint](../../theory/radial-refinement-0845.md) · [Previous $d\le5$ endpoint](../../theory/odd-calibrations-20261015.md) · [Dedicated $d=4$ endpoint](../../theory/radial-calibration-20261015.md)

The replay matched both receipts field for field, including source and data
hashes, every entry of $q_0$, both $J_D^+$ values and tails, capacity and all
three strict comparison margins. Both covers were regenerated from
coefficients and matched every archived degree, box, minimum, depth, and
leaf order. Each completed cover has disjoint interiors and exact unit
measure, and all 1,112 leaf minima are strictly positive. The replay
verified continuity of $h,h',G$ at every knot, the equilibrium anchors,
the mean curvature normalization, and quadratic vanishing on all four
pieces touching equilibrium. Twenty-one malformed input or archive
controls were rejected. The shifted-cell bounds also matched direct
Fraction expansion on 10,680 control cells.
[Independent replay](../../verification/even-radial-20261128/independent_replay.py) · [Independent output](../../verification/even-radial-20261128/independent-review.json) · [Original receipts](../../verification/even-radial-20261128/arithmetic.json)

## Adversarial findings

- **The four-dimensional factor-of-ten claim fails as a uniform
  comparison.** At $r=1$, $A_4(1)<\tfrac32\sum_j b_j\le9$ since each
  $b_j\le1/16$. The earlier lower bound in the same normalization is
  $\sqrt{R_4(1)}>1$, from $e^r\mathrm K_1(r)\ge\sqrt{R_4(r)}/r$.
  The ratio is therefore below ten at $r=1$. A comparison on a specified
  interval or of a specified quadrature quantity would require its own
  estimate. The new certificate uses the Jensen bound directly.
  [Statement, mechanism 1](../../theory/even-radial-d2-d4-20261128.md#new-analytic-mechanisms) · [Earlier $d=4$ kernel](../../checker_radial/signal.py)
- **Specify the two-dimensional obstruction and the Taylor justification.**
  For a positive subsolution $f$ of $f''+r^{-1}f'-f\ge0$, with
  $f/\mathrm K_0\to0$ at zero and a bounded quotient at infinity,
  $(r\mathrm K_0^2(f/\mathrm K_0)')'\ge0$. A positive derivative of
  the quotient somewhere would force it to become unbounded at infinity.
  The local obstruction claim should name the operator, residual sign,
  and endpoint class. The sign of the $T_{79}(-2y)$ error follows from
  Taylor's remainder, which applies over the full panel range.
  [Jensen and Riccati contract](../contract-even-radial.md#riccati-and-jensen-bounds)
- **The positive potential formula has a traceable source.** The
  manuscript's reference to `ks-joint-entropy-piecewise-multidim-v1`
  has no corresponding tracked contract in this checkout. The cited
  positive-potential criterion with $F=0$ gives the stated reaction
  term and the gradient margin, using $u\in[a,M]$ and $v\in[a,V]$,
  with the piecewise derivatives interpreted almost everywhere.
  [Positive-potential criterion](../../theory/dimension-dependent-potential-criterion.md)

The formal analytic checks agree with the contract. The Bessel
representations follow by the stated substitution and integration by
parts. The Riccati residual sign gives the backward lower comparison,
and the radial cross term has vanishing endpoint terms under the
specified positive-time bounds. The dual evaluation has the boundary
coefficient $+1$ at zero. The constant extension and three
smaller-parameter identities have the stated direction. Whole-space
comparison, regularity and chain rules, weighted commutator absorption,
and conversion of weighted decay to uniform decay remain PDE review
obligations.
[Analytic bridge](../contract-even-radial.md#analytic-bridge-and-receipts)

*Resolution note (pre-commit):* All three prose clarifications in `theory/even-radial-d2-d4-20261128.md` were corrected prior to committing; `pde_reviewed: false` remains unchanged.
