# Independent AI review of rectangle stability and the parameter interval

This review checks the [transport theorem and interval argument](../../theory/positive-margin-parameter-openness.md) directly. It applies to the one-dimensional continuum joint-entropy problem on a rectangle
$R=[a,M]\times[a,V]$, with $0<a<1<V\le M$ and $0<\alpha<1$. The starting coefficients satisfy $h\in C^{1,1}$, $h(1)=h'(1)=G(1)=0$, $0\le h''\le K$, $0\le m=G'-c\alpha r\le D$, $c\ge0$, normalization $\int h''+\int m+c=1$, and $J\ge\delta W$, where $\delta>0$.

**Result: the transport, the three derivative bounds, and the positive-margin lower bound are correct.** Each stretch belongs separately to $[1/2,3/2]$, as specified in the theorem.

## Transport and exact mass

Write $q=s_{\rm old}-1$, $z=r_{\rm old}-1$. On each side of the anchor, use positive density and signal stretches $\lambda$ and $\gamma$, determined by the corresponding old and new endpoints. Set

$$
s_{\rm new}=1+\lambda q,\qquad r_{\rm new}=1+\gamma z,
$$

$$
h_{\rm new}(1+\lambda q)=\lambda h(1+q),\qquad
p_{\rm new}(1+\lambda q)=p(1+q),
$$

