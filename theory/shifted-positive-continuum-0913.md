# A strict global entropy on the shifted rectangle at alpha 0.913

For the normalized whole-line logistic Keller–Segel system, the
[shifted-floor calibration](shifted-floor-calibration.md) at $\alpha=913/1000$
supplies the eventual comparison rectangle

$$
R=[a,M]\times[a,V],\qquad
a=\frac{534356721}{1000000000},\quad
V=\frac{2610928161}{2500000000},\quad
M=\frac{29432891599}{5000000000}.
$$

The PDE setting is every $\lambda>0$, global bounded classical solutions,
and initial density in $BUC(\mathbb R)$ with positive infimum. This note
settles positivity of the normalized continuous entropy optimum on this
fixed rectangle.

**Theorem.** There exist convex $h\in C^{1,1}([a,M])$,
$G\in W^{1,\infty}([a,V])$, and

$$
c=\frac{3836953396606875000000}{20833333333333619034191}>0,
$$

such that $h(1)=h'(1)=G(1)=0$, $h''>0$ and $m=G'-c\alpha r>0$ almost
everywhere,

$$
\int_a^M h''(s)\,ds+\int_a^V m(r)\,dr+c=1,
$$

and, throughout $R$,

$$
\begin{aligned}
J(s,r)&=s(s-1)h'(s)-[\alpha(sh'(s)-h(s))+G(r)](s-r)
       +c s(s-1)(r-1)\\
&\ge\frac{2047}{2500000000}\bigl[(s-1)^2+(r-1)^2\bigr].
\end{aligned}
$$

Consequently the normalized regular, absolutely continuous and completed
BV optimization values satisfy

$$
0<\frac{2047}{2500000000}
\le P_{\rm reg}=P_{\rm ac}=P_{\rm BV}
\le\frac{34788681133}{200000000000000}.
$$

The lower and upper bounds are $0.0000008188$ and $0.000173943405665$.
The upper bound is the [preceding 461-state dual certificate](shifted-positive-continuum-091295.md).
Equality of the function-class values follows from the
[regularization theorem](continuum-regularization-gap.md).

**Proof.** The [fixed rational witness](../verification/continuum-20261016/shifted-positive-0913/entropy.json)
specifies $h''$ on 19 intervals and $m$ on 14 intervals by Bernstein
polynomials of degree 12. Every control value is positive. Exact anchored
integration constructs $h,h',G$, with the stated regularity, continuity and
normalization. The potential coefficient is the positive fraction above.

The [full-domain replay](../verification/continuum-20261016/shifted-positive-0913/README.md)
substitutes these rational polynomials into the displayed joint residual.
It checks 270 polynomial charts, including the eight radial triangle
charts covering the four cells adjacent to equilibrium. Their common
quadratic radial factor is removed exactly. Bernstein subdivision gives
1129 nonnegative leaves with maximum depth 18. A separate direct
reconstruction of $J$ verifies each leaf and the complete chart coverage.
Thus the joint inequality holds on all of $R$.

The rectangle agrees exactly with the previously verified
[shifted-floor descriptor](../verification/continuum-20261016/shifted-floor/shifted-0913-descriptor.json).
Its seven strict scalar stages remain the comparison input for this
entropy construction. The upper bound follows from the fixed dual, and
the regularization theorem gives equality of the three values. $\square$

The candidate search used the convex structure of the function problem:
it combined degree-12 candidates from finite relaxations and then fixed
rational coefficients. The proof above verifies the resulting global
entropy directly. It completes the sign determination left open in the
[0.91295 research increment](shifted-positive-continuum-091295.md).

Together with the [global-contact obstruction at 0.915](shifted-global-contact-obstruction.md),
this gives a strict positive-potential global entropy at 0.913 and a
complete obstruction to positive-potential contact closure at 0.915 on
their respective shifted rectangles. The
[independent review](../docs/reviews/shifted-positive-0913-20261016.md)
records the mathematical and exact-arithmetic checks. These records concern
continuous entropy optimization; coefficient stabilization records use
their separately accepted PDE contract.
