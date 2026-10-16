# Independent AI review of the static-comparison ceiling at 0.914

The two-segment capacity trial and the 269-state zero dual are accepted.
Together they prove the stated upper bound $457/500$ for raw-square
initialization, static density-floor capacity feedback and the complete
convex-entropy joint criterion. The proof covers every
$\alpha\in[457/500,1)$ and the finite or limiting comparison chains
defined in the mechanism theorem.

## Independent exact arithmetic

The independent dual verifier inserts anchored density hinges and signal
steps directly into the displayed joint expression. Prefix sums of the
resulting affine coefficients then evaluate both one-sided traces on
every curvature interval. It imports no project replay or optimization
code. The checks establish:

- 269 strictly positive rational weights and exact mass $\sum_i y_iW_i=1$;
- complete support containment in the declared rectangle;
- 492 density traces and 158 signal traces, all nonpositive;
- strictly negative density-kernel midpoints on all 245 internal intervals;
- potential kernel exactly zero;
- rejection of negative mass, outside support, wrong normalization and a
  normalization-preserving mutation with a strictly positive potential kernel.

The capacity verifier independently derives the resolvent from the three
slope jumps of the even piecewise linear density. It checks the resolvent
equation on every region, continuity of the signal and its first
derivative, and the prescribed value and zero derivative at the origin.
It integrates symbolically in $E=e^{-L}$ before applying an 80-term
Taylor bound and unrounded Fraction interval arithmetic. The original
signal quadratic, its reduced three-moment expression, and the two
integration-by-parts identities agree as exact Laurent polynomials.

The independent intervals give

$$
V_*-\mathcal Q_{457/500}(0)>9\cdot10^{-8},\qquad
\frac{d\mathcal Q_\alpha(0)}{d\alpha}<-0.0912,
\qquad \max u<1.27.
$$

They lie inside the primary replay's intervals for both forms of the
quadratic. The primary capacity replay's eight rejection controls were
rerun and all eight passed. The scalar and strict-kernel replay was also
rerun; its output agrees with the archived receipt.

## Analytic checks

Even monotonicity of the trial and the positive resolvent kernel puts the
signal maximum at the origin. Heat smoothing converges uniformly, and
renormalizing by $(Bf_\varepsilon)(0)$ preserves the exact maximum $V_*$.
The first two signal derivatives converge uniformly as well, using the
integrable first-derivative kernel and $v''=v-u$. Consequently the strict
quadratic gap, negative coefficient slope and density bound persist.
Affine dependence on $\alpha$ gives one smooth profile valid on the full
closed interval $[457/500,1]$. Continuity under amplitude variation gives
a common open interval of obstructed signal values around $V_*$.

The raw-square calculation gives $P>207/1000$ and hence
$K<957151/1000000$. The exact resulting raw floor is below $a_*$ and
the raw signal ceiling exceeds $V_*$. At any floor at most $a_*$, the
trial is admissible for every universal floor-only capacity bound. Its
open interval of strict obstruction prevents a scalar reaction
comparison from crossing $V_*$. Scalar density feedback therefore keeps
the floor at most $a_*$. Monotonicity of the terminal upper-density
comparison puts the entire dual support inside every generated rectangle.
Only support containment is needed; the dual's auxiliary density ceiling
need not itself be a comparison output.

The nonpositive hinge kernels exclude a positive joint margin.
Coefficient descent preserves positivity and the modified signal
derivative inequality; normalization by the new positive mass is valid.
The accepted regularization theorem extends the positive-margin
obstruction to the completed BV class.

For weak global $C^1$ entropies, complementarity and the finite zero set
of the density kernel force zero curvature across the support span.
Continuity of $h'$ excludes atoms at the remaining kernel zeros.
The two stated density tests then require simultaneously
$G(99/100)/c\ge-1/128$ and $G(99/100)/c\le-1/96$, excluding $c>0$.

The large-growth statement also follows directly: with
$\lambda\ge3000000$, $v''(0)=V_*-u(0)$ and the strict capacity gap imply
$v_t(0)>V_*-1>0$. This is a statement about the static admissible-state
comparison mechanism.

## Endpoint distinction

The archived dual uses

$$
M=\frac{111480679277381}{18490000000000}
=T+10^{-8},\qquad
T=\frac{1-\alpha_0a_*}{1-\alpha_0}
=\frac{111480679092481}{18490000000000}.
$$

Its left endpoint is exactly characteristic. On this archived rectangle,
the right-end quadratic
$h=(s-T)_+^2/[2(M-T)]$, $G=c=0$, has normalized mass one and attains zero
margin. On the tighter rectangle $[a_*,T]\times[a_*,V_*]$, the same dual
support remains valid, but complementarity and the $r=a_*$ differential
inequality force every regular weak witness to vanish everywhere.
Thus the tighter rectangle has regular supremum zero without regular
attainment. A unit left-endpoint curvature atom attains zero in the
completed BV class. The mechanism and closure theorems require the
positive-margin and positive-potential exclusions established above.

The [verification package](../../verification/continuum-20261016/static-ceiling-0914/README.md)
contains the data and exact receipts. Its
[review manifest](../../verification/continuum-20261016/static-ceiling-0914/independent-review.json)
binds both theory notes, all replay sources and receipts, and this review.
