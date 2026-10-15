# Global obstacles for the continuous positive-potential entropy family

This note derives exact necessary conditions for the continuous entropy
family on a fixed comparison rectangle, independently of polynomial degree.
The joint criterion comes from the positive-potential energy for the normalized
logistic parabolic–elliptic Keller–Segel model on \(\mathbb R\), with
\(0<\alpha<1\), every \(\lambda>0\), and global bounded classical
solutions with \(u_0\in BUC(\mathbb R)\) and \(\inf u_0>0\).
The results below concern the algebraic entropy criterion on its stated
rectangle and the normalized strict margin within this family.
The energy and PDE bridge are stated in
[the positive-potential milestone](positive-potential-091.md).

## 1. Family and notation

Let \(0<a<1<V\le M\), \(\beta=1-\alpha\), and suppose

\[
h\in C^1([a,M]),\qquad h(1)=h'(1)=0,\qquad h\text{ convex},
\]

\[
G\in W^{1,\infty}([a,V]),\qquad G(1)=0,\qquad
G'(r)\ge c\alpha r\quad\text{a.e.},\qquad c\ge0.
\]

Put

\[
q=s-1,\quad z=r-1,\quad d=s-r,\quad
D=\beta q+\alpha z=\beta s+\alpha r-1.
\]

The joint inequality is

