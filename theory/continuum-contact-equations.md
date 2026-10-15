# Continuous one-dimensional entropy contact equations

The normalized logistic Keller–Segel model is

\[
u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),
\qquad v=(I-\partial_x^2)^{-1}u\quad\text{on }\mathbb R.
\]

The general-data setting is `0<alpha<1`, every `lambda>0`, bounded global
classical solutions, and initial density `u0 in BUC(R)` with positive
infimum. The [piecewise entropy contract](../docs/contract-piecewise-1d.md)
reduces stabilization to a joint inequality on an eventual comparison
rectangle. This note studies the continuous function problem behind that
criterion: multiplier envelopes, contact equations, degenerate lines, and
conditional analytic branches.
The [continuous optimization formulation](continuum-entropy-optimization.md)
supplies the accompanying primal and dual framework.

The two Puiseux branches constructed below are genuine local solutions of
the zero-margin contact equations. A complete coefficient construction
requires their extension and feasible joining across the full rectangle.
The fixed accepted endpoint remains described by
[the alpha=73/80 certificate](piecewise-floor-09125.md).

## Variables and the complete criterion

Write

\[
q=s-1,\quad z=r-1,\quad d=s-r=q-z,\quad \beta=1-\alpha,
\quad D=\beta q+\alpha z,
\]

\[
H=sh'-h,\quad
P= s qh'-[\alpha H+G(r)]d+c s qz-\delta(q^2+z^2).
\]

The required inequality is `P >= 0` on the entire comparison rectangle. The
rectangle is `[a,M] x [a,V]`, with `0<a<1<V,M`, `c>=0`, and `delta>=0`.
The anchors are `h(1)=h'(1)=G(1)=0`; the shape conditions are `h'' >= h0` and
`m=G'-c alpha r >= m0`, with positive `h0,m0` in a strict certificate. Limit
branches below set some margins to zero explicitly.

## Eliminating G by envelopes and monotone selection

For `d != 0`, define

