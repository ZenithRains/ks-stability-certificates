# Sharp elliptic mixed-correlation criterion and absorption by the signal multiplier

Research date: 2026-10-16. Scope: sharp universal periodic elliptic sign criteria and positive-margin feasibility on a fixed comparison rectangle. External independent review is pending.

## 1. Context and precise claims

The project studies the normalized logistic Keller--Segel system

$$
u_t=\Delta u-\alpha\lambda\nabla\!\cdot(u\nabla v)+\lambda u(1-u),
\qquad (I-\Delta)v=u,
$$

on $\mathbb R^d$, with $0<\alpha<1$, $\lambda>0$, and global bounded classical solutions with $u_0\in BUC$ and $\inf u_0>0$. The present result concerns an elliptic identity and the fixed-rectangle positive-potential coefficient criterion. Its first theorem holds in every dimension on periodic domains, with arbitrary period; its second theorem is pointwise algebra for the one-dimensional coefficient criterion. Both theorems apply directly to elliptic states and coefficient functions; the general-data PDE parameter records retain their separately certified comparison and dissipation proofs.

Let $I\subset(0,\infty)$ be an open interval containing $1$, and let $F\in C^1(I)$. For a positive smooth periodic pair satisfying $u=v-\Delta v$ and taking values in $I$, define

$$
\mathscr C_F[u,v]=\int_{\mathbb T_L^d}
   [uF(v)-F(1)](u-v)\,dx,
\qquad \mathbb T_L^d=(\mathbb R/L\mathbb Z)^d.
\tag{1}
$$

**Theorem 1 (sharp universal sign criterion).** For each fixed dimension $d\ge1$, the following statements are equivalent:

1. $\mathscr C_F[u,v]\ge0$ for every $L>0$ and every smooth periodic pair as above.
2. For every $r\in I$,
   $$
   F(r)\ge0,\qquad (rF(r))'=F(r)+rF'(r)\ge0.
   \tag{2}
   $$

The same equivalence holds if one tests only arbitrarily small sinusoidal perturbations of every constant state and allows every period. A prescribed single period gives a different necessity problem because its lowest nonzero frequency is bounded away from zero.

For Theorem 2 fix

$$
0<\alpha<1,\quad 0<a<1<V\le M,\quad
R=[a,M]\times[a,V].
$$

Let $h\in C^{1,1}([a,M])$, $G\in W^{1,\infty}([a,V])$, and $c\ge0$ satisfy

$$
h(1)=h'(1)=G(1)=0,\qquad h''\ge0,\qquad G'(r)\ge c\alpha r
\quad\text{a.e.}
\tag{3}
$$

Write

$$
\begin{aligned}
J_{h,G,c}(s,r)
={}&s(s-1)h'(s)-[\alpha(sh'(s)-h(s))+G(r)](s-r)\\
&+cs(s-1)(r-1),
\qquad W(s,r)=(s-1)^2+(r-1)^2.
\end{aligned}
\tag{4}
$$

**Theorem 2 (absorption).** Suppose $F\in C^1([a,V])$ satisfies (2) on this closed interval. For any $\eta\ge0$, set

$$
S_F(s,r)=[sF(r)-F(1)](s-r),\qquad
\widetilde G(r)=G(r)+\eta[rF(r)-F(1)].
\tag{5}
$$

Then $(h,\widetilde G,c)$ satisfies (3), and

$$
J_{h,\widetilde G,c}(s,r)
=J_{h,G,c}(s,r)-\eta S_F(s,r)
 +\eta F(r)(s-r)^2.
\tag{6}
$$

Consequently,

$$
J_{h,G,c}-\eta S_F\ge\delta W\quad\text{on }R
\quad\Longrightarrow\quad
J_{h,\widetilde G,c}\ge\delta W\quad\text{on }R.
\tag{7}
$$

Thus adjoining any finite nonnegative combination of this mixed-correlation slack family leaves **positive-margin feasibility** unchanged when the signal multiplier $G$ already ranges over the full admissible function class. The reverse inclusion follows by choosing zero slack. Any obstruction to positive feasibility for the full $G$-class therefore also obstructs this augmented class on the same rectangle.

