# Zero optimum and global contact closure on the shifted rectangle

The normalized logistic Keller–Segel system on the line is

\[
u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),
\qquad v=(I-\partial_x^2)^{-1}u.
\]

The PDE setting is every \(\lambda>0\), bounded global classical solutions,
and initial density in \(BUC(\mathbb R)\) with positive infimum. This note
determines the complete convex-entropy optimum on the rectangle supplied by
the [shifted-floor calibration](shifted-floor-calibration.md), and classifies
the globally feasible weak entropies. The
[continuous optimization formulation](continuum-entropy-optimization.md)
defines the regular, absolutely continuous and completed BV classes.

Let \(h\in C^1([a,M])\) be convex, with \(h(1)=h'(1)=0\), and let
\(G\in W^{1,\infty}([a,V])\) satisfy \(G(1)=0\) and
\(m=G'-c\alpha r\ge0\) almost everywhere, where \(c\ge0\). Define

\[
J(s,r)=s(s-1)h'(s)-[\alpha(sh'(s)-h(s))+G(r)](s-r)
       +c s(s-1)(r-1).
\tag{1}
\]

A weak global entropy satisfies \(J\ge0\) on the entire rectangle.
A strict entropy satisfies \(J\ge\delta[(s-1)^2+(r-1)^2]\) with
\(\delta>0\). The fixed parameters are

\[
\alpha=\frac{183}{200},\qquad
 a=\frac{207603377}{400000000},\quad
 V=\frac{10446822749}{10000000000},\quad
 M=\frac{30888663247}{5000000000}.
\tag{2}
\]

**Theorem.** On (2), every weak global entropy in the stated class has
\(c=0\). Put

\[
t=\frac{88231436933}{170000000000},\qquad
T=\frac{17853647041261}{2890000000000}.
\tag{3}
\]