\[
\begin{aligned}
J(s,r)
&=s(s-1)h'(s)
 -[\alpha(sh'(s)-h(s))+G(r)](s-r)
 +c\,s(s-1)(r-1)\\
&=sD h'(s)+\alpha(s-r)h(s)-(s-r)G(r)
  +c\,s(s-1)(r-1)\\
&\ge\delta\bigl((s-1)^2+(r-1)^2\bigr)
\qquad (s,r)\in[a,M]\times[a,V],
\end{aligned}
\tag{1}
\]

where \(\delta>0\). Write

\[
m(r)=G'(r)-c\alpha r\ge0.
\tag{2}
\]

## 2. Entropy-free constraint on every lower signal fiber

**Proposition.** Fix \(r\in[a,1)\), and assume

\[
t=\frac{1-\alpha r}{\beta}\le M.
\tag{3}
\]

Then every solution of (1) satisfies

\[
\boxed{\quad
G(r)\le c\alpha(r-1)-\delta N_\alpha(r),
\quad}
\tag{4}
\]

where the explicit positive coefficient is

\[
\begin{gathered}
A=\frac{\alpha r}{\beta t},\qquad
\eta=\frac{\alpha(t-r)}{\beta t}
     =\frac{\alpha(1-r)}{\beta^2t}>0,\\
\mu(s)=s^A\left(\frac{t-s}{t-1}\right)^\eta,
\qquad
w(s)=\frac{\mu(s)}{\beta s(t-s)},\\
N_\alpha(r)=\alpha\int_1^t
 w(s)\bigl((s-1)^2+(r-1)^2\bigr)\,ds>0.
\end{gathered}
\tag{5}
\]

The proposition uses \(h\in C^1\) and \(h(1)=0\). Convexity and the
normalization \(h'(1)=0\) enter other parts of the entropy criterion.

**Proof.** On \(1<s<t\), define

\[
L_rh=\beta s(s-t)h'(s)+\alpha(s-r)h(s).
\]

Partial fractions give

\[
\frac{\mu'}{\mu}
=\frac A s+\frac\eta{s-t}
=\frac{\alpha(s-r)}{\beta s(s-t)}.
\]

Consequently,

\[
wL_rh=-(\mu h)'.
\tag{6}
\]

The boundary values are \(\mu(1)=1\) and \(\mu(t)=0\). The positive
exponent \(\eta\) ensures integrability at \(t\). Since \(h(1)=0\),
integration of (6) gives

\[
\int_1^t wL_rh\,ds=0.
\tag{7}
\]

Two exact moments fix the remaining coefficients. Applying (6) to the
constant function \(1\) gives

\[
\alpha\int_1^t w(s)(s-r)\,ds=1.
\tag{8}
\]

The identity

\[
L_r(s-1)=s(s-1)-\alpha(s-r)
\]

and its vanishing integrated boundary term give

\[
\int_1^t w(s)s(s-1)\,ds=1.
\tag{9}
\]

Multiply (1) by \(w\) and integrate over \((1,t)\). Equations (7)–(9)
yield

\[
-\frac{G(r)}\alpha+c(r-1)
\ge\delta\int_1^t w(s)
       \bigl((s-1)^2+(r-1)^2\bigr)\,ds.
\]

Multiplication by \(\alpha\) proves (4). \(\square\)

### Cumulative slope requirement

Using (2) and \(G(1)=0\), equation (4) is exactly

\[
\boxed{\quad
\int_r^1m(x)\,dx
\ge \frac{c\alpha}{2}(1-r)^2+\delta N_\alpha(r).
\quad}
\tag{10}
\]

Thus every lower signal interval ending at \(1\) carries positive
cumulative \(m\)-mass when \(\delta>0\). For \(c>0\), the same statement
holds at \(\delta=0\). In particular, an interval on which \(m=0\) cannot
extend from a lower signal value to the equilibrium value \(1\).
Equation (10) controls cumulative mass; it permits \(m\) to vanish at
individual points and on subintervals away from \(1\).

If

\[
M\ge\frac{1-\alpha a}{1-\alpha},
\tag{11}
\]

the proposition covers the entire lower signal range \([a,1)\).
The fixed comparison rectangles in the verification data satisfy (11).

### Positive integral and an elementary bound

With \(e=1-r\), \(T=t-1=\alpha e/\beta\), and \(x=(s-1)/T\),
the coefficient in (5) has the positive representation

\[
N_\alpha(r)=\frac\alpha\beta\int_0^1
 (1+Tx)^{A-1}(1-x)^{\eta-1}
 (T^2x^2+e^2)\,dx.
\tag{12}
\]

Equation (8) also expresses it as the average of

\[
f(s)=\frac{(s-1)^2+e^2}{s-r}
\]

against the probability density \(\alpha w(s)(s-r)\). Therefore

\[
N_\alpha(r)\ge 2(\sqrt2-1)(1-r).
\tag{13}
\]

Indeed, writing \(x=s-1\ge0\), the minimum of
\((x^2+e^2)/(x+e)\) on \([0,\infty)\) is
\(2(\sqrt2-1)e\), attained at \(x=(\sqrt2-1)e\).

As \(r\uparrow1\), the probability measure in (8) concentrates at the
characteristic endpoint \(t\). Thus

\[
\lim_{r\uparrow1}\frac{N_\alpha(r)}{1-r}
=\frac{\alpha^2+\beta^2}{\beta}.
\tag{14}
\]

For completeness, the concentration follows directly from
\(\alpha w(s)(s-r)\,ds=-d\mu(s)\): in the variable
\(x=(s-1)/(t-1)\), its distribution function is
\(1-(1+Tx)^A(1-x)^\eta\). As \(e\downarrow0\), this tends to zero
for every fixed \(x<1\), since \(T,\eta\to0\) and \(A\to\alpha/\beta\).
The rescaled integrand \(f(s)/e\) is continuous and bounded on
\(0\le x\le1\), and its value at \(x=1\) is the right side of (14).

When \(m\) has a left limit at \(1\), (10) implies

\[
m(1-)\ge\delta\frac{\alpha^2+\beta^2}{\beta}.
\tag{15}
\]

The upper signal range has a different endpoint geometry. For \(r>1\),
the corresponding characteristic point satisfies \(t<1\), and the
adjoint exponent at \(t\) is negative. The boundary cancellation in
(7) applies to the lower signal fibers established above.
The first endpoint resonance \(\eta=-1\) occurs exactly at

\[
r_*=\frac1{\alpha(2-\alpha)},\qquad
t_*=\frac1{2-\alpha}.
\tag{15a}
\]

These are the exceptional \(D=T=0\) contact coordinates in the
parallel [contact analysis](continuum-contact-equations.md), where
\(T=(2s-1)r-s^2\). This identifies the shared algebraic geometry of
the contact equations and the adjoint endpoint.

## 3. Global elimination of the signal multiplier

For \(s\ne r\), define

\[
F(s,r)=\alpha h(s)+\frac{sD}{s-r}h'(s)
 +c\frac{s(s-1)(r-1)}{s-r}
 -\delta\frac{(s-1)^2+(r-1)^2}{s-r}.
\tag{16}
\]

The joint criterion gives

\[
s<r:\quad G(r)\ge F(s,r),\qquad
s>r:\quad G(r)\le F(s,r).
\tag{17}
\]

Let \(P(r)=c\alpha(r^2-1)/2\). The gradient condition says that
\(G-P\) is nondecreasing. Hence, for every
\(s_-<r\le t<s_+\) in the rectangle,

\[
\boxed{\quad
F(s_-,r)-P(r)\le F(s_+,t)-P(t).
\quad}
\tag{18}
\]

Anchoring at \(1\) adds

\[
F(s,r)\le P(r)\quad(s<r\le1),\qquad
F(s,t)\ge P(t)\quad(1\le t<s).
\tag{19}
\]

These inequalities eliminate \(G\) globally and retain the coupling
between distinct signal values. They provide necessary conditions for
continuous and piecewise convex entropy representations alike.

## 4. The characteristic line and the equilibrium signal fiber

At \(r=1\), (1) becomes

\[
(s-1)\,[\beta s h'(s)+\alpha h(s)]\ge\delta(s-1)^2.
\tag{20}
\]

For \(a\le s<1\), integration of this first-order inequality yields

\[
h(s)\ge\frac{\delta}{\beta s^{\alpha/\beta}}
\int_s^1x^{\alpha/\beta-1}(1-x)\,dx.
\tag{21}
\]

This is an exact global lower bound on the left entropy amplitude.
The integral has the elementary closed form

\[
h(s)\ge\delta h_0(s),\qquad
h_0(s)=s-1+\frac\beta\alpha(s^{-\alpha/\beta}-1).
\tag{21a}
\]

Indeed,
\(h_0'(s)=1-s^{-1/\beta}\),
\(h_0''(s)=\beta^{-1}s^{-1/\beta-1}>0\), and
\(\beta s h_0'(s)+\alpha h_0(s)=s-1\).
Integrating (20) from \(1\) to \(s>1\) gives the same lower obstacle
on the upper density range, so (21a) holds for every \(s\in[a,M]\).
The limit \(\alpha\downarrow0\) is
\(h_0(s)\to s-1-\log s\). Thus the exact axis obstacle belongs to the
classical negative-power and logarithmic entropy family; its role here
is a necessary lower obstacle for the continuous optimization problem.
Reusing (20) at any \(s<1\), together with (21a), yields

\[
-h'(s)\ge\delta\bigl(s^{-1/\beta}-1\bigr).
\tag{21b}
\]

On the characteristic line
\(r=1-\beta(s-1)/\alpha\), the derivative term in (1) vanishes:

\[
J=(s-1)h(s)-\frac{s-1}{\alpha}G(r)
   -\frac{c\beta}{\alpha}s(s-1)^2.
\tag{22}
\]

For \(s<1\), this gives

\[
G(r)\ge\alpha h(s)+c\beta s(1-s)
 +\alpha\delta\left(1+\frac{\beta^2}{\alpha^2}\right)(1-s).
\tag{23}
\]

For \(s>1\), it gives

\[
G(r)\le\alpha h(s)-c\beta s(s-1)
 -\alpha\delta\left(1+\frac{\beta^2}{\alpha^2}\right)(s-1).
\tag{24}
\]

Equations (18), (21), and (23)–(24) isolate global amplitude and
envelope compatibility. Their use in an upper-bound proof requires a
compatible elimination of \(h\) and \(c\).

## 5. Quadratic compatibility near equilibrium

For \(h''(1)=k>0\) and \(m(1)=m_1\), the quadratic part of (1) is

\[
J_2=\beta kq^2+(\alpha k+\beta c-m_1)qz
 +(c\alpha+m_1)z^2.
\tag{25}
\]

Choosing \(m_1=\alpha k+\beta c\) makes the mixed coefficient zero
and gives

\[
J_2=\beta kq^2+(\alpha k+c)z^2.
\tag{26}
\]

This is strictly positive for every \(0<\alpha<1\). A degree-independent
ceiling below \(1\) therefore requires global information such as
(10), (18), and (21)–(24). At \(\alpha=1\), equation (20) gives
\((s-1)h(s)\le0\) for \(s<1\), which excludes a positive strict
margin on any rectangle with \(a<1\).

## 6. A scalar upper bound on the normalized strict margin

The primal search uses the homogeneous normalization

\[
\mathcal M=h'(M)-h'(a)+\int_a^V m(r)\,dr+c=1.
\tag{27}
\]

This is the sum of the density curvature mass, the signal remainder mass,
and the positive potential coefficient. Let condition (11) hold. The
left endpoint derivative satisfies (21b). At the right endpoint,
convexity gives \(h(M)\le(M-1)h'(M)\), so (20) implies

\[
h'(M)\ge\delta\frac{M-1}{M-\alpha}.
\tag{28}
\]

Combining (10), (21b), and (28) proves

\[
\boxed{\quad
1\ge\delta\left[
a^{-1/\beta}-1+\frac{M-1}{M-\alpha}+N_\alpha(a)
\right]
+c\left[1+\frac\alpha2(1-a)^2\right].
\quad}
\tag{29}
\]

In particular,

\[
\boxed{\quad
\delta\le
\left[a^{-1/(1-\alpha)}-1
 +\frac{M-1}{M-\alpha}+N_\alpha(a)\right]^{-1}.
\quad}
\tag{30}
\]

This scalar upper bound holds for every normalized continuous convex
entropy in the family. At fixed \(0<a<1\), the admissible normalized
margin decays at least as fast as \(a^{1/(1-\alpha)}\) when
\(\alpha\uparrow1\). Equation (29) also bounds the admissible size of
\(c\) at a proposed positive margin.

For a version using only rational operations, set
\(n=\lfloor1/\beta\rfloor\) and use
\(a^{-1/\beta}\ge a^{-n}\) together with
\(N_\alpha(a)\ge\tfrac45(1-a)\), which follows from (13).
Every coefficient in this weakened form of (29) is rational whenever
the box and \(\alpha\) are rational.

For a sharper rational evaluation at a rational exponent
\(1/\beta=p/q\), a rational lower enclosure \(L\) for
\(a^{-p/q}\) is accepted by the integer-power comparison
\(a^pL^q<1\). The accompanying replay isolates this power and retains
\(N_\alpha(a)\ge\tfrac45(1-a)\). It gives the following upper
bounds on the normalized margin for the fixed comparison boxes in the verification data.
The displayed decimals round each exact rational upper bound upward.

| \(\alpha\) | Certified upper bound for \(\delta\) |
|---|---:|
| \(73/80\) | \(0.000833948793\) |
| \(913/1000\) | \(0.000739053291\) |
| \(1827/2000\) | \(0.000653251460\) |
| \(457/500\) | \(0.000575706093\) |
| \(183/200\) | \(0.000442959787\) |

These are upper bounds for \(\delta\) under (27); each positive value
leaves the corresponding \(\alpha\) feasibility question open.

## 7. Exact replay and diagnostics

The analytic proof uses first-order integrating factors, positive integration,
convexity, and anchored boundary values. The verification package is
[`verification/continuum-20261015/analytic/`](../verification/continuum-20261015/analytic/).
Its standard-library replay verifies polynomial identities by exact
`Fraction` coefficient comparison, isolates the negative powers by exact
integer-power inequalities, and accepts the rational margin bounds.

From the repository root, run:

```sh
python3 verification/continuum-20261015/analytic/verify_global_obstacles.py --exact-only
```

The optional positive-moment diagnostic uses SciPy quadrature:

```sh
python3 verification/continuum-20261015/analytic/verify_global_obstacles.py --diagnostics
```

The exact receipt records the arithmetic acceptance. The diagnostic receipt
records numerical moments and quadrature error estimates. The hash manifest
binds the proof, script, comparison inputs, and both receipts to the independent
review. The replay is portable and uses paths relative to its own file.

The established results are the entropy-free cumulative condition (10), the
global necessary reductions (18)–(24), and the normalized scalar margin bound
(29)–(30). The strict parameter ceiling for the continuous entropy family
requires an exact global obstruction in addition to these necessary bounds.
