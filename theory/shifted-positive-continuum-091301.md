# A strict global entropy on the shifted rectangle at alpha 0.91301

The shifted-floor comparison at $\alpha=91301/100000$ gives the exact
rectangle

$$
R=[a,M]\times[a,V],\qquad
 a=\frac{2671407639}{5000000000},\quad
 V=\frac{5221864213}{5000000000},\quad
 M=\frac{14719956983}{2500000000}.
$$

Thus $a=0.5342815278$, $V=1.0443728426$ and $M=5.8879827932$.
The [descriptor and seven-stage floor proof](../verification/continuum-20261016/shifted-positive-091301/descriptor.json)
use the [shifted-floor calibration](shifted-floor-calibration.md).
The PDE setting is the normalized whole-line logistic Keller–Segel system,
every $\lambda>0$, global bounded classical solutions, and initial density
in $BUC(\mathbb R)$ with positive infimum.

**Theorem.** On this rectangle there exist convex
$h\in C^{1,1}([a,M])$, $G\in W^{1,\infty}([a,V])$ and

$$
c=\frac{22828945395383750000000}{125000000000002099177351}
  >0
$$

with $h(1)=h'(1)=G(1)=0$, $h''>0$ and
$m(r)=G'(r)-c\alpha r>0$ almost everywhere, such that

$$
\int_a^M h''(s)\,ds+\int_a^V m(r)\,dr+c=1
$$

and, for every $(s,r)\in R$,

$$
\begin{aligned}
J(s,r)
 &=s(s-1)h'(s)-[\alpha(sh'(s)-h(s))+G(r)](s-r)
   +c s(s-1)(r-1)\\
 &\ge\frac{611}{250000000}\bigl[(s-1)^2+(r-1)^2\bigr].
\end{aligned}
$$

Consequently the normalized continuous-function optimization values on
this fixed rectangle satisfy

$$
P_{\rm reg}=P_{\rm ac}=P_{\rm BV}
\ge\frac{611}{250000000}=0.000002444>0.
$$

The equality follows from the
[regularization theorem](continuum-regularization-gap.md).

**Proof.** The [fixed rational witness](../verification/continuum-20261016/shifted-positive-091301/entropy.json)
defines $k=h''$ on 21 intervals and $m$ on 15 intervals by degree-12
Bernstein polynomials. Their smallest control values are respectively

$$
\frac{125000000000}{125000000000002099177351}>0,
\qquad
\frac{494281158142500000000}{125000000000002099177351}>0.
$$

Exact anchored integration gives

$$
h'(s)=\int_1^s k(t)\,dt,\qquad
h(s)=\int_1^s h'(t)\,dt,\qquad
G(r)=\int_1^r [m(t)+c\alpha t]\,dt.
$$

These formulas join every interval into one global entropy: $h$ and $h'$
are continuous across all density knots, and $G$ is continuous across all
signal knots. The positive controls give the claimed regularity and
convexity. Direct rational integration verifies the unit normalization.

The [full-domain replay](../verification/continuum-20261016/shifted-positive-091301/README.md)
checks the polynomial residual
$J-\frac{611}{250000000}[(s-1)^2+(r-1)^2]$ on all 315 density–signal cells.
Four cells touch equilibrium in both coordinates. Each is covered by two
radial triangle charts, where the common quadratic radial factor is
removed exactly. This produces 319 polynomial charts. Exact Bernstein
subdivision proves their nonnegativity on 1241 leaves, with maximum depth
12. The separate direct-$J$ reconstruction verifies the complete cover
and every leaf. The descriptor matches the entropy's exact $\alpha,a,V,M$,
and its seven scalar stages and ten rejection controls pass. $\square$

This advances the [strict positive endpoint at 0.913](shifted-positive-continuum-0913.md)
by $10^{-5}$. The construction adds density knots at $0.55$ and $0.94$ and
a signal knot at $0.97$, then uses exact counterexamples and continuous
local minima to refine a finite candidate pool. The theorem certifies the
final rational entropy on the entire rectangle. Its potential coefficient
is approximately $0.1826315632$.

The [independent review](../docs/reviews/shifted-positive-091301-20261016.md)
binds the witness, proof receipts, floor descriptor and reused verification
programs. This increment records continuous entropy optimization.
General-data coefficient stabilization keeps its accepted PDE contract.
