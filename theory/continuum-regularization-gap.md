# Coupled resolvents close the positive-margin regularization gap

Research date: 2026-10-15. Independent AI review: [record](../verification/continuum-20261015/reviews/regularization-independent-review.json). Scope: fixed-alpha, fixed-comparison-rectangle coefficient optimization for the one-dimensional positive-potential entropy criterion. This is a density theorem for coefficient families, with no new fixed general-data alpha endpoint and no assertion that an uncapped regular optimizer is attained.

The PDE context is normalized logistic Keller–Segel on R, every fixed lambda>0, global bounded classical solutions, BUC initial density of positive infimum. The coefficient problem fixes

\[
0<\alpha<1,\quad 0<a<1<V\le M,\qquad R=[a,M]\times[a,V].
\]

Write q=s−1,z=r−1,W=q²+z², p=h', and

\[
D_c[h,G](s,r)=s(s-1)p(s)-[\alpha(sp(s)-h(s))+G(r)](s-r)+c s(s-1)(r-1).
\tag{1}
\]

The [continuum optimization framework](continuum-entropy-optimization.md) defines the completed BV family. Here it has convex Lipschitz h, a completed nondecreasing derivative graph p, and a completed monotone G graph of the form

\[
G(r)=\frac{c\alpha}{2}(r^2-1)+T_0(r),\qquad dT_0\ge0,\qquad c\ge0.
\]

The anchored values h(1)=0 and 0 in p(1),G(1) are retained. The joint inequality is required for all independent choices of the completed p and G traces, including outer endpoint traces. This is precisely the split-domain BV completion of the linked continuum framework. Its global normalization is

\[
\mathcal N=\operatorname{var}(p)+\operatorname{var}(T_0)+c=1,
\tag{2}
\]

where the variations include endpoint and left/right anchor masses. Regular functions have k=h'' in L-infinity, m=G'−c alpha r in L-infinity, both nonnegative.

## 1. Main theorem

**Positive-margin density.** Suppose a normalized completed BV witness satisfies

\[
D_c[h,G](s,r)\ge\delta W(s,r)\qquad\hbox{on all of }R,
\qquad\delta>0.
\tag{3}
\]

For every eta>0 there exist normalized regular coefficients h_eta in C1,1, G_eta Lipschitz, c_eta>=0 such that h_eta(1)=h_eta'(1)=G_eta(1)=0,

\[
h_\eta''\ge0,\qquad G_\eta'-c_\eta\alpha r\ge0\quad\hbox{a.e.},
\qquad D_{c_\eta}[h_\eta,G_\eta]\ge(\delta-\eta)W.
\tag{4}
\]

For eta<delta, arbitrarily small positive constant curvature and m-density perturbations give strict positive curvature and modified-gradient margins while retaining a positive joint margin.

Consequently, with the continuum framework's definitions,

\[
P_{\rm reg}=P_{\rm ac}=P_{\rm BV}.
\tag{5}
\]

Positive feasibility is equivalent for the three families. Equality of values does not assert existence of a regular maximizing coefficient pair, a finite polynomial maximizing pair, or an attained finite dual. A comparison proof remains necessary before a coefficient statement gives a PDE parameter range.

## 2. Resolvents, anchors, and the original rectangle

Extend h linearly outside [a,M], with its outer endpoint slopes, and extend G constantly outside [a,V], with its outer endpoint values. Fill every graph jump by its closed vertical segment. These are bounded maximal monotone graphs p and G. They contain zero at 1. The extensions introduce no larger output magnitude than the old endpoint traces.

For epsilon>0 and each s,r in the original rectangle, define P,T,sigma,rho by

\[
s=\sigma+\alpha\varepsilon P,\quad P\in p(\sigma),
\qquad
r=\rho+\varepsilon T,\quad T\in G(\rho).
\tag{6}
\]

Monotonicity gives unique sigma,rho and unique outputs P,T. Indeed, input increments are the sums of two nonnegative increments, which also proves

\[
0\le\frac{P(s_2)-P(s_1)}{s_2-s_1}\le\frac1{\alpha\varepsilon},
\qquad
0\le\frac{T(r_2)-T(r_1)}{r_2-r_1}\le\frac1\varepsilon.
\tag{7}
\]

Surjectivity follows from filling graph jumps and the identity term in (6). Because the old graphs contain zero at 1, sigma lies between s and 1, and rho lies between r and 1. In particular the old evaluation point (sigma,rho) belongs to the **same comparison rectangle**. No extrapolated joint inequality is used. At s=r=1 the selected outputs are zero, including when the old anchor has atoms.

The Moreau envelope is

