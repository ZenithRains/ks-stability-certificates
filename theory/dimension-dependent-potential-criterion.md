# A dimension-dependent positive-potential criterion

Research date: 2026-10-15. This note concerns

$$
u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u),
\qquad v=(I-\Delta)^{-1}u
$$

on $\mathbb R^d$, $0<\alpha<1$, every $\lambda>0$, global bounded classical solutions, and $u_0\in BUC(\mathbb R^d)$ with $\inf u_0>0$. Suppose scalar or kernel comparisons supply an eventual rectangle $a\le u\le M$, $a\le v\le V$, with $0<a<1<V\le M$. The estimate retains positive weighted Hessian terms in the derivative of the positive Bessel potential. Sections 1–4 prove a conditional stabilization criterion. Section 5 records searches; it supplies no new accepted endpoint.

## 1. The weighted elliptic identity

For $u=v-\Delta v$ and a $C^2$ scalar weight $F$, integration by parts gives

$$
\begin{aligned}
\int F(v)\nabla u\cdot\nabla v
={}&\int F(v)|\nabla v|^2
+\frac13\int F(v)(\Delta v)^2
+\frac23\int F(v)|D^2v|^2\\
&-\frac13\int F''(v)|\nabla v|^4.
\end{aligned}
\tag{1}
$$

Indeed, writing $I=\int F'(v)\Delta v|\nabla v|^2$, $J=\int F(v)(\Delta v)^2$ and $K=\int F(v)|D^2v|^2$, the Hessian integration identity is

$$
K=J+\frac32 I+\frac12\int F''(v)|\nabla v|^4.
$$

The left side of (1) is $\int F|\nabla v|^2+J+I$. Thus (1) follows directly. If $F\ge0$ and $F''\le0$ on $[a,V]$, all terms on its right are nonnegative.

For $d\le D$, put

$$
\eta_D=\frac{1+2/D}{3},\qquad
\sigma_D=1-\eta_D=\frac{2(D-1)}{3D}.
$$

The trace inequality yields the stronger estimate

$$
\int F(v)\nabla u\cdot\nabla v
\ge\int F(v)|\nabla v|^2
+\eta_D\int F(v)(u-v)^2.
\tag{2}
$$

For a dimension-uniform statement use $\eta=1/3$, $\sigma=2/3$. For one dimension, $\eta_1=1$ and $\sigma_1=0$.

This weighted Bochner calculation uses the classical Bochner identity and integration by parts. The criterion combines it with the model-specific anchored elliptic multiplier and positive potential. The calculations hold first on a torus or for convergent integrals. Whole-space translated weights are handled in Section 4.

## 2. A general nonnegative concave multiplier

Write $q=u-1$, $z=v-1=Bq$, $B=(I-\Delta)^{-1}$. Let $c\ge0$, $h(1)=h'(1)=G(1)=0$, and define $H(s)=s h'(s)-h(s)$, $R(s)=s(s-1)h'(s)$. The positive-potential energy is

$$
\mathcal E=\int h(u)+\frac c2\int qBq.
$$

Its extra derivative is

$$
\frac d{dt}\frac c2\int qBq
=-c\int\nabla u\cdot\nabla v
+c\alpha\lambda\int u|\nabla v|^2
-c\lambda\int u(u-1)(v-1).
\tag{3}
$$

Test the elliptic equation with the equilibrium-anchored multiplier

$$
T(u,v)=uF(v)-F(1).
$$

Then

$$
\int T(u,v)(u-v)
=\int F(v)\nabla u\cdot\nabla v
+\int uF'(v)|\nabla v|^2.
\tag{4}
$$

Combining (2)–(4) with the density entropy identity gives the following sufficient conditions, with positive $g_0,\delta$. The entropy may be convex $C^1$, with locally Lipschitz derivative and finitely many $C^2$ pieces. Its curvature is required to be nonnegative almost everywhere:

$$
h''\ge0,\qquad F\ge0,\qquad F''\le0,
\tag{5}
$$

$$
G'(r)+\alpha F(r)-\alpha(c-F'(r))U\ge g_0
\quad\text{for }U=a,M,
\tag{6}
$$

and

$$
\begin{aligned}
&R(s)-[\alpha H(s)+G(r)](s-r)+c s(s-1)(r-1)\\
&\quad-\alpha[sF(r)-F(1)](s-r)
+\alpha\eta F(r)(s-r)^2
\ge\delta[(s-1)^2+(r-1)^2]
\end{aligned}
\tag{7}
$$