$$
T(r)=G(r)-\frac{c\alpha}{2}(r^2-1),\qquad
T_{\rm new}(1+\gamma z)=T(1+z),\qquad
G_{\rm new}(r)=T_{\rm new}(r)+\frac{c\alpha'}2(r^2-1).
$$

The transported derivative is $h''_{\rm new}=h''/\lambda$ almost everywhere. Its two anchor values for $h'_{\rm new}$ agree and equal zero. Thus $h_{\rm new}$ is globally convex and $C^{1,1}$, including across the anchor; its Lipschitz derivative bound is $K/\min\lambda$. The transported signal excess is $m_{\rm new}=m/\gamma$ almost everywhere and remains nonnegative and bounded. The two anchor values of $T_{\rm new}$ agree, so $G_{\rm new}$ is Lipschitz and anchored.

Change of variables on each side gives

$$
\int_{a'}^{M'}h''_{\rm new}=\int_a^M h'',\qquad
\int_{a'}^{V'}m_{\rm new}=\int_a^V m.
$$

Keeping $c$ fixed therefore preserves normalization exactly. No separate renormalization loss is present.

## Polynomial identity and derivative bounds

Let $U=qp-h$. Convexity and the curvature bound imply

$$
0\le U\le Kq^2/2,\quad |p|\le K|q|,\quad |T|\le D|z|.
$$

Because $V\le M$, both $|q|$ and $|z|$ are bounded by $R_0=\max(1-a,M-1)$. Put $W_0=q^2+z^2$ and

$$
B=\alpha'p+\alpha'\lambda U+T+c\alpha'\gamma z+
\tfrac12c\alpha'\gamma^2z^2.
$$

Direct substitution into the original definition of $J$ gives

$$
J=\lambda qp+\lambda^2q^2p-B(\lambda q-\gamma z)
+c\gamma\lambda qz+c\gamma\lambda^2q^2z.
$$

The three exact derivatives are

$$
\partial_\lambda J=qp+2\lambda q^2p-\alpha'U(\lambda q-\gamma z)
-Bq+c\gamma qz+2c\gamma\lambda q^2z,
$$

$$
\partial_\gamma J=-c\alpha'(z+\gamma z^2)(\lambda q-\gamma z)
+Bz+c\lambda qz+c\lambda^2q^2z,
$$

$$
\partial_{\alpha'}J=-[p+\lambda U+c\gamma z+\tfrac12c\gamma^2z^2]
(\lambda q-\gamma z).
$$

For $1/2\le\lambda,\gamma\le L=3/2$ and $0<\alpha'<1$, the triangle inequality, $|qz|\le W_0/2$, and $|q|,|z|\le R_0$ give the following contributions. All entries multiply $W_0$.

| Derivative | Curvature terms | Signal-excess terms | Potential terms |
| --- | --- | --- | --- |
| $\partial_\lambda J$ | $K(2+7LR_0/2)$ | $D/2$ | $cL+9cL^2R_0/4$ |
| $\partial_\gamma J$ | $K(1+LR_0)/2$ | $D$ | $3cL+3cL^2R_0$ |

For the remaining derivative,

$$
|p+\lambda U+c\gamma z+\tfrac12c\gamma^2z^2|
\le(1+LR_0/2)(K|q|+cL|z|),
$$

$$
|\lambda q-\gamma z|\le L(|q|+|z|),
\qquad (|q|+|z|)^2\le2W_0.
$$

Hence $|\partial_{\alpha'}J|\le2L(1+LR_0/2)(K+cL)W_0$, precisely the proposed bound. The independent standard-library script [independent polynomial verifier](../../verification/continuum-20261016/parameter-openness/verify_stability_bounds_independent.py) expands the original definition and checks all three derivative identities as exact multivariate polynomials over the rationals. The inequalities above are the analytic bound check.

## Margin conversion

Let $\eta_d$ be the maximum of $|\lambda-1|$ over the two density stretches and $\eta_g$ the analogous signal maximum. Integration along the straight parameter path inside the stated stretch and alpha ranges gives

$$
J_{\rm new}\ge
\bigl[\delta-C_\lambda\eta_d-C_\gamma\eta_g-C_\alpha|\alpha'-\alpha|\bigr]W_0.
$$

Since

$$
W_{\rm new}=\lambda^2q^2+\gamma^2z^2
\le(1+\max\{\eta_d,\eta_g\})^2W_0,
$$

the proposed lower bound for the new margin follows whenever its numerator is positive. Positivity of the numerator is necessary when using this particular direction of the denominator estimate. The anchor itself satisfies both sides by equality.

## Strict calibration chains and the alpha interval

The chain class must include the established smaller-alpha compatibility reuse: a shifted calibration constructed at a reference parameter $\beta\ge\alpha$ remains a valid pointwise estimate for $\mathcal Q_\alpha$ by the proved affine interpolation with $B(u^2)\ge v^2$. This is a mathematical reuse of the calibrated bound. It does not mean substituting a smaller alpha directly into the original square remainder $c_0$; that direct substitution can make $c_0$ negative.

For a direct calibration at its reference parameter, replace $S$ by $S-\varepsilon$, keeping $P$ fixed. The square remainders change by

$$
\Delta c_1=(2S+1)\varepsilon-\varepsilon^2>0,
\qquad \Delta c_0=P\varepsilon>0.
$$

The strict inequalities $S>0$, $S^2>4P$, and all finitely many strict initialization, feedback, and terminal conditions persist for sufficiently small positive $\varepsilon$. Although $K$ decreases by $P\varepsilon$, its required strict inequalities persist by continuity. The calibration formulas are continuous on $S^2>4P$, and their positive norm stays positive. Conservative rational interval bounds can be chosen anew with sufficient precision. Thus a boundary value of either square remainder can be moved into the interior without losing the chain.

A positive entropy persists under a small increase of alpha by the transport estimate, with the same rectangle if desired. A reference calibration with $\beta>\alpha$ continues to apply to nearby larger alpha below $\beta$. A calibration with $\beta=\alpha$ can first be made interior by the preceding $S$ perturbation and then continued by continuity. Finite chains therefore yield upward openness.

For downward closure of the entropy itself, from a witness at $\alpha_0$ set $\theta=\alpha/\alpha_0$, retain $h$, and replace $(G,c)$ by $(\theta G,\theta c)$. Then

$$
m_\alpha=\theta m_{\alpha_0}+\theta c(\alpha_0-\alpha)r\ge0,
$$

$$
J_\alpha=\theta J_{\alpha_0}+(1-\theta)s(s-1)h'(s)
\ge\theta\delta W.
$$

Its finite positive normalization can be divided out. The calibration compatibility reuse preserves the comparison rectangle at smaller alpha. Consequently the nonempty achievable set in this stated class is an interval $(0,\alpha_*)$, with $\alpha_*\le1$.

If $\alpha_*<1$ and a particular strict chain is valid at $\alpha_*$, then its resulting rectangle has $P_{\rm reg}=0$. A positive value would supply a positive witness and, by openness, a larger achievable parameter. Nonnegativity of the unrestricted supremum follows from the existing unit-mass left-endpoint signal boundary layer. The established approximation theorems then also give $P_{\rm ac}=P_{\rm BV}=0$ on that rectangle. This conclusion does not assert regular attainment of zero or existence of a strict calibration chain at the endpoint.

## Fixed-rectangle continuation example

The complete [theory note](../../theory/positive-margin-parameter-openness.md) was also checked. Its fixed-rectangle identity follows from changing only the smooth potential part of $G$, and $H'=sh''$ gives $|H|\le KM|s-1|$. Together with $|c(r^2-1)/2|\le cV|r-1|$, this validates the stated bound $2(KM+cV)|\Delta\alpha|W$.

An independent Fraction calculation compared the frozen and extended JSON witnesses directly. The candidate differs only in alpha, the declared margin, and its scope label; the comparison descriptor differs only in alpha. The increment is exactly $10^{-11}$. The independently recomputed retained margin is

$$
\frac{5086635351362400419200745483}
{6250000000000085710257300000000000}
\;=\;8.138616562179729\ldots\cdot10^{-7}
\;>\;\frac1{1250000}.
$$

The exact terminal upper-density increment allowance is
$239/13380553997000>10^{-11}$, obtained by solving the new upper-density inequality directly. This checks the example's strict alpha increment and declared margin independently of the direct full-domain entropy replay.

For finite-piece transport, piece count is preserved when the old partitions include the anchor 1. A segment crossing the anchor must first be split there. The archived candidate already includes 1 in both knot arrays.

Requiring $c>0$ does not change positive feasibility. Given a positive witness with $c=0$, add $\varepsilon$ to $c$ and $\varepsilon\alpha(r^2-1)/2$ to $G$. This leaves $m$ unchanged. The absolute joint-expression change is bounded by $\varepsilon(3V+M)W/2$. Its new normalization is $1+\varepsilon$, so sufficiently small positive $\varepsilon$ retains a positive normalized margin. This also justifies the unrestricted zero-value statement at the endpoint when the feasible class is formulated with $c>0$.

## Review status

The theorem and interval argument pass this independent analytic review with the separate-stretch condition and calibration-reuse class made explicit. The accepted result concerns coefficient optimization and the comparison mechanism. General-data PDE stabilization records use their separately accepted coefficient contract.

The [verification package](../../verification/continuum-20261016/parameter-openness/README.md) includes the fixed continuation example, comparison replay, primary full-domain entropy receipt, and independent direct-J receipt. The direct-J replay accepts all 270 charts and 1120 leaves, with maximum depth 18; the comparison replay accepts seven strict stages and ten rejection controls. The [review manifest](../../verification/continuum-20261016/parameter-openness/independent-review.json) binds the reviewed theory, data, receipts, and shared replay programs.

An additional coordinating-agent analytic check independently rederived the three derivative bounds, the fixed-rectangle alpha estimate, exact transported mass, and the positive-potential perturbation bound. Both checks are AI mathematical reviews.