\[
\Phi_\delta(s,r)=
\frac{s qh'(s)+c s qz-\delta(q^2+z^2)}{s-r}
-\alpha H(s).
\]

Then exactly

\[
L(r):=\sup_{a\le s\le M,\ s<r}\Phi_\delta(s,r)
\ \le G(r)\le\
U(r):=\inf_{a\le s\le M,\ s>r}\Phi_\delta(s,r).
\]

An empty lower side has value minus infinity; an empty upper side has value
plus infinity. The diagonal must also satisfy the separate inequality

\[
P(r,r)=r(r-1)[h'(r)+c(r-1)]-2\delta(r-1)^2\ge0.
\]

These statements together are equivalent to the joint pointwise inequality
for a fixed `h,c,G,delta`. Pointwise `L <= U` alone does not impose the shape
condition on `G`.

Put

\[
b(r)=\frac{c\alpha}{2}(r^2-1)+m_0(r-1),\qquad
\ell=L-b,\quad u=U-b,\quad g=G-b.
\]

The remaining condition is a nondecreasing `g`, anchored by `g(1)=0`, between
`ell` and `u`. Necessary order constraints are

\[
\ell(r_1)\le u(r_2)\quad(r_1\le r_2),\qquad
\ell(r)\le0\ (r\le1),\qquad u(r)\ge0\ (r\ge1).
\]

For bounded finite obstacles these constraints also give a bounded monotone
selection: take the running supremum of the lower obstacle and enforce zero
at and to the right of the anchor, with a sufficiently low constant floor
where the lower obstacle is absent. The inequalities place this selection
below the upper obstacle. This gives a BV selection. With potentially
unbounded obstacles, a bounded selection additionally needs a uniform finite
cap `ell<=B,u>=-B`; empty sides remain unconstraining.

There is also an exact Lipschitz selection criterion. First check
`ell(1)<=0<=u(1)` and then impose
the anchor by replacing both obstacles at one by zero. For a fixed finite
`Lambda>=0`, a nondecreasing selection with Lipschitz constant at most
`Lambda` exists exactly when

\[
\ell(t)-\Lambda(t-r)_+\le u(r)\qquad\hbox{for all }t,r.
\]

Necessity follows from monotonicity and the Lipschitz bound. The explicit
minimal selection is

\[
g(r)=\sup_t[\ell(t)-\Lambda(t-r)_+].
\]

Every ramp is nondecreasing and `Lambda`-Lipschitz, so their supremum has both
properties; the criterion places it below `u`, and the term `t=r` places it
above `ell`. The anchor makes it finite and forces `g(1)=0`. Thus existence
of some finite `Lambda` gives an exact criterion for a `W1,infinity`
multiplier selection. Pointwise envelope separation alone does not supply
this finite-Lipschitz condition.

The order constraint eliminates `G` through four-point linear inequalities:
for every `s1 < r1 <= r2 < s2`,

\[
\Phi_\delta(s_1,r_1)-b(r_1)
\le\Phi_\delta(s_2,r_2)-b(r_2).
\]

The anchor constraints are also linear in `h,h',c,delta,m0`. Thus the full
BV relaxation can be written using `h,c` alone. This does not prove that a
finite subset of four-point constraints determines an optimum.

At `r=1`, the envelope expression has the particularly useful form

\[
\Phi_\delta(s,1)=\beta s h'(s)+\alpha h(s)-\delta(s-1).
\]

For `s<1`, feasibility therefore forces

\[
\beta s[-h'(s)]-\alpha h(s)\ge\delta(1-s).
\]

At zero margin, a whole interval of equality here solves the explicit ODE
`h(s)=C s^{-alpha/beta}`. It can occur only on a separated interval: the
anchor at one rules out a positive such solution all the way to one.

## Pairwise stationarity, boundaries, and interfaces

The exact first derivatives are

\[
\begin{aligned}
P_s={}&sD h''+(2s-1)h'-\alpha H-G
+c(2s-1)z-2\delta q,\\
P_r={}&\alpha H+G-dG'+c s q-2\delta z.
\end{aligned}
\]

A smooth interior contact requires `P=Ps=Pr=0`. Define

\[
T=(2s-1)r-s^2=(1+2q)z-q^2.
\]

Eliminating the contact value gives the identities

\[
\boxed{\ sDd\,h''
=T(h'+cz)+\delta(q^2-2qz-z^2)\ },
\]

\[
\boxed{\ d^2G'
=sq[h'+cq]-\delta(q^2+2qz-z^2)\ }.
\]

The first displayed equation must not be divided by `D` on its zero line.
Both formulas arise from the exact identities `d Ps - P` and `d Pr + P`,
respectively, so their residuals are directly checkable.

At a boundary contact, stationarity is replaced by its inward sign:

| Boundary | Necessary derivative sign |
|---|---|
| `s=a` | `Ps >= 0` |
| `s=M` | `Ps <= 0` |
| `r=a` | `Pr >= 0` |
| `r=V` | `Pr <= 0` |

At an interior knot, use the derivative from the left `<=0` and the derivative
from the right `>=0`. In particular a curvature jump changes `Ps` by
`s D (h''+ - h''-)`; a signal slope jump changes `Pr` by
`-d (G'+ - G'-)`. A stationarity equation on only one segment does not replace
these two one-sided conditions.

At a twice differentiable interior contact, the Hessian must be positive
semidefinite:

\[
\begin{aligned}
P_{ss}&=2h'+[(4s-2)-\alpha(3s-r)]h''+sD h'''
+2cz-2\delta,\\
P_{sr}&=\alpha s h''-G'+c(2s-1),\\
P_{rr}&=2G'-(s-r)G''-2\delta.
\end{aligned}
\]

A smooth nonconstant curve of exact interior contacts has a Hessian null
tangent. For a graph `s=s(r)`, `Pss s'+Psr=0` and `Psr s'+Prr=0`; hence
`det Hessian=0`. An isolated contact may have a positive definite Hessian.
These are pairwise contact conditions, not the functional KKT system for
optimizing over all `h,G,c`; the latter also requires the dual measures and
complementarity.

## Degenerate lines and equilibrium cones

On the diagonal `s=r`, the multiplier cancels. At `delta=0`, strict convexity
and `c>=0` exclude non-equilibrium diagonal contacts. The equilibrium
`(1,1)` is always a zero of order at least two and must be treated by its
one-sided directional form.

On `D=0`, `z=-beta q/alpha`, and the full criterion reduces exactly to

\[
P=q h(s)-\frac q\alpha G(r)
-\frac{c\beta}\alpha s q^2
-\delta q^2\frac{\alpha^2+\beta^2}{\alpha^2}.
\]

Consequently, for `q>0`,

\[
G(r)\le\alpha h(s)-c\beta s q
-\delta q\frac{\alpha^2+\beta^2}{\alpha},
\]

and the inequality reverses for `q<0`. These are feasibility conditions;
stationarity imposes more. At a zero-margin smooth interior contact on this
line, away from `T=0`, the first contact equation gives `h'+cz=0`, and the
second then gives

\[
G'=c\alpha s,\qquad m=c(s-1).
\]

Thus `c>0,m>=0` exclude the density-below-one half of this generic degenerate
contact line. The exceptional non-equilibrium point is

\[
s_*=(2-\alpha)^{-1},\qquad r_*=[\alpha(2-\alpha)]^{-1}.
\]

It must be kept separate. For `delta>0`, `D=T=0` would require
`delta q^2 (1-2 beta^2)/alpha^2=0`, so it cannot be an interior contact when
`alpha>1-1/sqrt(2)`.

Let `k_sigma=h''(1 sigma)` and `g_tau=G'(1 tau)`. In a quadrant with density
sign `sigma` and signal sign `tau`, the directional quadratic form is

\[
P_2=[\beta k_\sigma-\delta]q^2
+[\alpha k_\sigma-g_\tau+c]qz
+[g_\tau-\delta]z^2.
\]

Set `A=beta k-delta`, `B=alpha k-g+c`, `C=g-delta`. The quadrant test is
`A,C>=0` and `epsilon B >= -2 sqrt(A C)`, where `epsilon=+1` in the same-sign
quadrants and `epsilon=-1` in opposite-sign quadrants. A full positive
semidefinite matrix test can be stronger than this quadrant test.

The `D=0` direction removes the unknown density curvature even at quadratic
order: at `(q,z)=(alpha,-beta)`, or its negative, `J2=beta m(1 sign z)`.
Consequently every strict margin with these traces satisfies the local
necessary cuts

\[
m(1\pm)\ge\delta\,\frac{\alpha^2+\beta^2}{\beta}.
\]

For example, put `g/c=alpha+eta`, `k/c=K`, `delta=0`, with `c>0`. The full
quadratic matrix is positive semidefinite precisely when

\[
K\in\left[
\frac{\alpha\beta+(2-\alpha)\eta-2\sqrt{\beta\eta(\alpha+\eta)}}{\alpha^2},
\frac{\alpha\beta+(2-\alpha)\eta+2\sqrt{\beta\eta(\alpha+\eta)}}{\alpha^2}
\right].
\]

This is also the opposite-cone criterion when `B>=0`; for `eta<beta` that
sign is automatic. When `B<0`, the opposite cone is automatically easier and
the full-matrix upper bound is not necessary. At `eta=0`, the allowed interval
collapses to `K=beta/alpha`, with zero directional coercivity. Positive `m`
opens a curvature interval of width of order `sqrt(eta)`; a strict positive
`delta` cannot coexist with `m(1 tau)=0` in the corresponding opposite cone.

## Exact active branches at zero margin

### A signal interval with m=0

Assume `delta=0,c>0`, and `G/c=alpha(r^2-1)/2+C0` on a signal interval.
On a smooth non-diagonal contact branch `r=rho(s)`, let

\[
p=h'/c=\frac{\alpha r(s-r)^2}{s(s-1)}-(s-1),
\]

\[
K=h''/c=\frac{T}{sD}
\left[\frac{\alpha r(s-r)}{s(s-1)}-1\right].
\]

The graph satisfies the rational ODE

\[
\boxed{\quad
\rho'(s)=\frac{\alpha\rho-2s+1-\alpha sK}
{\alpha(3\rho-s)}.\quad}
\]

It is the same equation obtained from `K=p_s+p_r rho'`. The derivation uses
`q,d,D,3r-s != 0`. Its integration constants, anchors, and contact value must
be supplied. The density curvature and corrected multiplier conditions still
have to be checked.

There is a stronger exact global statement on this signal interval. A double
contact at `r=rho` forces the cubic factorization

\[
\boxed{\quad P(s,r)/c=
\frac\alpha2[r-\rho(s)]^2[r-s+2\rho(s)].\quad}
\]

If `rho` is interior to `[l,u]`, this cubic is nonnegative on that whole
interval exactly when `s-2 rho <= l`. The local Hessian test only gives
`s<=3 rho`. Thus the third root gives a concrete global condition that is
stronger than stationary contact alone. For a constant positive `m=mu`, the
third root becomes `s-2 rho-2 mu/(c alpha)`.

### The equilibrium singularity has two genuine Puiseux branches

For the non-diagonal `m=0,delta=0,c>0` branch approaching `(1,1)`, an ordinary
Taylor tangent has to be `r-1=-(beta/alpha)(s-1)+...`. The next coefficient of
the ODE residual is `-beta/alpha^2`, independent of the ordinary quadratic
coefficient. A Taylor expansion in `s-1` therefore fails.

Set instead

\[
s=1-x^2,\qquad
r=1+\frac\beta\alpha x^2+x^3 y(x).
\]

The exact equation is `x y'=F_alpha(x,y)`, a rational function analytic near
`(0,y0)` for either

\[
y_0=\pm\sqrt{\frac\beta{2\alpha^3}}.
\]

The accompanying script constructs `F` from the contact identities and checks

\[
F(0,y)=\frac\beta{\alpha^3y}-2y,\quad
F_x(0,y)=-\frac2\alpha,\quad F_y(0,y_0)=-4.
\]

These identities give actual local analytic solutions, not just formal
coefficients. Put `z=y-y0` and `R(x,z)=F(x,y0+z)+4z`. Then
`R(0,0)=R_z(0,0)=0`, and

\[
z(x)=\int_0^1 t^3 R(tx,z(tx))\,dt.
\]

On a sufficiently small complex disk, this map preserves a bounded ball of
holomorphic functions `z=O(x)` and is a contraction in the norm
`sup |z(x)/x|`: the forcing is `O(x)`, and the local Lipschitz factor in `z`
is `O(|x|+|z|)`. It yields a unique analytic branch for each sign of `y0`.
Reality follows by uniqueness. In particular,

\[
r=1+\frac\beta\alpha(1-s)
\pm\sqrt{\frac\beta{2\alpha^3}}(1-s)^{3/2}
-\frac2{5\alpha}(1-s)^2+O((1-s)^{5/2}).
\]

Define `h'` from `p` and integrate from the anchor. The elimination identities
give `(P/d)'=0` along the generated branch. Since `P/d -> 0` at one, the
branch really satisfies `P=Ps=Pr=0`. Moreover,

\[
h''/c=\beta/\alpha+3y_0\sqrt{1-s}+O(1-s).
\]

The density curvature is positive sufficiently near one. The third root is
near minus one, so the cubic factorization also supplies nonnegativity across
any fixed nearby positive signal interval on which that quadratic `G` is
used. This is a conditional half-box construction; it does not settle the
extension to the full comparison rectangle or prove an optimal structure.

On the `s=1+x^2` side, the analogous real Puiseux ansatz has leading residual
`-(2 alpha^3 y0^2+beta)/alpha^2`, so there is no real branch of that form.
A stronger local obstruction is available for a whole `m=0` signal plateau
immediately below one. Its opposite cone forces `h''(1+)/c=beta/alpha`.
Along `D=0,q>0`,

\[
P=-\frac{c\beta}{2\alpha^2}q^3+o(q^3)<0.
\]

This uses only a finite one-sided `h''(1+)`: the coefficient of `h'` cancels
exactly on `D=0`. Thus such a signal plateau cannot support the full local
criterion. The result does not cover arbitrary convex `C1` functions without
first deriving the required quadratic trace.

The independently derived adjoint condition in
[global entropy obstacles](continuum-global-obstacles.md), Sections 1–2,
removes the trace assumption: it excludes a zero-`m` interval reaching one
from below for arbitrary admissible `C1` entropy. Its characteristic endpoint
resonance at exponent minus one is exactly the exceptional contact point
`(s*,r*)` above. The cubic calculation here supplies the local geometric
interpretation of that stronger obstruction.

### A density interval with h''=0

Let `h=A s+B`, `delta=0`. Interior contact gives
`T[A+c(r-1)]=0`. Its nonhorizontal branch is explicit:

\[
r=\frac{s^2}{2s-1}\ge1\quad(s>1/2),\qquad
s=r\pm\sqrt{r(r-1)},
\]

\[
G(r)=(2s-1)A+c(s-1)^2+\alpha B.
\]

For a fixed `r`, the exact factorization is

\[
P(s,r)=[A+c(r-1)]\,[s-\sigma(r)]^2.
\]

Thus `A+c(r-1)>=0` makes the joint inequality valid across the entire density
interval with that affine `h`. The multiplier constraint must still be
checked. The alternative horizontal branch needs its own signal-knot or
boundary conditions; it cannot be assumed to satisfy `Pr=0` for a whole
smooth interior curve.

At the lower signal boundary `r=a`, a particularly simple tail is possible:

\[
h=A s+B,\quad A=c(1-a),\quad G(a)=\alpha B
\quad\Longrightarrow\quad P(s,a)=0
\]

for the whole affine tail. Boundary stationarity uses `Pr>=0`, rather than
`Pr=0`.

This tail admits a whole-interval elimination. If its starting point satisfies
`b>V` and `b>=V+sqrt(V(V-1))`, then, for every `a<=r<=V`,

\[
\frac{d}{ds}\frac{s(s-1)}{s-r}
=\frac{(s-r)^2+r(1-r)}{(s-r)^2}\ge0\qquad(s\ge b).
\]

Using the tail relations,

\[
P=c(r-a)s(s-1)-[G(r)-G(a)](s-r).
\]

Therefore the inequality on the entire finite or infinite affine tail is
equivalent to the single density-edge condition

\[
G(r)-G(a)\le\frac{c(r-a)b(b-1)}{b-r},\qquad a\le r\le V.
\]

Its lower-boundary derivative limit is
`G'(a)<=c b(b-1)/(b-a)`. This compresses a long density tail into a
one-variable multiplier upper envelope. It does not certify the remaining
density interval.

The preceding explicit branches reduce a *chosen finite active-set ansatz*
to ODE shooting, algebraic switch/anchor equations, and whole-interval factor
signs. They do not prove that all optimizers have a finite active set, nor
that these particular branches concatenate feasibly.

## Exact diagnostics of the alpha=73/80 witness

The [fixed coefficient record](../certificates-piecewise-1d/one-d-09125/coefficients.json)
has `a=.5377876826`, `V=1.0443217281`, `M=5.8202141772`,
`alpha=73/80`, `c=.297580522431238`, and `delta=1e-7`. Its exact one-sided
traces are evaluated directly from the rational Legendre rows.

| Quadrant `(q,z)` | `h''(1 sign q)` | `G'(1 sign z)` |
|---|---:|---:|
| `--` | 1.606258602959749 | .417140684454610 |
| `-+` | 1.606258602959749 | 1.009838596180128 |
| `+-` | .393741397040251 | .417140684454610 |
| `++` | .393741397040251 | 1.009838596180128 |

All four quadrant tests for `P_delta` pass in exact rational arithmetic.
The witness uses distinct one-sided curvatures and signal slopes. Each
quadrant therefore has its own coefficients in the equilibrium cone test.

The affine-tail relations are also visible in exact integrated values:

| Quantity | Fixed witness | Zero-margin tail target | Difference |
|---|---:|---:|---:|
| `h'(3)` | .137554532869 | `c(1-a)=.137545382886` | .000009149983 |
| `h(3)-3h'(3)` | -.209260660128 | `G(a)/alpha=-.209254986162` | -.000005673966 |

The verification receipt records the full rational values. These diagnostics
connect the accepted piecewise witness to the exact branch equations.

## Reproduction and independent review

The [symbolic verification script](../verification/continuum-20261015/contact/verify_contact_algebra.py)
uses the additional research dependency SymPy 1.14.0 and Python's standard
library. Run from the repository root:

```sh
python verification/continuum-20261015/contact/verify_contact_algebra.py
```

An alternative output path leaves the archived receipt intact:

```sh
python verification/continuum-20261015/contact/verify_contact_algebra.py --output /tmp/contact-algebra-receipt.json
```

The script locates the repository from its own file path. Its
[deterministic receipt](../verification/continuum-20261015/contact/contact-algebra-receipt.json)
binds the source, this note, and the accepted coefficient input by SHA256.
It checks 26 exact symbolic identities, the four exact equilibrium
quadrant conditions, and the rational tail diagnostics. In particular it
reconstructs the desingularized vector field from the original contact
identities before verifying its equilibrium coefficients.

The [independent review](../verification/continuum-20261015/reviews/contact-independent-review.json)
binds the final note, script, and receipt and records the separate
verification of the local analytic existence and actual-contact closure.
The established coefficient checker supplies continuous-domain acceptance
for fixed witnesses; this symbolic record supplies the contact identities
and conditional local constructions used for further research.
