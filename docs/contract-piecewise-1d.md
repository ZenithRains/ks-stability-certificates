# One-dimensional piecewise entropy and positive-floor contract

Contract ID: `ks-joint-entropy-piecewise-1d-v1`.

The model is the normalized logistic Keller–Segel system on the line,

$$
u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),
\qquad v=(I-\partial_x^2)^{-1}u=:Bu.
$$

Fix $\lambda>0$, $0<\alpha<1$, a global bounded classical solution, and initial density $u_0\in BUC(\mathbb R)$ with $\inf u_0>0$. This contract supplies the arithmetic conditions for

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}
\le Ce^{-\omega t},\qquad t\ge1,
$$

with $C,\omega>0$ depending on the parameters and datum. The module `checker_piecewise_1d` combines a positive-floor signal comparison with a convex piecewise entropy. Arithmetic acceptance and external mathematical review have separate records.

## Fixed input and scalar normalization

The top-level object has exactly the fields `contract_id`, `alpha`, `a`, `V`, `M`, `potential_coefficient`, `delta`, `h_convexity`, `modified_G_derivative`, `denominator`, `h_knots`, `h_curvatures`, `signal_knots`, `modified_G_derivatives`, and `floor`.

Every scalar except the integer `denominator` is a canonical reduced rational string. The contract ID is the string above. Require

$$
0<\alpha<1,\quad 0<a<1<V,M,\quad c=\texttt{potential_coefficient}\ge0,
\quad \delta,h_0,m_0>0,
$$

where $h_0=\texttt{h_convexity}$ and $m_0=\texttt{modified_G_derivative}$. The common integer denominator $D$ lies between $1$ and $10^{24}$. The shared reader bounds each input file by 8 MiB, requires unique JSON keys, and accepts bounded integer and canonical rational representations.

The density knots $a=s_0<\cdots<s_J=M$ and signal knots $a=r_0<\cdots<r_K=V$ each contain $1$ as an interior knot. Each list has at most $33$ entries, and $JK\le1024$. There is one integer Legendre coefficient row per consecutive interval, with at most $17$ entries and the shared 120-digit integer bound.

On $[s_j,s_{j+1}]$, the row `h_curvatures[j]` defines

$$
h''(s)=\frac1D\sum_\ell h_{j\ell}L_\ell\!\left(
\frac{2(s-s_j)}{s_{j+1}-s_j}-1\right).
$$

The checker integrates these polynomials outward from $h(1)=h'(1)=0$, assigning every integration constant from the preceding interval. It checks the resulting $h,h'$ continuity at every knot. A single scale condition fixes

$$
h''(1-)+h''(1+)=2.
$$

The two one-sided curvatures retain their independent values. This equation fixes the overall positive scale of the homogeneous criterion.

On each signal interval, `modified_G_derivatives` defines a polynomial $m(r)$ by the same local Legendre recipe. The multiplier is reconstructed from

$$
G(r)=\frac{c\alpha}{2}(r^2-1)+\int_1^r m(t)\,dt.
$$

Thus $G(1)=0$, $G$ is continuous at every signal knot, and $G'(r)-c\alpha r=m(r)$ on each interval. Exact checks establish $h''\ge h_0$ and $m\ge m_0$ on every closed segment.

## Positive-floor signal comparison

The `floor` object has exactly `square_S`, `square_P`, `initial_a`, `gamma`, `atoms`, and `stages`. It fixes rational $S,P>0$, $0<a_0<1$, $\sigma=\texttt{gamma}>1/2$, one to eight atoms, and one to thirty-two stages. An atom has exactly `degree` and `weight`, with integer $2\le k\le64$ and positive rational weight $w_k$. A stage has exactly `V` and `a_out`, with $V>1$ and $0<a_{\rm out}<1$.

Set

$$
c_1=2-\alpha/2-(S^2+S-2P),\quad
c_0=\alpha/2-[P^2+(1+S)P],\quad
K=1-\alpha/2+P(1+S).
$$

Require $c_0,c_1\ge0$, $\alpha<K<1$, and the strict initial comparison

$$
K>\frac{\alpha}{1-(1-\alpha)a_0}.
$$

The global one-dimensional square is

