# Contact detachment and a weak central-strip construction

The normalized logistic Keller–Segel model on the line is

\[
u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),
\qquad v=(I-\partial_x^2)^{-1}u.
\]

The general-data setting is every lambda>0, 0<alpha<1, bounded global
classical solutions, and initial density in BUC(R) with positive infimum.
The [continuous contact equations](continuum-contact-equations.md) describe
the joint entropy criterion behind this model. This note proves an explicit
weak, zero-margin block on the central density strip [b,1] x [a,V], together
with a necessary cut for a different contact junction.

Write beta=1-alpha, q=s-1, z=r-1, d=s-r, and

\[
J=s(s-1)h'(s)-[\alpha(sh'(s)-h(s))+G(r)](s-r)
+c s(s-1)(r-1).
\]

The statements set delta=0 and c>0. Curvature k=h'' and the modified signal
derivative m=G'-c alpha r are nonnegative. A full comparison-rectangle
construction requires extensions below b and above one, and a strict
positive-margin construction requires an additional argument.

## 1. A necessary cut for an m=0 to k=0 contact junction

For a nonhorizontal zero-curvature density branch, the exact contact
relations give

\[
r=\frac{s^2}{2s-1},\qquad
\frac{G'}c=\frac{[P+(s-1)](2s-1)^2}{s(s-1)},
\qquad P=h'/c\text{ constant}.
\]

If m=0 at the junction, then

\[
P=(s-1)\left[\frac{\alpha s^3}{(2s-1)^3}-1\right].
\]

Differentiate G' along the k=0 branch while keeping P constant. At this
junction the derivative of m is exactly

\[
\boxed{\quad
\frac1c\frac{dm}{dr}
=\frac{(2s-1)^4-\alpha s^2(2s^2-4s+3)}
{2s^2(s-1)^2}.\quad}
\]

For 1/2<s<1, the contact map has dr/ds<0. Hence a k=0 continuation toward
lower density and higher signal, starting from m=0, requires

\[
\alpha\le A_{\rm crit}(s)
:=\frac{(2s-1)^4}{s^2(2s^2-4s+3)}.
\]

The density-square factor at the junction only requires
alpha<=A_square=(2s-1)^2/s^2. The new cut is strictly stronger because

\[
A_{\rm square}-A_{\rm crit}
=\frac{2(1-s)(s+1)(2s-1)^2}
{s^2(2s^2-4s+3)}>0.
\]

This is a necessary junction condition. It does not assert that a junction
satisfying the cut extends to a feasible whole-box function.

## 2. The flat-density upper-signal envelope

Suppose h=0 on a density interval inside (0,1). Normalize g=G/c. For r>1,

\[
J/c=g(r)(r-s)-s(1-s)(r-1).
\]

The lower multiplier envelope obtained by allowing all 0<s<1 is explicit:

\[
\sigma(r)=r-\sqrt{r(r-1)}\in(1/2,1),
\]

\[
\boxed{\quad g_{\rm env}(r)
=(r-1)\bigl[2r-1-2\sqrt{r(r-1)}\bigr].\quad}
\]

Indeed s(1-s)/(r-s) has its unique maximum at s=sigma(r). Using
r=sigma^2/(2 sigma-1) gives the stronger exact identity

\[
\boxed{\quad J/c=(r-1)[s-\sigma(r)]^2\quad}
\]

when g=g_env. Thus the expression is nonnegative across every density
interval on which h=0, for the whole upper-signal fiber.

The derivative and modified derivative along this contact branch are

\[
g_{\rm env}'=\frac{(2\sigma-1)^2}{\sigma},\qquad
\frac{m_{\rm env}}c
=\frac{(2\sigma-1)^3-\alpha\sigma^3}
{\sigma(2\sigma-1)}.
\]

Let theta=alpha^(1/3). The modified derivative vanishes exactly at

\[
\sigma_t=\frac1{2-\theta},\qquad
r_t=\frac1{\theta(2-\theta)}.
\]

It is positive for 1<=r<r_t and negative for r>r_t. The factor
(2-1/sigma)^3 is increasing in sigma, while sigma(r) decreases in r,
so the sign change is unique.

## 3. Detaching into a quadratic m=0 interval

Define the upper multiplier by

\[
g_+(r)=
\begin{cases}
g_{\rm env}(r),&1\le r\le r_t,\\
g_{\rm env}(r_t)+\dfrac\alpha2(r^2-r_t^2),&r\ge r_t.
\end{cases}
\]

The value and derivative match at r_t. Its modified derivative is
nonnegative on the contact part and zero on the quadratic part. After
r_t, g_+'-g_env'=-m_env/c>0, so g_+>=g_env everywhere. Therefore for every
s<=1 and r>=1 for which h(s)=0,

\[
J(s,r)\ge0.
\]

This continuation leaves the contact set at r_t. It consists of a
positive-m/k=0 contact piece followed by a dominating m=0 quadratic piece.

The quadratic piece can also be written

\[
g_+(r)=\frac\alpha2(r^2-1)+C_0,
\qquad
C_0=\frac{(1-\theta)^3(1+\theta)}{2(2-\theta)}>0.
\]

For illustration at alpha=.913, sigma_t is approximately .9709829821,
r_t is approximately 1.0008938617, and C0 approximately .000025526829.
These decimal values illustrate the exact formulas.

## 4. Complete central-strip sufficient construction

**Proposition.** Let 0<a<b<1<V, alpha<b, c>0, and choose
0<=eta<=b-alpha. Set h=0 on [b,1], use g_+ above for r>=1, and define

\[
g_-(r)=(\alpha+\eta)(r-1),\qquad a\le r\le1.
\]

Then G=cg is continuous, anchored by G(1)=0, belongs to W1,infinity,
and has m>=0. Its joint expression is nonnegative on the **entire strip**
[b,1] x [a,V].

**Proof.** The upper-signal part follows from Sections 2–3. For r<1,
write F=alpha+eta so g_-=(r-1)F. Then

\[
J/c=(r-1)\{F(r-s)+s(s-1)\}.
\]

If s>=r, both original terms g_-(r)(r-s) and s(s-1)(r-1) are nonnegative.
The same covers all s in the strip if r<b. If b<=s<r<1, the inequality is

\[
F\le\frac{s(1-s)}{r-s}.
\]

The right side is increasing in s because its derivative is
[(s-r)^2+r(1-r)]/(r-s)^2>0. Its minimum is therefore at s=b. As r grows
from b to one, the constant F is compared with the decreasing
quantity b(1-b)/(r-b). The limiting condition is F=alpha+eta<=b,
which is the assumed condition. At r=1,
J=0 throughout the strip. The signal derivative has traces
G'(1-)/c=alpha+eta<=b and G'(1+)/c=1, giving the required one-sided
contact derivative signs. The upper derivative remains bounded even
though its derivative need not have a finite trace. Thus G is Lipschitz.
This proves the stated strip construction.

The linear lower multiplier has

\[
\frac{m(r)}c=\alpha(1-r)+\eta\ge0,\qquad
g_-(r)\le\alpha(r-1)\quad(r<1).
\]

It therefore satisfies the zero-margin
[lower-signal adjoint necessary bound](continuum-global-obstacles.md#2-entropy-free-constraint-on-every-lower-signal-fiber).
For eta>0 the adjoint inequality is strict. This compatibility is a necessary
input for a full extension; the proposition establishes the stated central
strip.

The condition alpha+eta<=b is also necessary for this particular lower
multiplier and flat strip, by taking s=b and r approaching one from below.
The result supplies an exact block for a larger construction; the low-density
and above-equilibrium density extensions remain to be supplied. Its margin
is zero on r=1, so a positive-margin witness also needs a suitable
regularization or replacement of this central block.

## 5. Negative-power hinges that satisfy the entire r=1 lower-density axis

For A>=0, a<b<=1, and gamma>=alpha/beta, define

\[
h(s)=A\left[(b/s)^\gamma-1+\gamma(s/b-1)\right],\quad s\le b,
\qquad h(s)=0,\quad s\ge b.
\]

The function is C1, anchored where the zero piece reaches one, and convex.
On the lower piece its curvature is

\[
h''=A\gamma(\gamma+1)b^\gamma s^{-\gamma-2}\ge0.
\]

Its exact axis expression is

\[
\beta s h'+\alpha h
=A\left[(\alpha-\beta\gamma)(b/s)^\gamma
+\gamma s/b-\alpha(\gamma+1)\right].
\]

Put t=s/b<=1. This bracket vanishes at t=1 and has positive derivative
because alpha-beta gamma<=0. Consequently it is nonpositive below b, so
J(s,1)=(s-1)[beta s h'+alpha h]>=0 across the complete lower-density axis.
These atoms encode the axis constraint through an explicit formula.

For integer gamma and rational b, the atom and its derivative are rational
functions with explicit positive denominators. In the joint expression the
factor s in front of h' cancels one denominator power: multiplying by
s^gamma clears the denominator. With several atoms, s^gamma_max suffices.
Together with a proposed multiplier G that is piecewise polynomial, a
rational combination of these hinges can be subjected to whole-domain
polynomial Bernstein verification after splitting at the hinges and the
multiplier's polynomial interfaces. The analytic g_env above contains a
square root and requires its own verification argument.

## 6. Reproduction and review

The [symbolic script](../verification/continuum-20261015/contact-detachment/verify_contact_detachment.py)
uses Python's standard library and the additional research dependency
SymPy 1.14.0. From the repository root, run

```sh
python verification/continuum-20261015/contact-detachment/verify_contact_detachment.py
```

An alternative output path preserves the archived receipt:

```sh
python verification/continuum-20261015/contact-detachment/verify_contact_detachment.py --output /tmp/contact-detachment-receipt.json
```

The script finds the repository from its own file path. Its
[deterministic receipt](../verification/continuum-20261015/contact-detachment/contact-detachment-receipt.json)
binds the note and verification source by SHA256 and checks fifteen exact
symbolic identities. The domain and sign arguments are supplied in the
propositions above. The identities are parameterized, so there is no
separate coefficient input.

The [independent review](../verification/continuum-20261015/reviews/contact-detachment-independent-review.json)
binds the final source, note and receipt and records the independent
mathematical checks. The established positive-margin endpoint remains
described by the fixed coefficient certificates; this record supplies weak
strip constructions and necessary junction conditions for further work.
