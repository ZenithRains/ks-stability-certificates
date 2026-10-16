# Parameter stability and the endpoint of finite shifted-calibration chains

The positive witness at $\alpha=0.913$ extends to a strictly larger
coefficient. More generally, positive continuous entropy feasibility is
open under simultaneous perturbations of the coefficient and comparison
rectangle. The family obtained from finite strict shifted-calibration
chains, including their proved smaller-coefficient reuse, therefore has
a single open upper endpoint.

All statements concern the normalized continuous entropy problem and
its comparison inputs. The mathematical definitions are those of
[continuous entropy optimization](continuum-entropy-optimization.md) and
[shifted-floor calibration](shifted-floor-calibration.md).

## 1. Fixed rectangle: an explicit coefficient perturbation

Fix $0<\alpha_0<1$ and $R=[a,M]\times[a,V]$, where
$0<a<1<V\le M$. Suppose a regular, anchored triple satisfies

$$
k=h''\ge0,\quad m=G_0'-c\alpha_0r\ge0,\quad c\ge0,
\qquad \int_a^M k+\int_a^V m+c=1,
$$

$$
J_{\alpha_0}[h,G_0,c]\ge\delta W,\qquad
W=(s-1)^2+(r-1)^2,\qquad\delta>0.
$$

Let $K=\|k\|_\infty$. For a new coefficient $\alpha\in(0,1)$ set

$$
G_\alpha(r)=G_0(r)+\frac{c(\alpha-\alpha_0)}2(r^2-1).
\tag{1}
$$

This preserves $k,m,c$, every anchor, and the exact normalization.
Writing $H(s)=sh'(s)-h(s)$ gives the exact identity

$$
J_\alpha[h,G_\alpha,c]-J_{\alpha_0}[h,G_0,c]
=-(\alpha-\alpha_0)
\left[H(s)+\frac c2(r^2-1)\right](s-r).
\tag{2}
$$

Since $H(1)=0$ and $H'=sk$,

$$
|H(s)|\le KM|s-1|,\qquad
\left|\frac c2(r^2-1)\right|\le cV|r-1|.
$$

The elementary bound
$(A|q|+B|z|)(|q|+|z|)\le2(A+B)(q^2+z^2)$ therefore proves

$$
J_\alpha[h,G_\alpha,c]
\ge\left[\delta-2(KM+cV)|\alpha-\alpha_0|\right]W.
\tag{3}
$$

For a finite Bernstein witness, the largest curvature control value is
a directly computable valid $K$. Formula (3) uses no spatial sampling.

## 2. Moving rectangle: mass-preserving transport

Let $R'=[a',M']\times[a',V']$ have the same strict endpoint ordering.
Set