on the full comparison rectangle. The two endpoint tests (6) imply the combined gradient margin for every $u\in[a,M]$. Neither a separate sign for $F'$ nor a separate sign for $G'$ is required. The energy remains positive because $h$ is convex and $\int qBq=\int(z^2+|\nabla z|^2)$.

Conditions (5)–(7) are linear inequalities in fixed polynomial coefficients for $h,G,F,c$. They therefore define a concrete enlarged coefficient-search problem.

## 3. The minimal trace-penalty form

Choose $F(r)=c(r-a)$, and set

$$
\widetilde G(r)=G(r)+\alpha[rF(r)-F(1)].
$$

Since $F'=c$, condition (6) becomes exactly

$$
\widetilde G'(r)-c\alpha r\ge g_0.
\tag{8}
$$

The joint expression (7) reduces to

$$
\begin{aligned}
&R(s)-[\alpha H(s)+\widetilde G(r)](s-r)
+c s(s-1)(r-1)\\
&\qquad-\alpha\sigma c(r-a)(s-r)^2
\ge\delta[(s-1)^2+(r-1)^2].
\end{aligned}
\tag{9}
$$

Thus the accepted one-dimensional positive-potential mechanism extends to higher dimensions with one explicit nonnegative trace penalty. The losses are $\sigma_1=0$, $\sigma_2=1/3$, $\sigma_3=4/9$, $\sigma_4=1/2$, and $\sigma=2/3$ uniformly over dimensions. Larger values of $\sigma$ give conservative sufficient conditions.

This reduction gives a small computable search extension: retain the one-dimensional corrected signal derivative and subtract the final cubic polynomial in (9). A single quadratic-gradient bound $u\le M$ is replaced by the exact elliptic Hessian structure.

For smaller $\alpha_{\rm actual}=\theta\alpha$, use $c_{\rm actual}=\theta c$ and $\widetilde G_{\rm actual}=\theta\widetilde G$. With $J$ denoting (9),

$$
J_{\rm actual}=(1-\theta)R+\theta J
+\theta(1-\theta)\alpha\sigma c(r-a)(s-r)^2
\ge\theta\delta(q^2+z^2).
$$

Also

