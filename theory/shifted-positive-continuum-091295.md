# Positive continuous entropies on shifted comparison rectangles

The PDE setting is the normalized logistic Keller–Segel system on the line,

$$
u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),\qquad
v=(I-\partial_x^2)^{-1}u,
$$

with every $\lambda>0$, global bounded classical solutions, and initial
density in $BUC(\mathbb R)$ with positive infimum. The
[shifted-floor calibration](shifted-floor-calibration.md) supplies eventual
density and signal ranges. This note constructs regular feasible points of
the [continuous entropy optimization](continuum-entropy-optimization.md) on
two such rectangles.

## Fixed positive witnesses

For a rectangle $[a,M]\times[a,V]$, write

$$
J(s,r)=s(s-1)h'(s)-[\alpha(sh'(s)-h(s))+G(r)](s-r)
       +c s(s-1)(r-1).
$$

**Theorem.** For each row of the following table, there exist convex
$h\in C^{1,1}([a,M])$, $G\in W^{1,\infty}([a,V])$, and $c>0$, with
$h(1)=h'(1)=G(1)=0$, satisfying

$$
h''>0,\qquad m(r):=G'(r)-c\alpha r>0\quad\hbox{a.e.},
$$

$$
\int_a^M h''+\int_a^V m+c=1,\qquad
J(s,r)\ge\delta\bigl[(s-1)^2+(r-1)^2\bigr]
\quad\text{on }[a,M]\times[a,V].
$$

| $\alpha$ | $a$ | $V$ | $M$ | $\delta$ |
| --- | --- | --- | --- | --- |
| $9129/10000$ | $668884767/1250000000$ | $104435547/100000000$ | $14681402923/2500000000$ | $70001/10000000000$ |
| $18259/20000$ | $5347324571/10000000000$ | $10443633701/10000000000$ | $58795635171/10000000000$ | $21113/10000000000$ |

The witnesses were obtained in the displayed order. Their potential
coefficients are, respectively,

$$
c=\frac{478089122750415000000000}{2250000000000017209844261},\qquad
c=\frac{239959898298015000000000}{1499999999999982906956123}.
$$

**Proof.** The [fixed rational records](../verification/continuum-20261016/shifted-positive/README.md)
specify $h''$ by 19 Bernstein polynomial pieces of degree eight, and
$m$ by 14 such pieces. Every Bernstein control value is strictly positive.
Integrating exactly from 1 constructs continuous $h,h',G$, anchored as
stated. The finite polynomial pieces give the asserted regularity, and
their rational integrals give total mass exactly one.

Substitution into $J-\delta[(s-1)^2+(r-1)^2]$ yields a rational polynomial
on each cell. Four cells meet equilibrium. Each is covered by two
triangular charts; both coordinates scale with a common radial parameter,
and the polynomial has an exact common factor equal to the square of that
parameter. Removing this factor gives an ordinary polynomial certificate
on the chart square, including its radial-zero boundary. All other cells
use ordinary affine rectangle charts.

The rational Bernstein replay certifies all 270 chart polynomials.
The two certificates contain 1025 and 1138 subdivision leaves, respectively,
with maximum subdivision depth 12. An independent direct reconstruction of
$J$ verifies every recorded leaf, including complete chart coverage.
This proves the stated inequality at every point of the full rectangle.

The seven-stage floor descriptors are verified separately by the existing
shifted-test interval replay. Each stage has a strict signal comparison and
a strict density comparison, and each final upper-density comparison is
strict. Thus the rectangles are supplied by the stated one-dimensional
comparison argument. $\square$

In particular, the normalized regular optimization values on these two
rectangles are bounded below by the displayed positive rational margins.
The [regularization theorem](continuum-regularization-gap.md) identifies
the corresponding regular, absolutely continuous and completed BV values.

## Consequence for the theoretical-limit problem

The record at $\alpha=0.91295$ gives a global feasible entropy with a
positive potential coefficient and strict quadratic margin. The
[shifted global-contact theorem](shifted-global-contact-obstruction.md)
determines a zero optimum at $\alpha=0.915$, and excludes global extension
of positive-potential local contact branches there. These are two resolved
points of the rectangle-dependent continuous optimization problem.

At $\alpha=913/1000$, use the PR50 rectangle

$$
a=\frac{534356721}{1000000000},\qquad
V=\frac{2610928161}{2500000000},\qquad
M=\frac{29432891599}{5000000000}.
$$

The [461-state fixed dual](../verification/continuum-20261016/shifted-positive/dual-upper-0913.json)
and its two independent rational replays give the full-function bound

$$
0\le P_{\rm reg}=P_{\rm ac}=P_{\rm BV}
\le\frac{34788681133}{200000000000000}
=0.000173943405665.
$$

The sign of this rectangle's optimum remains a research question. The
positive bound above specifies its current certified range. The lower
records in the theorem concern their own shifted rectangles at 0.9129
and 0.91295.

These records certify continuous entropy feasibility on the specified
rectangles. General-data stabilization records use the repository's
separately accepted coefficient contract. The mathematical and arithmetic
review is recorded in [the independent review](../docs/reviews/shifted-positive-20261016.md).