## 2. Proof of the sharp sign criterion

Since $u-v=-\Delta v$, periodic integration by parts gives the exact identity

$$
\begin{aligned}
\mathscr C_F[u,v]
 &=\int[-vF(v)\Delta v+F(v)(\Delta v)^2+F(1)\Delta v]\\
 &=\int [F(v)+vF'(v)]|\nabla v|^2
      +\int F(v)(\Delta v)^2.
\end{aligned}
\tag{8}
$$

All integrations take place on $\mathbb T_L^d$. The constant term integrates to zero. The compact range of $v$ lies in $I$, so $C^1$ regularity suffices for the integration by parts. Condition (2) proves sufficiency.

For necessity, fix $r_0\in I$ and any $k>0$. Take $L=2\pi/k$ and

$$
v_\varepsilon(x)=r_0+\varepsilon\cos(kx_1),
\qquad u_\varepsilon(x)=r_0+(1+k^2)\varepsilon\cos(kx_1).
\tag{9}
$$

For each fixed $k$, sufficiently small positive $\varepsilon$ makes both ranges compact subsets of $I$. Divide (8) by the torus volume and by $\varepsilon^2 k^2$. Continuity of $F$ and $(rF)'$, together with the averages of sine squared and cosine squared, yields

$$
\lim_{\varepsilon\downarrow0}
\frac{\mathscr C_F[u_\varepsilon,v_\varepsilon]}
 {|\mathbb T_L^d|\varepsilon^2 k^2}
=\frac12\big[(rF)'(r_0)+k^2F(r_0)\big].
\tag{10}
$$

Universal nonnegativity implies the bracket is nonnegative for every $k>0$. Letting $k\downarrow0$ gives $(rF)'(r_0)\ge0$; dividing by $k^2$ and letting $k\to\infty$ gives $F(r_0)\ge0$. The small-amplitude limit is taken first for each fixed frequency, which preserves positivity even at large frequency. Since $r_0$ was arbitrary, necessity follows.

For closed comparison intervals, the same perturbation argument applies at every interior constant state; continuity supplies the endpoint conditions. If density and signal ranges differ, constants and perturbations lie in their common interior. This proves necessity on the common interval, which is $(a,V)$ for the project rectangles.

## 3. Proof of absorption and exact scope of normalization

The anchor is preserved because $1F(1)-F(1)=0$. Moreover,

$$
\widetilde G'(r)-c\alpha r
=G'(r)-c\alpha r+\eta(rF(r))'\ge0.
\tag{11}
$$

The density entropy and $c$ are unchanged. Expanding the sole $G$-dependent term in (4) gives

$$
\begin{aligned}
J_{h,\widetilde G,c}
 &=J_{h,G,c}-\eta[rF(r)-F(1)](s-r)\\
 &=J_{h,G,c}-\eta[sF(r)-F(1)](s-r)
     +\eta F(r)(s-r)^2.
\end{aligned}
$$

The last term is nonnegative by (2), proving (6)--(7). Finite sums follow by adding the corresponding nonnegative terms and multiplier increments. Equivalently, their nonnegative linear combination can be collected into one function $F$.

The global mass used by the continuum optimization is

$$
\mathcal N(h,G,c)=\int_a^M h''(s)\,ds
 +\int_a^V[G'(r)-c\alpha r]\,dr+c.
\tag{12}
$$

The transformation has the exact mass increment

$$
\widetilde{\mathcal N}-\mathcal N
=\eta[VF(V)-aF(a)]\ge0.
\tag{13}
$$

Every bounded $C^1$ choice has finite increment. Therefore a strictly positive margin remains strictly positive after division by $\widetilde{\mathcal N}$, and the positive-feasibility assertion is valid with mass normalization. Formula (13) also identifies why equality of the *optimal normalized margin* is a separate claim: (7) preserves the unnormalized margin, whereas the normalization changes. No normalized-value equality is asserted here. An obstruction giving normalized optimum zero applies because a positive unnormalized margin with finite positive mass would normalize to a positive margin.

Strict positive bounds on $h''$ and on $G'-c\alpha r$, when present, are retained by the transformation. The transformed $G$ is Lipschitz on the fixed compact interval. If the original representation permits arbitrary functions, it contains $\widetilde G$. A fixed finite basis may fail to contain this transformed function; apparent gains in such a basis measure the representation restriction. The theorem concerns the full function class and its completed approximation theory.

## 4. Two exact failure mechanisms and a limiting example

Both sign conditions have independent force. With an affine $F(r)=A+Br$, the normalized integral of the sinusoidal pair (9) is exactly

$$
\frac{\mathscr C_F}{|\mathbb T_L^d|}
=\frac{\varepsilon^2 k^2}{2}
  [A+2Br_0+k^2(A+Br_0)],
\tag{14}
$$

because the cubic sine/cosine averages vanish.

* Take $I=(1/2,7/4)$, $F(r)=2-r$, $r_0=3/2$, $k=1/2$, and $\varepsilon=1/100$. Both fields take values in $I$, where $F>0$, but the integral divided by volume is exactly $-7/640000$. The negative coefficient $(rF)'$ is detected at low frequency.
* Take $I=(3/4,5/4)$, $F(r)=r-3/2$, $r_0=1$, $k=2$, and $\varepsilon=1/100$. Both fields take values in $I$, where $(rF)'=2r-3/2>0$, but the integral divided by volume is exactly $-3/10000$. The negative $F$ coefficient is detected at high frequency.

For $F(r)=1/r$, the derivative $(rF)'$ vanishes identically and

$$
S_F(s,r)=\frac{(s-r)^2}{r},\qquad \widetilde G=G.
\tag{15}
$$

Here the full mixed correction is already pointwise nonnegative, and (6) is immediate. More generally $F(r)=r^p$ satisfies both conditions precisely for $p\ge-1$.

## 5. Consequence for the research search

The universal mixed-correlation family (1) gives exactly two local sign conditions, and these same conditions make the multiplier absorption work. Consequently this family cannot overcome a fixed-rectangle zero obstruction for unrestricted $h,G,c$. A further correlation-based improvement must use additional information that escapes the hypothesis of Theorem 2: for example a constraint involving spatial derivatives together with its pointwise budget, a restriction on the actual solution class that changes the universal sign test, or an inequality whose integrand has a different algebraic form. Each proposed extension can be tested against its own sign criterion and absorption identity.

The periodic integral theorem is an exact all-period test. Transferring an integrated correction to the project's weighted whole-space energy requires its localization estimates. The absorption theorem applies pointwise on the rectangle.

## 6. 中文简要

这一类混合相关量的普适正性可以完全刻画。把 $u=v-\Delta v$ 代入并分部积分后，它恰好分成两个平方项；两个系数分别是 $F(v)$ 和 $(vF(v))'$。任意长周期的小振荡检验第二个系数，任意短周期的小振荡检验第一个系数。因此，允许所有周期和所有正椭圆状态时，两个系数非负同时具有充分性与必要性。

这也给出清楚的研究剪枝：只要现有熵方法允许自由选择信号乘子 $G$，上述混合相关修正都能通过替换 $G(r)\mapsto G(r)+\eta[rF(r)-F(1)]$ 吸收，并留下非负平方余项。于是，它们保持同一个比较矩形上的正裕量可行性范围。总质量归一化会改变，所以本结论只比较正裕量是否存在；固定归一化裕量的最优值需要另行分析。

## 7. Accompanying checks

[verify_mixed_correlation.py](../verification/continuum-20261016/mixed-correlation/verify_mixed_correlation.py) checks (6), (11), the affine instance of (8), and the exact counterexamples (14), using Python standard-library rational polynomial arithmetic. Its receipt binds the note and script by SHA-256. The proof of necessity uses the explicitly stated small-amplitude and frequency limits; the exact arithmetic checks record the displayed identities and finite examples.

The [independent AI analytic review](../verification/continuum-20261016/reviews/mixed-correlation-independent-review.md) checks the integration identity, both necessity limits, the multiplier transformation and normalization.

From the repository root:

```sh
python verification/continuum-20261016/mixed-correlation/verify_mixed_correlation.py
```