$$
\lambda_- =\frac{1-a'}{1-a},\quad
\lambda_+ =\frac{M'-1}{M-1},\qquad
\gamma_- =\frac{1-a'}{1-a},\quad
\gamma_+ =\frac{V'-1}{V-1}.
\tag{4}
$$

For old deviations $q=s_0-1$ and $z=r_0-1$, use the corresponding
left or right factors and write

$$
s=1+\lambda q,\qquad r=1+\gamma z.
$$

Put $T(r_0)=G_0(r_0)-c\alpha_0(r_0^2-1)/2$. Define the new functions by

$$
\widetilde h(s)=\lambda h(s_0),\qquad
\widetilde G(r)=T(r_0)+\frac{c\alpha}2(r^2-1),
\qquad \widetilde c=c.
\tag{5}
$$

Both one-sided definitions meet at the anchored values. Differentiation
on each side gives

$$
\widetilde h'(s)=h'(s_0),\quad
\widetilde k(s)=\frac{k(s_0)}\lambda,\qquad
\widetilde m(r)=\frac{m(r_0)}\gamma.
\tag{6}
$$

Thus $\widetilde h\in C^{1,1}$, $\widetilde G$ is Lipschitz, both shape
densities remain nonnegative, and their respective integrals are
unchanged. The total mass is exactly one. For finite Bernstein pieces whose partitions include the anchor 1,
the new knots are the affine images of the old knots; the density
coefficients are divided by the appropriate factor. Polynomial degree
and the number of pieces are preserved. A piece crossing the anchor can
first be split at 1.

Here is one explicit estimate. Let

$$
D=\|m\|_\infty,\quad R_0=\max(1-a,M-1),\quad L=\frac32,
$$

and assume each of $\lambda_-,\lambda_+,\gamma_-,\gamma_+$ belongs to
$[1/2,3/2]$. Define

$$
\begin{aligned}
C_\lambda&=K\left(2+\frac72LR_0\right)+\frac D2+cL+
\frac94cL^2R_0,\\
C_\gamma&=\frac K2(1+LR_0)+D+3cL(1+LR_0),\\
C_\alpha&=2L\left(1+\frac{LR_0}{2}\right)(K+cL),\\
\eta_h&=\max(|\lambda_--1|,|\lambda_+-1|),\\
\eta_m&=\max(|\gamma_--1|,|\gamma_+-1|),\qquad
\eta=\max(\eta_h,\eta_m).
\end{aligned}
\tag{7}
$$

If

$$
d=\delta-C_\lambda\eta_h-C_\gamma\eta_m
-C_\alpha|\alpha-\alpha_0|>0,
\tag{8}
$$

then the transported, normalized witness obeys

$$
J_\alpha[\widetilde h,\widetilde G,c](s,r)
\ge\frac{d}{(1+\eta)^2}W(s,r)\qquad ((s,r)\in R').
\tag{9}
$$

**Proof of the estimate.** At an old point put $p=h'(s_0)$ and
$U=qp-h(s_0)$. Convexity and bounded curvature give

$$
|p|\le K|q|,\quad 0\le U\le Kq^2/2,\quad |T|\le D|z|.
$$

The transported joint expression is exactly

$$
\begin{aligned}
\mathcal J(\lambda,\gamma,\alpha)
={}&\lambda qp+\lambda^2q^2p\\
&-\left[\alpha p+\alpha\lambda U+T+c\alpha\gamma z
+\frac{c\alpha\gamma^2z^2}{2}\right](\lambda q-\gamma z)\\
&+c\gamma\lambda qz+c\gamma\lambda^2q^2z.
\end{aligned}
\tag{10}
$$

Differentiating this polynomial and using $|q|,|z|\le R_0$,
$|qz|\le(q^2+z^2)/2$, and $0<\alpha<1$ gives

$$
|\partial_\lambda\mathcal J|\le C_\lambda(q^2+z^2),\quad
|\partial_\gamma\mathcal J|\le C_\gamma(q^2+z^2),\quad
|\partial_\alpha\mathcal J|\le C_\alpha(q^2+z^2).
$$

For example, the $\lambda$ derivative has the six terms
$qp+2\lambda q^2p-\alpha U(\lambda q-\gamma z)-Bq
+c\gamma qz+2c\gamma\lambda q^2z$, where $B$ is the bracket in (10).
Their bounds sum to $C_\lambda$. The $\gamma$ derivative is
$-(c\alpha z+c\alpha\gamma z^2)(\lambda q-\gamma z)+Bz
+c\lambda qz+c\lambda^2q^2z$, bounded by $C_\gamma$.
The $\alpha$ derivative is bounded by
$L(1+LR_0/2)(K|q|+cL|z|)(|q|+|z|)$, giving $C_\alpha$.
Integration along the parameter segment from $(1,1,\alpha_0)$ proves
$\mathcal J\ge d(q^2+z^2)$, while
$W(s,r)\le(1+\eta)^2(q^2+z^2)$. This proves (9).

Consequently positive regular feasibility is relatively open in
$(\alpha,a,V,M)$ throughout the admissible parameter domain
$0<\alpha<1$, $0<a<1<V\le M$. The
positive-margin regularization theorem gives the same openness for
positive completed-BV feasibility. The finite-piece density theorem
gives the same statement with a finite-piece witness available.

## 3. The finite-chain feasibility interval

Define $\mathcal A$ as follows. A coefficient $\alpha\in(0,1)$ lies in
$\mathcal A$ if a finite strict shifted-positive-test calibration chain
supplies a comparison rectangle at $\alpha$, and that rectangle has a
positive normalized continuous entropy margin. The comparison input
includes the smaller-coefficient reuse already proved for the calibration:
a chain verified at a reference $\beta\ge\alpha$ can supply its rectangle
at $\alpha$. All raw initialization, signal, signal-derivative, density
feedback and terminal upper-density inequalities are strict. The square
remainders may initially be nonnegative. Requiring $c>0$ gives the same positive-feasibility class. Indeed, add
$\varepsilon>0$ to $c$ and $\varepsilon\alpha(r^2-1)/2$ to $G$. This
leaves $m$ unchanged and changes the joint expression by at most
$\varepsilon(3V+M)W/2$. Dividing by the new mass $1+\varepsilon$
retains a positive margin for sufficiently small $\varepsilon$.

**Downward closure.** A verified comparison chain at a higher endpoint
keeps its rectangle at every smaller coefficient by the calibration's
compatibility and interpolation argument. For entropy, if
$0<\alpha<\beta$, put $\theta=\alpha/\beta$ and

$$
h_\alpha=h_\beta,\quad G_\alpha=\theta G_\beta,
\quad c_\alpha=\theta c_\beta.
$$

Then

$$
J_\alpha=\theta J_\beta+(1-\theta)s(s-1)h_\beta'
\ge\theta J_\beta,
$$

$$
m_\alpha=\theta m_\beta+
\theta c_\beta(\beta-\alpha)r\ge0.
\tag{11}
$$

The positive, finite new mass can be divided out. Hence
$\beta\in\mathcal A$ implies $(0,\beta]\subset\mathcal A$.
This uses compatibility interpolation of the calibrated bound; it does
not require direct substitution of a smaller coefficient into the
original square parameters.

**Openness to larger coefficients.** If a reference chain is already
verified at $\beta>\alpha$, it remains available in a neighborhood to
the right of $\alpha$. If its reference endpoint is $\alpha$, first
make its square remainders strictly positive. With $P$ fixed, replace
$S$ by $S-\varepsilon$. This changes the remainders by

$$
c_1\longmapsto c_1+(2S+1)\varepsilon-\varepsilon^2,
\qquad c_0\longmapsto c_0+P\varepsilon.
\tag{12}
$$

For a sufficiently small positive perturbation, both become positive
and all the other finitely many strict inequalities remain strict.
The distinct positive roots, the adjoint coefficient and its positive
squared norm depend continuously on these parameters. The compatibility
inequality is also strict after this perturbation: its exact slack is
at least $c_0N>0$. Conservative rational interval bounds can preserve
these strict inequalities.

The same rectangle and finitely many comparison parameters are therefore
valid for all sufficiently close larger coefficients. Formula (3)
preserves a positive entropy margin there. Thus every
$\alpha\in\mathcal A$ has an interval $(\alpha,\alpha+\varepsilon)$
contained in $\mathcal A$.

The established positive witness makes $\mathcal A$ nonempty. The
static-comparison obstruction at $0.915$ bounds this subclass above.
It follows that for a single number $\alpha_*\le0.915$,

$$
\boxed{\mathcal A=(0,\alpha_*).}
\tag{13}
$$

The class here consists of finite strict shifted-calibration chains.
An arbitrary capacity oracle or an infinite limiting comparison scheme
requires its own continuity and strictness analysis before applying the
openness conclusion.

## 4. What a boundary entropy can establish

Suppose $\alpha_*<1$ is the endpoint in (13), and a finite strict chain
at $\alpha_*$ still supplies a nondegenerate rectangle $R_*$. Then

$$
P_{\rm reg}(\alpha_*,R_*)
=P_{\rm ac}(\alpha_*,R_*)
=P_{\rm BV}(\alpha_*,R_*)=0.
\tag{14}
$$

Indeed a positive value gives a regular positive witness by the
no-gap theorem, and (3) together with the strict comparison chain would
extend feasibility beyond $\alpha_*$. The previously proved
nonnegativity of the continuum optimum supplies the reverse inequality.
The completed-BV attainment theorem then supplies a zero-margin BV
optimizer on this fixed rectangle. Regular attainment needs its own
argument.

The same reasoning applies to a specified continuous family of
rectangles when the comparison input remains strict at its endpoint.
The conclusion is zero **joint margin**. A zero potential coefficient
requires the additional dual-complementarity argument used at $0.915$.
If no strict comparison chain remains at the endpoint, failure of the
comparison chain and loss of entropy positivity are separate possibilities.

## 5. Exact continuation of the existing witness

For the frozen $0.913$ witness and its unchanged PR50 rectangle, take

$$
\alpha_1=\frac{91300000001}{100000000000}
=0.91300000001,\qquad
\alpha_1-\alpha_0=10^{-11}.
$$

Use (1), leaving all density and modified-signal curvature coefficients
and $c$ unchanged. The Bernstein upper bound is

$$
K=\frac{2619569785618348750000000}{62500000000000857102573}.
$$

Exact rational evaluation of (3) gives a retained margin strictly larger
than

$$
\delta_1=\frac1{1250000}=8\cdot10^{-7}.
$$

The comparison descriptor is changed only in its coefficient. All seven
stages pass with the same rectangle, test shape and square parameters.
The upper-density condition allows precisely the positive increment
bound

$$
\alpha-\alpha_0<
\frac{(1-\alpha_0)
\left[M-(1-\alpha_0a)/(1-\alpha_0)\right]}{M-a},
$$

which exceeds $10^{-11}$. The exact rational audit verifies every
scalar margin using the already certified adjoint intervals. A fresh
run of the unchanged interval replay also passes its seven stages and
ten rejection controls. Hence this example combines the entropy
continuation with a verified comparison input at the new coefficient.

In particular

$$
\alpha_*>0.91300000001>0.913.
\tag{15}
$$

This small explicit increment illustrates openness; the search for a
substantial numerical improvement uses newly optimized comparison and
entropy data. The [verification package](../verification/continuum-20261016/parameter-openness/README.md)
reproduces the exact bound, fixed witness and comparison descriptor. Its
[audit](../verification/continuum-20261016/parameter-openness/audit_witness_extension.py)
and [receipt](../verification/continuum-20261016/parameter-openness/strict-extension-audit.json)
bind the source hashes. The [independent review](../docs/reviews/positive-margin-parameter-openness-20261016.md)
checks the transport constants, the interval argument and the continuation example.