\[
h_\varepsilon(s)=h(\sigma)+\frac{\alpha\varepsilon}{2}P^2,
\qquad h_\varepsilon'(s)=P,
\qquad G_\varepsilon(r)=T.
\tag{8}
\]

The first identity is equivalently the minimum of h(x)+(s−x)²/(2 alpha epsilon). Thus h_epsilon is convex C1,1 and anchored by h_epsilon(1)=h_epsilon'(1)=0; G_epsilon is Lipschitz and G_epsilon(1)=0. Every selected old output is a finite original completed trace or an intermediate value between traces. The original full joint condition applies, since (1) is affine separately in p and G.

No weak-* point-evaluation continuity is asserted or needed.

## 3. Exact joint identity and the coupled cancellation

Put

\[
Q=\sigma-1,\qquad Z=\rho-1,\qquad h=h(\sigma),
\qquad q=Q+\alpha\varepsilon P,\quad z=Z+\varepsilon T.
\]

The leading expression is

\[
L(q,z;P,T)=(1-\alpha)qP+\alpha zP-(q-z)T.
\]

The different resolvent parameters in (6) produce the exact cancellation

\[
L(q,z;P,T)-L(Q,Z;P,T)
=\varepsilon[\alpha(1-\alpha)P^2+T^2].
\tag{9}
\]

There is no mixed PT term. With the **same c** on both sides, the full entropy contribution to the difference is

\[
\begin{aligned}
\Delta_{\rm ent}={}&\varepsilon\bigg\{
\alpha[(2-\alpha)\sigma-1]P^2+T^2+\alpha^2 P h\\
&\quad+\alpha T(QP-h)-\frac{\alpha^2}{2}P^2(s-r)
\bigg\}+\alpha^2\varepsilon^2P^3.
\end{aligned}
\tag{10}
\]

Here s−r is the **new-coordinate** difference. The remaining potential contribution is

\[
c\,[F(q,z)-F(Q,Z)],\qquad F(q,z)=(1+q)qz.
\tag{11}
\]

Thus

\[
D_c[h_\varepsilon,G_\varepsilon](s,r)
=D_c[h,G](\sigma,\rho)+\Delta_{\rm ent}
+c[F(q,z)-F(Q,Z)].
\tag{12}
\]

For reference, expanding the full difference in epsilon gives epsilon coefficient

\[
\begin{aligned}
&\alpha(1-\alpha)P^2+T^2
+\alpha[(2-3\alpha/2)Q+\alpha Z/2]P^2\\
&+\alpha h(\alpha P-T)+\alpha QPT
+c[\alpha P(1+2Q)Z+T(1+Q)Q],
\end{aligned}
\]

epsilon² coefficient

\[
\alpha^2(1-\alpha/2)P^3+\alpha^2P^2T/2
+c[\alpha^2P^2Z+\alpha PT(1+2Q)],
\]

and epsilon³ coefficient c alpha² P² T. These identities are checked by exact polynomial arithmetic in the accompanying script.

## 4. Uniform constants from global mass normalization

All constants below depend only on alpha and the fixed rectangle. Set

\[
\gamma=\alpha(1-\alpha)>0,\qquad b=\gamma/4,
\quad R_0=\max(1-a,M-1),
\]

\[
B=1+\frac\alpha2\max(1-a^2,V^2-1),
\qquad K_c=\alpha V+B/a.
\tag{13}
\]

The normalization gives |P|<=1, |T|<=B, c<=1. Convexity and the zero anchor give

\[
0\le h(\sigma)\le QP\le |Q||P|,
\qquad 0\le QP-h(\sigma)\le |Q||P|.
\tag{14}
\]

Take

\[
r_0=\min\left(\frac14,\frac\gamma{4(4\alpha+\alpha^2+1)}\right),
\qquad
0<\varepsilon\le\min(1,a/(2B)).
\tag{15}
\]

### 4.1 The near-equilibrium region

Assume max(|q|,|z|)<=r0. The old coordinates have no greater absolute deviations. Also

\[
\alpha\varepsilon|P|=|q-Q|\le|q|\le r_0.
\]

Using (14) in (10), all terms beyond the leading buffer have absolute negative contribution at most

\[
\varepsilon r_0(4\alpha+\alpha^2+1)(P^2+T^2).
\]

For example, the coefficient errors in P² are bounded by
r0[alpha(2−alpha)+2 alpha²+alpha], the mixed term by alpha r0|PT|, and the epsilon²P³ term uses alpha epsilon|P|<=r0. The choice of r0 therefore gives