$$
\begin{aligned}
\mathcal Q_\alpha(x)={}&Kv(x)^2+(S+\alpha/2)v'(x)^2
+B[(v''+S\operatorname{sgn}(\cdot-x)v'+Pv)^2](x)\\
&+c_1B[(v')^2](x)+c_0B[v^2](x),
\end{aligned}
$$

where

$$
\mathcal Q_\alpha=(1-\alpha)B(u^2)+\frac\alpha2[v^2+B(v^2)]
+\frac\alpha2(v')^2+\frac{3\alpha}{2}B[(v')^2]+\alpha B[(v'')^2].
$$

The [signal-square derivation](contract-1d.md#global-one-dimensional-square) gives the half-line boundary terms, and $v_t=v_{xx}+\lambda v-\lambda\mathcal Q_\alpha$. The raw comparison first establishes the strict density floor $a_0$.

For the additional estimate, define the normalized nonnegative half-line tests

$$
\psi_k(s)=\frac{\sigma^{k+1}}{k!}s^k e^{-\sigma s},\qquad
\psi=\sum_k w_k\psi_k,\qquad I=\sum_k w_k.
$$

Let $p$ be the polynomial obtained by coefficient back-substitution in

$$
p''-(2\sigma+S)p'+(\sigma^2+S\sigma+P)p
=\sum_k\frac{w_k\sigma^{k+1}}{k!}
\big[(1-\sigma^2)s^k+2\sigma k s^{k-1}-k(k-1)s^{k-2}\big].
$$

The positive diagonal $\sigma^2+S\sigma+P$ fixes this polynomial uniquely. Put

$$
\phi=e^{(1-\sigma)s}p(s),\qquad
C=p'(0)-(S+\sigma)p(0),\qquad
N=\int_0^\infty e^{-(2\sigma-1)s}p(s)^2\,ds.
$$

The checker reconstructs every coefficient of $p$, verifies its defining identity, and evaluates $N>0$ by exact factorial Laplace moments. For an outward restriction $f$ and $L=\partial_s^2+S\partial_s+P$,

$$
\int_0^\infty e^{-s}\phi Lf
=\int_0^\infty\psi(f-f'')-\phi(0)f'(0)+Cf(0).
$$

The average of the two outward identities cancels the first-derivative boundary terms. Cauchy–Schwarz and an established density floor $u\ge b$ therefore give

$$
\mathcal Q_\alpha\ge Kv^2+\frac{(bI+Cv)_+^2}{N}.
$$

The exponential rates $\sigma>1/2$ justify the norm and boundary limits for bounded positive-time $v,v',v''$.

For every stage, using the established floor $b$, the checker requires

$$
\begin{aligned}
F_b(V)&=KV^2+(bI+CV)_+^2/N-V>0,\\
F_b'(V)&=2KV-1+2C(bI+CV)_+/N>0,\\
\frac{1-\alpha V}{1-\alpha}-a_{\rm out}&>0,
\qquad a_{\rm out}>b.
\end{aligned}
$$

The function $F_b$ is convex, so its positive value and upward derivative at $V$ give finite signal entry below $V$. Scalar density comparison then gives the stated strict higher floor. The last stage matches the top-level $a,V$ exactly, and

$$
M>\frac{1-\alpha a}{1-\alpha}
$$

gives the final density ceiling. Positivity of $B$ supplies the signal floor. The solution consequently enters $[a,M]\times[a,V]$.

The exact constant-profile identity and compatibility check are

$$
I+C=P\int_0^\infty e^{-s}\phi(s)\,ds,\qquad
(I+C)_+^2\le(1-K)N.
$$

For $v\ge b$, this makes the improved lower bound at most $v^2$. The affine identity
$\mathcal Q_{\theta\alpha}=\theta\mathcal Q_\alpha+(1-\theta)B(u^2)$ and $B(u^2)\ge v^2$ preserve the same improved bound for $0<\theta\le1$. The monotonic scalar carrying capacities preserve the entire finite comparison chain and final rectangle throughout the smaller-parameter interval.

## Joint entropy over the complete segment product

Write $H(s)=s h'(s)-h(s)$ and $R(s)=s(s-1)h'(s)$. Every pair of a density segment and a signal segment receives an exact check of

$$
R(s)-[\alpha H(s)+G(r)](s-r)+c s(s-1)(r-1)
\ge\delta[(s-1)^2+(r-1)^2].
$$

All segment products are covered. A product adjoining $(1,1)$ is split into the two triangles

$$
(q,z)=(Q\rho,Z\rho\tau),\qquad (q,z)=(Q\rho\tau,Z\rho),
\qquad 0\le\rho,\tau\le1,
$$

with signed interval lengths $Q,Z$. The checker first verifies the joint polynomial has order at least two, and then divides each transformed monomial by $\rho^2$ exactly. The boundary $\rho=0$ retains the full directional quadratic form, including each choice of one-sided derivatives. Every other product is checked by a direct affine square map.

The number of regenerated checks is $J+K+JK+4$: one curvature check per density segment, one modified derivative check per signal segment, and the entire joint product with the four additional equilibrium triangles. The shared rational Bernstein routine replaces each unresolved rectangle by both children. A completed receipt consists of a complete covering family with nonnegative exact lower bounds.

## Piecewise regularity and positive nonlocal energy

Finite polynomial segments and the continuity identities give $h\in C^{1,1}([a,M])$ and $G\in W^{1,\infty}([a,V])$. The Sobolev chain rules hold almost everywhere. On any level set at a knot, the spatial gradient of the corresponding smooth field vanishes almost everywhere. Continuous $h'$ and $G$ give the integration identities across every interface. The positive curvature lower bound gives

$$
\tfrac12h_0(s-1)^2\le h(s)\le C_h(s-1)^2
$$

on the whole density interval, with finite $C_h$.

For $q=u-1$ and $z=v-1=Bq$, use the positive-potential energy

$$
\mathcal E=\int h(u)+\frac c2\int qBq.
$$

The [positive-potential derivation](contract-potential-1d.md#positive-nonlocal-energy) gives

$$
\frac d{dt}\frac c2\int qBq
=-c\int u'v'+c\alpha\lambda\int u(v')^2-c\lambda\int u(u-1)(v-1).
$$

The identities $\int u'v'=\int[(v')^2+(v'')^2]$ and
$\int u(v')^2=\int v(v')^2$ combine the reaction term with the joint inequality and the gradient term with $G'-c\alpha r=m\ge m_0$.

On the line, choose translated weights $\eta_y=e^{-\varepsilon\sqrt{1+|x-y|^2}}$ and
$\mathcal E_y=\int\eta_y h(u)+(c/2)\int\eta_y qz$. The elliptic identity

$$
\int\eta_y qz=\int\eta_y[(z')^2+z^2]-\tfrac12\int\eta_y''z^2
$$

makes this energy uniformly comparable to $\|q\|_{L^2(\eta_y)}^2$ for sufficiently small positive $\varepsilon$. The commutator
$w=B(\eta_y q)-\eta_y z$ solves
$(I-\partial_x^2)w=2\eta_y'z'+\eta_y''z$ and has weighted norm
$O(\varepsilon)(\|z\|_{\eta_y}+\|z'\|_{\eta_y})$. The localized cubic identity adds
$\frac13\int\eta_y'(v')^3$. The [whole-space absorption argument](contract-potential-1d.md#whole-space-localization), with the piecewise chain rules above, absorbs these errors into fixed fractions of

$$
h_0\|q'\|_{\eta_y}^2+\lambda m_0\|z'\|_{\eta_y}^2
+\lambda\delta(\|q\|_{\eta_y}^2+\|z\|_{\eta_y}^2).
$$

It yields exponential weighted entropy decay uniformly over translation centers. Positive-time Hölder bounds and the Bessel kernel then give the stated uniform density and $W^{1,\infty}$ signal decay for the BUC data class.

## Smaller parameters and receipts

For $\alpha_{\rm actual}=\theta\alpha$, use $c_{\rm actual}=\theta c$ and $G_{\rm actual}=\theta G$. The exact joint and gradient identities are

$$
J_{\rm actual}=(1-\theta)R+\theta J,
\qquad
G_{\rm actual}'-c_{\rm actual}\alpha_{\rm actual}r
=\theta m+\theta(1-\theta)c\alpha r.
$$

Convexity gives $R\ge0$, and $r\ge a>0$, so the joint and modified derivative margins become at least $\theta\delta$ and $\theta m_0$. Both identities are verified symbolically. The certified floor compatibility supplies the same eventual rectangle.

Run `python -m checker_piecewise_1d [certificate-directory ...] --output report.json`. The default directory family is `certificates-piecewise-1d/*`. Each receipt binds the coefficient bytes, every own Python source including `floor.py`, the three shared parser/Bernstein sources, and this contract by SHA-256. An optional `subdivision.json` is validated as an archive; acceptance regenerates every polynomial and complete cover. Reports record `algebra-certified`, dimension `"1"`, and `pde_reviewed: false`. The trusted-base workflow freezes the module, shared arithmetic, contract, tests and workflow, and preserves all previously accepted coefficient and archive JSON files.