Then \(h=h'=0\) on \([t,T]\) and \(G=0\) on \([t,V]\).
The density curvature is supported in the two boundary intervals
\([a,t]\) and \([T,M]\), whose widths are respectively
\(427/42500000000\) and \(63101/578000000000\).

Consequently the local contact branches and weak strip constructions with
\(c>0\) admit no global extension on this rectangle. Under the curvature
mass normalization

\[
h'(M)-h'(a)+\int_a^V m(r)\,dr+c=1,
\tag{4}
\]

all three optimal values agree:

\[
P_{\rm reg}=P_{\rm ac}=P_{\rm BV}=0.
\]

This value is attained by an explicit piecewise quadratic
\(W^{2,\infty}\) entropy concentrated in a
density boundary layer of width \(173/170000000000\).

## 1. The exact dual and its strict density-kernel intervals

For \(q=s-1\), \(z=r-1\), and \(d=s-r\), a positive weighted sum of
(1) has the representation

\[
\sum_j y_jJ(s_j,r_j)
 =\int_a^M A(t)\,d h'(t)
  +\int_a^V B(t)m(t)\,dt+cC,
\tag{5}
\]

where the nonnegative curvature measure \(d h'\) has no atoms because
\(h'\) is continuous. Away from the finitely many state endpoints,

\[
\begin{aligned}
A(t)&=\sum_j y_j\operatorname{sgn}(q_j)
       [s_jq_j-\alpha t d_j]
       \mathbf1_{\{t\text{ between }1,s_j\}},\\
B(t)&=-\sum_j y_jd_j\operatorname{sgn}(z_j)
       \mathbf1_{\{t\text{ between }1,r_j\}},\\
C&=\sum_j y_j\left[s_jq_jz_j
         -\frac\alpha2(r_j^2-1)d_j\right].
\end{aligned}
\tag{6}
\]

The [companion zero-dual certificate](../verification/continuum-20261016/shifted-contact/dual.json) has 197 strictly positive rational
weights, with

\[
\sum_jy_j(q_j^2+z_j^2)=1,\qquad A\le0,\quad B\le0,\quad C=0.
\tag{7}
\]

The density kernel is affine on each interval between consecutive density
states. Put

\[
I_0=\left[\frac{88322936933}{170000000000},
          \frac{185903287963}{160000000000}\right].
\tag{7a}
\]

On all 182 such intervals inside \(I_0\), its midpoint is strictly
negative and both one-sided endpoint values are nonpositive. Thus
\(A(t)<0\) on the interior of every one of these intervals. Its zero set
inside \(I_0\) is contained in the finite set of density nodes.

All state inclusions, weight signs, kernel bounds, and strict midpoint signs
are checked using exact rational arithmetic by the
[closure replay](../verification/continuum-20261016/shifted-contact/replay_contact_closure.py).
A [separate hinge implementation](../verification/continuum-20261016/shifted-contact/verify_dual_by_hinges.py)
substitutes anchored hinges and signal steps directly into (1), including
both one-sided traces at every knot. It accepts 368 density traces and
50 signal traces. This supplies the same upper bound for the nonnegative
curvature measures in the completed BV class. In particular, a positive
margin would make the left side of (5) at least that margin and the right
side nonpositive. Section 5 supplies a regular function attaining zero,
so all three displayed optimal values follow.
The input certificate SHA256 is
`3365289f79bb13b578e28967f097698509f2b0484b420dd3caf1573462836a0a`.
The strict signs describe the kernel of the fixed certificate and contain
no interpolation assumption about the unknown entropy.

## 2. Complementarity forces a flat density interval

For a weak global entropy, every term on the left side of (5) is
nonnegative. Every term on the right side is nonpositive. Therefore both
sides vanish, and in particular

\[
\int_a^M A(t)\,d h'(t)=0.
\tag{8}
\]

A nonnegative measure integrating a nonpositive function to zero is
supported on the zero set of that function. Section 1 therefore puts the
curvature measure inside \(I_0\) on finitely many nodes. Since \(h'\) is
continuous, this measure has no atoms, so \(d h'(I_0)=0\). The entropy is
affine on \(I_0\). Because \(1\) lies in its interior, the anchors give

\[
h(s)=h'(s)=0\qquad(s\in I_0).
\tag{9}
\]

This reasoning covers piecewise smooth convex entropies with continuous
first derivative and arbitrarily many curvature switches. In a relaxation
that allows jumps of \(h'\), curvature atoms at the finitely many zero nodes
require a separate analysis.

## 3. Two global states force the potential coefficient to vanish

Both \(s_-=3/4\) and \(s_+=9/8\) lie in the flat interval \(I_0\), and
\(r_0=99/100\) lies in the signal range. At these states, (9) reduces
(1) to two elementary inequalities:

\[
\begin{aligned}
J(3/4,99/100)&=\frac3{1600}c+\frac6{25}G(99/100)\ge0,\\
J(9/8,99/100)&=-\frac9{6400}c-\frac{27}{200}G(99/100)\ge0.
\end{aligned}
\tag{10}
\]

Consequently

\[
-\frac{c}{128}\le G(99/100)\le-\frac{c}{96}.
\tag{11}
\]

For \(c\ge0\), (11) holds only when \(c=0\). This argument uses values
of \(G\) at one interior signal state, so no one-sided derivative trace at
equilibrium is needed.

The obstruction explains the failure of global contact gluing. Global
complementarity removes density curvature throughout an interval crossing
equilibrium. The lower-signal fiber then demands incompatible multiplier
values from the two sides of that interval whenever \(c>0\). Adjusting a
local contact switch or adding more smooth pieces preserves this conflict.

## 4. Every weak optimizer is supported near the boundaries

Write \(l=88322936933/170000000000\) and
\(S=185903287963/160000000000\), the endpoints of \(I_0\).
The inequalities \(t<l<1<V<S\) hold exactly. For each \(r\in(l,V]\),
choose one flat density state below \(r\) and another above it. Since
\(c=0\), their joint inequalities are \(-(s-r)G(r)\ge0\); the two
signs force \(G(r)=0\). In particular \(G(V)=0\).

For \(t\le s<1\), convexity and anchoring give \(h'\le0\), \(h\ge0\).
The upper signal fiber therefore satisfies

\[
J(s,V)=s(1-\alpha)(s-t)h'(s)+\alpha(s-V)h(s)\le0.
\]

Feasibility forces equality, and the second coefficient is strictly
negative. Thus \(h=0\) on \([t,1]\). Together with the original flat
interval, this gives \(h=h'=0\) on \([t,S]\). Repeating the two-sided
density test now gives \(G=0\) on \((t,V]\), and continuity gives
\(G(t)=0\) as well.

At the signal state \(r=t\), define
\(T=(1-\alpha t)/(1-\alpha)\), which agrees with (3). On \(S\le s<T\),
the full joint inequality becomes

\[
s(1-\alpha)(s-T)h'(s)+\alpha(s-t)h(s)\ge0,
\]

and hence

\[
h'(s)\le
\frac{\alpha(s-t)}{(1-\alpha)s(T-s)}h(s).
\tag{11a}
\]

The coefficient is bounded on each compact subinterval of \([S,T)\).
Since \(h(S)=0\) and \(h\ge0\), Gronwall's inequality gives \(h=0\)
on every such subinterval. Continuity of \(h,h'\) extends this identity
to \(T\). Thus every weak global entropy has the larger flat interval
\([t,T]\), and its curvature is supported in the two boundary intervals
stated in the theorem. Likewise \(m=G'\) is supported on \([a,t]\).

The exact widths are

\[
t-a=\frac{427}{42500000000}\approx1.005\cdot10^{-8},\qquad
M-T=\frac{63101}{578000000000}\approx1.092\cdot10^{-7}.
\tag{11b}
\]

The normalized zero-margin functions therefore concentrate all curvature
and signal-derivative mass near the comparison boundaries.

## 5. Explicit global weak optimizers

The simplest optimizer uses the lower signal characteristic at the upper
density boundary. Put

\[
b=\frac{1-\alpha a}{1-\alpha}=\frac{42008582009}{6800000000},
\qquad M-b=\frac{173}{170000000000}>0.
\]

Then \(V<b<M\), and

\[
\boxed{\qquad c=G=0,\qquad
h(s)=\frac{(s-b)_+^2}{2(M-b)}.\qquad}
\tag{12a}
\]

This is an anchored convex \(C^1\cap W^{2,\infty}\) function, with
\(h'(a)=0\) and \(h'(M)=1\). For \(s\le b\), the joint expression
vanishes. For \(s>b\), it is

\[
J(s,r)=s[(1-\alpha)s-1+\alpha r]h'(s)+\alpha(s-r)h(s)\ge0.
\tag{12b}
\]

Indeed \((1-\alpha)s-1+\alpha r\ge(1-\alpha)(s-b)\ge0\) and
\(s>b>V\ge r\). Both terms are nonnegative across the full rectangle.
Its curvature mass is one, so (12a) attains the zero optimum in the regular
function class using only two polynomial pieces.

A second optimizer places the curvature near the lower density boundary.

The characteristic density at the upper signal endpoint is

\[
t=\frac{1-\alpha V}{1-\alpha}
  =\frac{88231436933}{170000000000},\qquad
\varepsilon=t-a=\frac{427}{42500000000}>0.
\tag{12}
\]

Set

\[
\boxed{\qquad
c=0,\quad G=0,\quad
h(s)=\frac{(t-s)_+^{11}}{11\varepsilon^{10}}.
\qquad}
\tag{13}
\]

This function is convex and belongs to \(W^{2,\infty}([a,M])\cap C^1\).
It vanishes near one, hence has the required anchors. Also
\(h'(a)=-1\), \(h'(M)=0\), and \(m=0\), so (4) holds.

For \(s\ge t\), the joint expression vanishes. For \(s<t\), write
\(H=sh'-h<0\). Since \(\partial_rJ=\alpha H<0\), the minimum over
\(a\le r\le V\) is at \(r=V\). Using
\((1-\alpha)(s-1)+\alpha(V-1)=(1-\alpha)(s-t)\) gives

\[
J(s,V)=\frac{(t-s)^{11}}{11\varepsilon^{10}}
       \left[(11(1-\alpha)+\alpha)s-\alpha V\right].
\tag{14}
\]

The bracket is increasing in \(s\), and its value at \(a\) is exactly

\[
(11(1-\alpha)+\alpha)a-\alpha V
 =\frac{8562674183}{2000000000000}>0.
\tag{15}
\]

Thus (13) is feasible on the entire comparison rectangle, with normalized
margin zero. The zero dual supplies the matching upper bound. In
particular the zero optimum is attained within the regular function class.

The construction has a general form. Whenever \(a<t<1\), an integer
\(p\ge2\) satisfying

\[
[(1-\alpha)p+\alpha]a\ge\alpha V
\tag{16}
\]

gives the normalized weak entropy
\(h(s)=(t-s)_+^p/[p(t-a)^{p-1}]\), \(G=c=0\). Its curvature measure
has total mass one on \([a,t]\). As the width \(t-a\) tends to zero,
that mass concentrates at the density boundary while the entropy converges
uniformly to zero. This is a concrete degenerate limit of the normalized
optimization problem.

## 6. Support containment and coefficient monotonicity

The certificate is supported entirely in

\[
s\in\left[\frac{88322936933}{170000000000},
           \frac{185903287963}{160000000000}\right],\qquad
r\in\left[\frac{38395789091}{40000000000},
           \frac{10446322749}{10000000000}\right].
\tag{17}
\]

Its largest signal coordinate is \(V-1/20000\). The smallest density
coordinate exceeds the density floor by
\(22875427/42500000000\), approximately \(0.000538245341\).
The same positive-margin obstruction holds on every comparison rectangle
containing (17) and the equilibrium. Outside the coordinate ranges, the
corresponding kernels vanish.

It extends to every \(\alpha_1\in[183/200,1)\) on a containing rectangle.
Indeed, from a hypothetical positive-margin witness at \(\alpha_1\), put
\(\theta=(183/200)/\alpha_1\), retain \(h\), and set
\(G_0=\theta G_1\), \(c_0=\theta c_1\). Then

\[
J_{183/200}=\theta J_{\alpha_1}
 +(1-\theta)s(s-1)h'(s),
\tag{18}
\]

\[
G_0'-c_0(183/200)r
=\theta(G_1'-c_1\alpha_1r)
 +\theta c_1(\alpha_1-183/200)r\ge0.
\tag{19}
\]

Anchored convexity makes the last term in (18) nonnegative. This would
produce a positive margin at \(183/200\); rescaling by the new positive
curvature mass restores (4), contradicting the fixed dual.
The complete weak-solution classification in Sections 2–4 uses the fixed
parameters and endpoints (2).

## 7. Scope, independent review and replay

The zero upper bound applies to the regular, absolutely continuous and
completed BV classes on (2). The flat-region classification applies to
anchored convex \(C^1\) density entropies and Lipschitz signal multipliers.
The explicit optimizers and the obstruction are global algebraic statements
for this criterion. The PDE comparison estimates leading to the rectangle
retain their separate analytic review status.

The [verification package](../verification/continuum-20261016/shifted-contact/README.md)
contains the byte-preserved certificate, four exact replay receipts, the
closure checker, and two independently derived direct-hinge checkers.
From the repository root:

```sh
python3 -S verification/continuum-20261016/shifted-contact/replay_contact_closure.py verification/continuum-20261016/shifted-contact/dual.json
python3 -S verification/continuum-20261016/shifted-contact/verify_dual_by_hinges.py verification/continuum-20261016/shifted-contact/dual.json --descriptor verification/continuum-20261016/shifted-floor/shifted-0915-descriptor.json --output /tmp/shifted-contact-hinge.json
python3 -S verification/continuum-20261016/shifted-contact/verify_contact_independent.py verification/continuum-20261016/shifted-contact/dual.json --output /tmp/shifted-contact-independent.json
```

The closure replay checks the zero dual, all 182 strict internal density
midpoint signs, the two-state incompatibility (11), the interval order in
Section 4, and the exact conditions for both global weak optimizers.
The [AI independent review](../docs/reviews/shifted-contact-20261016.md)
records the arithmetic reconstruction, the complementarity proof, the
global extension argument and their scope. External independent PDE review
remains pending.