\[
\Delta_{\rm ent}\ge\frac{3\gamma}{4}\varepsilon(P^2+T^2).
\tag{16}
\]

Along the segment from (Q,Z) to (q,z), each coordinate has the same sign and no larger magnitude than its new endpoint. Since

\[
\nabla F=((1+2q)z,(1+q)q),
\]

its norm there is at most (1+2r0)sqrt(W). The displacement has norm at most epsilon sqrt(P²+T²). Young's inequality gives

\[
|c\Delta F|
\le\frac\gamma4\varepsilon(P^2+T^2)
+\frac{(1+2r_0)^2}{\gamma}\varepsilon W.
\tag{17}
\]

Hence the near region has at least gamma/2 of the epsilon buffer left.

### 4.2 The far region

If max(|q|,|z|)>r0, then W>=r0². The following explicit finite bound follows term by term from (10):

\[
\begin{aligned}
K_{\rm ent}={}&\alpha[(2-\alpha)M+1]+B^2+\alpha^2R_0
+2\alpha B R_0\\
&+\frac{\alpha^2}{2}(M-a)+\alpha^2.
\end{aligned}
\]

In particular |Delta_ent|<=epsilon K_ent. The potential term obeys

\[
|c\Delta F|\le\varepsilon K_{\rm pot},\qquad
K_{\rm pot}=R_0[\alpha(1+2R_0)+MB].
\]

This uses only the global segment derivative bounds and (6). Let K=K_ent+K_pot and S=P²+T²<=1+B². Then

\[
\Delta_{\rm ent}+c\Delta F
\ge b\varepsilon S
-\frac{K+b(1+B^2)}{r_0^2}\varepsilon W.
\tag{18}
\]

Combining (16)–(18), define

\[
C_0=\max\left\{
\frac{(1+2r_0)^2}{\gamma},
\frac{K+b(1+B^2)}{r_0^2}
\right\}.
\]

We have proved on the **entire rectangle**

\[
D_c[h_\varepsilon,G_\varepsilon](s,r)
\ge D_c[h,G](\sigma,\rho)
+b\varepsilon S-C_0\varepsilon W.
\tag{19}
\]

## 5. Restoring the exact modified-gradient lower bound

The old completed graph satisfies, for rho1<=rho2 and ordered selected outputs,

\[
T_2-T_1\ge\frac{c\alpha}{2}(\rho_2^2-\rho_1^2).
\]

Because rho=r−epsilon G_epsilon(r) is Lipschitz nondecreasing, differentiation at almost every r gives

\[
G_\varepsilon'\ge c\alpha\rho(1-\varepsilon G_\varepsilon'),
\qquad
G_\varepsilon'\ge\frac{c\alpha\rho}{1+\varepsilon c\alpha\rho}.
\tag{20}
\]

This argument includes old graph jumps and singular continuous parts; no old derivative is invoked. Since rho>=r−epsilon B and rho<=V, take

\[
c_\varepsilon=
\frac{c(1-\varepsilon B/a)}{1+\varepsilon c\alpha V}.
\tag{21}
\]

Then 0<=c_epsilon<=c and

\[
G_\varepsilon'-c_\varepsilon\alpha r\ge0,
\qquad 0\le c-c_\varepsilon\le K_c\varepsilon.
\tag{22}
\]

The same definition includes c=0. Replacing c by c_epsilon changes the joint by at most

\[
\frac M2 K_c\varepsilon W,
\]

because |s(s−1)(r−1)|<=MW/2. With

\[
C=C_0+\frac M2K_c,
\]

(19) becomes

\[
D_{c_\varepsilon}[h_\varepsilon,G_\varepsilon]
\ge\delta(Q^2+Z^2)+b\varepsilon S-C\varepsilon W.
\tag{23}
\]

## 6. Pulling the quadratic margin to the new coordinates

For every t>0,

\[
W\le(1+t)(Q^2+Z^2)+(1+1/t)\varepsilon^2S.
\]

Take t=2 delta epsilon/b. Then

\[
\delta(Q^2+Z^2)+b\varepsilon S
\ge\frac\delta{1+2\delta\varepsilon/b}W
+\frac b2\varepsilon S.
\]

Consequently the regularized coefficients have joint margin

\[
\kappa_\varepsilon=
\frac\delta{1+2\delta\varepsilon/b}-C\varepsilon
\longrightarrow\delta.
\tag{24}
\]

For all sufficiently small positive epsilon, kappa_epsilon>0. Thus the local argument has produced a global margin approaching the old one, with an explicit O(epsilon) loss rather than an unspecified weak convergence assertion.

## 7. Global normalization and value equality