$$
\widetilde G_{\rm actual}'-c_{\rm actual}\alpha_{\rm actual}r
=\theta(\widetilde G'-c\alpha r)+\theta(1-\theta)c\alpha r
\ge\theta g_0.
$$

The coefficient criterion is therefore preserved for every smaller positive alpha on the same comparison rectangle. Applying it to the PDE also requires that rectangle to hold for the smaller parameter; the established affine signal-comparison descent supplies this in the existing comparison mechanisms.

## 4. Whole-space weights

Let $\phi=e^{-\varepsilon\sqrt{1+|x-y|^2}}$. The exact weighted form of (1) has the three additional fluxes

$$
\frac13\int F\Delta v\,\nabla\phi\cdot\nabla v
+\frac23\int F\,\nabla\phi\cdot D^2v\nabla v
-\frac13\int F'|\nabla v|^2\nabla\phi\cdot\nabla v.
\tag{10}
$$

The Hessian flux splits into trace and deviatoric parts. Its deviatoric part is absorbed by the same $F$-weighted nonnegative Hessian square. The trace part is controlled by $\Delta v=v-u=z-q$ and the strict joint margin. The last flux is bounded by

$$
\frac\varepsilon3\|F'\|_\infty\|\nabla v\|_\infty
\int\phi|\nabla v|^2.
$$

Consequently $F$ may vanish at an endpoint; all Hessian fluxes carry the same $F$ factor. The anchor $T(1,1)=0$ gives $|T(u,v)|\le C(|q|+|z|)$, so its elliptic weight flux is quadratic.

The positive-potential localization uses

$$
\int\phi qz=\int\phi(z^2+|\nabla z|^2)-\frac12\int\Delta\phi\,z^2
$$

and the commutator $w=B(\phi q)-\phi z$, satisfying

$$
(I-\Delta)w=2\nabla\phi\cdot\nabla z+z\Delta\phi,
\qquad
\|w,\nabla w\|_{\phi^{-1}}\le C\varepsilon\|z,\nabla z\|_\phi.
$$

Here $\|f\|_\phi^2=\int\phi f^2$ and $\|f\|_{\phi^{-1}}^2=\int\phi^{-1}f^2$. Testing $z-\Delta z=q$ by $\phi z$ gives

$$
\|z\|_\phi\le(1-\varepsilon^2/2)^{-1}\|q\|_\phi,
\qquad \|\nabla z\|_\phi\le C\|q\|_\phi.
\tag{11}
$$

The following diffusion calculation removes the need for a strictly positive curvature lower bound. Define

$$
P_\phi=\frac12\int\phi qz,
\qquad\psi=\frac12[\phi z+B(\phi q)]=\phi z+\frac12w.
$$

Then $P_\phi'=\int\psi q_t$, and two integrations by parts give

$$
\begin{aligned}
\int\psi\Delta q
={}&\int\phi q(z-q)+\int q\nabla\phi\cdot\nabla z\\
&+\frac12\int qz\Delta\phi+\frac12\int qw.
\end{aligned}
\tag{12}
$$

This follows from the exact identity
$\Delta\psi=\phi(z-q)+\nabla\phi\cdot\nabla z+z\Delta\phi/2+w/2$.
The first term in (12) is at most
$[(1-\varepsilon^2/2)^{-1}-1]\|q\|_\phi^2$ by (11), and the remaining terms are $O(\varepsilon)\|q\|_\phi^2$. No $\nabla q$ error occurs. The potential transport and reaction identities have main terms

$$
\alpha\lambda\int\phi u|\nabla z|^2,
\qquad -\lambda\int\phi u qz,
$$

and errors containing only $q,z,\nabla z,w,\nabla w$, all bounded by
$O(\varepsilon)(\|q\|_\phi^2+\|\nabla z\|_\phi^2)$ for fixed $\lambda$.

The local entropy identity is also exact:

$$
\begin{aligned}
\frac d{dt}\int\phi h(u)
={}&-\int\phi h''(u)|\nabla q|^2
-\lambda\int\phi[R(u)-\alpha H(u)(u-v)]\\
&+\int\Delta\phi\,h(u)
+\alpha\lambda\int h(u)\nabla\phi\cdot\nabla v.
\end{aligned}
\tag{13}
$$

Thus nonnegative curvature suffices; its gradient term can be retained or discarded. The $G$ boundary term is bounded using $G(1)=0$. All errors in (10)–(13), including the anchored $T$ flux, are absorbed by the strict $\delta,g_0$ margins for sufficiently small $\varepsilon>0$ depending on the fixed parameters and eventual bounds.

To check coercivity without a global strict curvature bound, set $r=1$ in (7) and let $s\to1$ from either side. The one-sided curvatures satisfy

$$
(1-\alpha)h''(1\pm)-\alpha(1-\eta)F(1)\ge\delta>0.
\tag{14}
$$

Both are positive. Continuity of each curvature piece near its endpoint, convexity, and the compact density interval imply constants $0<C_1\le C_2<\infty$ with
$C_1(s-1)^2\le h(s)\le C_2(s-1)^2$ on $[a,M]$. This conclusion remains true if the curvature vanishes away from equilibrium. The positive weighted potential and (11) then give $\mathcal E_\phi\asymp\|q\|_\phi^2$.

After absorption,

$$
\mathcal E_\phi'
\le-\frac{\lambda\delta}{2}\|q\|_\phi^2
-\frac{\lambda g_0}{2}\|\nabla z\|_\phi^2
\le-\omega\mathcal E_\phi
$$

for some $\omega>0$, uniformly over the weight center $y$. Positive-time uniform parabolic regularity turns this translated weighted $L^2$ decay into uniform exponential density decay. The Bessel kernel and its first derivative belong to $L^1$, which gives exponential $W^{1,\infty}$ signal decay. This proves the stated conditional criterion with $h''\ge0$. The [independent AI review of the nonnegative-curvature extension](../docs/reviews/nonnegative-curvature-20261015.md) records the localization argument for the one-dimensional specialization. External PDE review is pending.

For the general criterion (5)–(7), smaller $\alpha_{\rm actual}=\theta\alpha$ uses $F_{\rm actual}=F$, $c_{\rm actual}=\theta c$, and $G_{\rm actual}=\theta G$. Its joint residual equals $(1-\theta)R+\theta J$, while its gradient margin is the endpoint margin times $\theta$ plus $\theta(1-\theta)c\alpha u$. Convexity gives $R\ge0$. Section 3 gives the corresponding descent after the special affine reduction.

## 5. Checks and current search evidence

The identity and the anchored elliptic relation were rederived independently by the root and critical-review agents. [verify_bochner_identity.py](../verification/continuation-20261015/new-methods/verify_bochner_identity.py) checks both with exact standard-library Fraction arithmetic on positive two- and three-dimensional Fourier polynomials, including a decreasing concave quadratic $F$. The results are in [exact-bochner-examples.json](../verification/continuation-20261015/new-methods/exact-bochner-examples.json). [verify_localized_identities.py](../verification/continuation-20261015/new-methods/verify_localized_identities.py) additionally checks all three weighted Bochner flux signs, the localized potential diffusion identity (12), and the full signal-quadratic shift identity (15), using finite Fourier polynomials and exact Fraction arithmetic. Its output is [exact-localized-examples.json](../verification/continuation-20261015/new-methods/exact-localized-examples.json). These checks verify identities; an accepted coefficient endpoint requires full-rectangle inequalities.

Current numerical pruning, distinguished from exact algebraic acceptance:

- The full nonnegative-concave-$F$ necessary node LP remains infeasible at the existing all-dimension $\alpha=.79$ obstruction rectangle. It permits arbitrary concave $F$ values and enclosed integrals, rather than restricting $F$ to affine functions.
- At the old dimension-at-most-four $\alpha=.81$ obstruction nodes, the extended necessary LP is feasible through the positive potential with $F=0$; a complete polynomial witness has not been obtained from that grid observation.
- On the proposed three-dimensional $\alpha=.85$ rectangle with $K=.894$, a coarse 48-node necessary LP is feasible, while a 65-node affine-$F$ refinement and the piecewise searches are infeasible.
- A stronger independently calibrated comparison constant $K=.894397$ permits the strict rectangle $a=.330916$, $V=1.118082$, $M=4.791486$. Necessary node LPs remain feasible, including nodes concentrated near equilibrium. The computed feasible solutions have $F(1)=0$; for a nonnegative concave function with $1$ in the interior this forces $F\equiv0$. Current piecewise polynomial searches with the crude $M$ gradient condition and with the strong trace correction have produced no complete candidate on that rectangle. Attempts included degree six pieces, extra layers at $1\pm10^{-4}$ and $1\pm10^{-5}$, and a separate $c=1$ normalization. These results describe those finite search representations and are not impossibility statements for the analytic criterion.

This note establishes the conditional dimension-dependent criterion. A coefficient record requires its own exact complete-cover certificate and comparison proof.

## 6. A corrected floor-shift diagnostic

For the exact signal quadratic reaction

$$
\begin{aligned}
Q_\alpha[u,v]
={}&(1-\alpha)B(u^2)+\frac\alpha2[v^2+B(v^2)]
+\frac\alpha2|\nabla v|^2\\
&+\frac{3\alpha}{2}B(|\nabla v|^2)+\alpha B(|D^2v|^2),
\end{aligned}
\qquad v=Bu,
$$

write $u=m+w$, $v=m+z$, $Bw=z$. Direct expansion gives

$$
Q_\alpha[m+w,m+z]
=Q_\alpha[w,z]+m[(2-\alpha)z+\alpha Bz]+m^2.
\tag{15}
$$

The cross term differs from $2mz$ by $\alpha m(Bz-z)$. It has no fixed sign and must be kept in a density-floor bootstrap. For an explicit positive periodic example in one coordinate, choose
$w=\varepsilon(1+\cos kx)$ and
$z=\varepsilon[1+\cos kx/(1+k^2)]$.
At $x=0$ the difference is
$-\alpha m\varepsilon k^2/(1+k^2)^2<0$.
Therefore a floor map derived by replacing the cross term by $2mz$ is invalid. This diagnostic preserves the exact linear competition created by shifting the chemotaxis term.

## 7. Structural pruning

Several apparently larger multiplier families reduce to the existing signal multiplier.

- For an increasing density multiplier $A$, positivity of the symmetric Markov resolvent gives $\int A(u)(u-Bu)\ge0$. Pointwise, $A(s)(s-r)\ge A(r)(s-r)$. Consequently a pointwise joint criterion using this density multiplier is dominated by the choice $G_{\rm new}=G+A$, whose signal derivative margin also improves.
- A convex Jensen correction $k(u)-k(v)$ is likewise dominated by the signal multiplier $k'(v)(u-v)$, because $k(s)-k(r)\ge k'(r)(s-r)$.
- If the nonnegative Hessian terms in (1) are discarded, the concave-$F$ multiplier has no additional one-dimensional power after the change $\widetilde G=G+\alpha[rF-F(1)]$. Retaining the trace term yields the dimension-dependent penalty (9).

These algebraic reductions focus further searches on constraints that retain more of the spatial resolvent relation.