The resolvents move both interval endpoints toward 1 in the old coordinates. Their output ranges therefore shrink:

\[
P(M)-P(a)\le\operatorname{var}(p),\qquad
G_\varepsilon(V)-G_\varepsilon(a)\le
G(V)_{\rm outer}-G(a)_{\rm outer}.
\]

Let N_epsilon be the mass of the regularized triple. With Delta=V²−a²,

\[
\begin{aligned}
N_\varepsilon
&=P(M)-P(a)+G_\varepsilon(V)-G_\varepsilon(a)
-c_\varepsilon\alpha\Delta/2+c_\varepsilon\\
&\le1+(c-c_\varepsilon)(\alpha\Delta/2-1)
\le1+C_N\varepsilon,
\end{aligned}
\tag{25}
\]

where C_N=K_c max(alpha Delta/2−1,0). Endpoint atoms may be discarded by the resolvents; their absence is not needed for this upper bound.

If kappa_epsilon>0, N_epsilon>0: zero nonnegative mass would make every coefficient zero and contradict the positive joint inequality. Divide h_epsilon,G_epsilon,c_epsilon by N_epsilon. The resulting normalized margin is at least

\[
\frac{\kappa_\varepsilon}{1+C_N\varepsilon}\longrightarrow\delta
\quad\hbox{from a certified lower bound}.
\tag{26}
\]

This proves positive-margin density. The preceding continuum framework supplies P_reg<=P_ac<=P_BV and nonnegativity of their suprema. If P_BV>0, apply the theorem to its normalized BV optimizer. If P_BV=0, those inequalities and nonnegativity already force equality. This proves (5) for every fixed alpha in (0,1) and every stated comparison rectangle.

For completeness, delta<=Dmax=a/[2(1−a)] for a normalized feasible triple. Before renormalization, the same corner estimate implies

\[
N_\varepsilon\ge\kappa_\varepsilon/D_{\max}.
\]

Hence, if kappa_epsilon>=delta/2, the normalized curvatures have explicit finite caps

\[
0\le h_{\varepsilon,\rm norm}''
\le\frac{2D_{\max}}{\delta\alpha\varepsilon},
\qquad
0\le m_{\varepsilon,\rm norm}
\le\frac{2D_{\max}}{\delta\varepsilon}.
\tag{27}
\]

This is an a-priori bounded-regularity approximation theorem for every positive BV margin. It does not give uniform caps for an optimizer as epsilon tends to zero.

## 8. What follows and what remains

The finite physical-point exact dual upper hierarchy now converges to the regular optimum, not merely a possibly larger BV value. Existence of a positive BV witness and existence of a bounded-curvature regular witness are equivalent. The same fixed-alpha, fixed-box scope applies throughout.

The construction is C1,1/Lipschitz. A general proof that every such positive witness has a finite polynomial or finite piecewise-polynomial witness is a separate representation question; the previous Lipschitz-curvature capped hierarchy covers the additional hypotheses stated there. No new alpha endpoint or zero-valued exact dual certificate is generated by this density theorem alone. The proof uses only filled monotone graphs, explicit resolvents, convexity, polynomial identities, and quantified inequalities.

Classical background: Moreau's quadratic infimal regularization and monotone graph resolvents are established tools. The model-specific ingredient here is the alpha epsilon versus epsilon coupling in (6), its exact cancellation (9), the full joint estimate, and restoration of the variable lower bound G'>=c alpha r.

Primary source: J.-J. Moreau, “Proximité et dualité dans un espace hilbertien,” Bulletin de la Société Mathématique de France 93 (1965), 273–299, DOI 10.24033/bsmf.1625; Sections 7 and 12, https://www.numdam.org/article/BSMF_1965__93__273_0.pdf . The elementary one-dimensional construction above is included to make the proof self-contained.

## 9. Exact checks

Run `python3 verification/continuum-20261015/regularization/verify_resolvent_identities.py` from the repository root. The [standard-library Fraction script](../verification/continuum-20261015/regularization/verify_resolvent_identities.py) verifies the leading cancellation, compact full-joint identity, complete epsilon-cubic expansion and quadratic norm pullback as formal polynomials in eight independent variables. It also checks 36 exact finite monotone-step graph examples, filled anchor-jump resolvents, three sets of near-radius/c-repair/pullback constants, and byte-reproducible [JSON output](../verification/continuum-20261015/regularization/exact-receipt.json). The output binds this theory note and the verifier by SHA-256; the [manifest](../verification/continuum-20261015/regularization/manifest.json) binds the sources, archived output, and independent review. These checks support the displayed algebra and graph formulas; the quantified near/far and measure-family arguments are proved in the text.
