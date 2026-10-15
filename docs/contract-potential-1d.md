# One-dimensional positive-potential entropy contract

Contract ID: `ks-joint-entropy-potential-1d-v1`.

This contract concerns the normalized logistic Keller–Segel system

$$
u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),
\qquad v=B u,\qquad B=(I-\partial_x^2)^{-1},
$$

on $\mathbb R$, for every $\lambda>0$, global bounded classical solutions, and $u_0\in BUC(\mathbb R)$ with $\inf u_0>0$. The accepted algebraic inequalities supply uniform exponential stabilization. Analytic review and exact arithmetic acceptance have separate records.

The module `checker_potential_1d` implements this distinct contract. It uses the shared hardened JSON/rational primitives and exact Bernstein subdivision algorithm in `checker`. Its own module contains the signal-square comparison recipe and positive-potential entropy recipe.

## Input schema

The coefficient object has exactly the fields `alpha`, `a`, `V`, `M`, `lo`, `hi`, `G`, `denominator`, `delta`, `h_convexity`, `G_derivative`, `dimension_bound`, `square_S`, `square_P`, and `nonlocal_c`. The dimension is exactly the string `"1"`. Every scalar other than `denominator` is a canonical reduced rational string. The three coefficient vectors have 1 to 65 bounded integer entries, and `denominator` is a positive bounded integer. The shared parser enforces bounded files and integers, unique keys, and the exact field set.

Write $\gamma=\texttt{nonlocal_c}$. Require

$$
0<\alpha<1,\qquad 0<a<1<V,M,\qquad \gamma\ge0,
$$

and positive `delta`, `h_convexity`, `G_derivative`, $S=\texttt{square_S}$ and $P=\texttt{square_P}$.

## Signal square and comparison rectangle

Set

$$
c_1=2-\alpha/2-(S^2+S-2P),\qquad
c_0=\alpha/2-[P^2+(1+S)P],\qquad
K=1-\alpha/2+P(1+S).
$$

Acceptance requires $c_0,c_1\ge0$, $\alpha<K<1$, and

$$
K>V^{-1},\qquad K>\frac{\alpha}{1-(1-\alpha)a},\qquad
M>\frac{1-\alpha a}{1-\alpha}.
$$

The kernel is $Bf(x)=\tfrac12\int_{\mathbb R}e^{-|y-x|}f(y)\,dy$. For $u=v-v''$, define

$$
\mathcal Q_\alpha=(1-\alpha)B(u^2)+\frac\alpha2[v^2+B(v^2)]
+\frac\alpha2(v')^2+\frac{3\alpha}2B[(v')^2]+\alpha B[(v'')^2].
$$

The one-dimensional kernel identity is

$$
\begin{aligned}
\mathcal Q_\alpha(x)={}&Kv(x)^2+(S+\alpha/2)v'(x)^2\\
&+B[(v''+S\operatorname{sgn}(\cdot-x)v'+Pv)^2](x)
+c_1B[(v')^2](x)+c_0B[v^2](x).
\end{aligned}
$$

It follows by expanding the square and integrating on the two half-lines with weight $e^{-s}$. The boundary terms on either half-line are
$-Sf'(0)^2-2Pf(0)f'(0)-P(1+S)f(0)^2$ for the outward restriction $f(s)=v(x\pm s)$. Their average cancels the mixed terms. The full derivation is recorded in the [one-dimensional signal-square contract](contract-1d.md#global-one-dimensional-square). The present checker independently reconstructs the polynomial coefficient identity and strict comparison margins.

The signal evolution is $v_t=v_{xx}+\lambda v-\lambda\mathcal Q_\alpha$. The bound $\mathcal Q_\alpha\ge Kv^2$, scalar logistic comparison, and the expanded density equation yield finite entry into

$$
a\le u\le M,\qquad a\le v\le V.
$$

The carrying capacities are $1/K$, $[1-\alpha/K]/(1-\alpha)$ and $[1-\alpha a]/(1-\alpha)$. All three comparisons are strict. For $0<\theta\le1$, the affine identity $\mathcal Q_{\theta\alpha}=\theta\mathcal Q_\alpha+(1-\theta)B(u^2)$ and $B(u^2)\ge v^2$ preserve this rectangle.

## Entropy and potential obligations

Let $q=s-1$, $z=r-1$, and $D=\texttt{denominator}$. The fixed Legendre recipes are

$$
\begin{aligned}
h_-(1+q)&=q^2\sum_j(\texttt{lo}_j/D)L_j(-2q/(1-a)-1),\\
h_+(1+q)&=q^2\sum_j(\texttt{hi}_j/D)L_j(2q/(M-1)-1),\\
G(1+z)&=z\sum_j(\texttt{G}_j/D)L_j(2(1+z-a)/(V-a)-1).
\end{aligned}
$$

Both density pieces satisfy $h(1)=h'(1)=0$ and $h''(1)=1$, and $G(1)=0$. These anchors give $h\in C^2([a,M])$. Put $H(s)=s h'(s)-h(s)$ and $R(s)=s(s-1)h'(s)$. Exact Bernstein subdivision establishes

$$
h''\ge h_{\rm convexity}>0,\qquad
G'(r)-\gamma\alpha r\ge G_{\rm derivative}>0,
$$

and the joint inequality

$$
R(s)-[\alpha H(s)+G(r)](s-r)+\gamma s(s-1)(r-1)
\ge\delta[(s-1)^2+(r-1)^2]
$$

on $[a,M]\times[a,V]$. Acceptance has eleven continuous-domain checks: two density-curvature checks, the corrected signal-gradient check, and eight joint checks from the two density sides, two signal sides and two triangles. The equilibrium zero has order at least two before exact division by the radial square. Every subdivision covers the full unit square, including its boundary.

## Positive nonlocal energy

Write $q=u-1$ and $z=v-1=Bq$. The energy is

$$
\mathcal E=\int h(u)+\frac\gamma2\int qBq.
$$

On a torus, or for convergent integrals, self-adjointness of $B$ gives

$$
\frac d{dt}\frac\gamma2\int qBq
=-\gamma\int u'v'+\gamma\alpha\lambda\int u(v')^2
-\gamma\lambda\int u(u-1)(v-1).
$$

The elliptic identities

$$
\int u'v'=\int[(v')^2+(v'')^2],\qquad
\int u(v')^2=\int v(v')^2
$$

follow from $u=v-v''$ and $v''(v')^2=((v')^3)'/3$. Testing the density equation with $h'(u)$ and the elliptic equation with $G(v)$ therefore gives

$$
\mathcal E'\le-\int h''(u)(u')^2
-\gamma\int[(v')^2+(v'')^2]
-\lambda G_{\rm derivative}\int(v')^2
-\lambda\delta\int(q^2+z^2).
$$

The positive potential term supplies the cubic reaction contribution in the joint inequality. The one-dimensional total derivative supplies the corrected gradient condition.

## Whole-space localization

Fix $\phi=\exp(-\varepsilon\sqrt{1+|x-y|^2})$, with $0<\varepsilon\le1/2$, and define

$$
\mathcal E_y=\int\phi h(u)+\frac\gamma2\int\phi qz.
$$

The exact elliptic identity

$$
\int\phi qz=\int\phi[(z')^2+z^2]-\frac12\int\phi''z^2
\ge\int\phi(z')^2+(1-\varepsilon^2/2)\int\phi z^2
$$

shows positivity. It also gives $\|z\|_\phi\le(1-\varepsilon^2/2)^{-1}\|q\|_\phi$ and $0\le\int\phi qz\le(1-\varepsilon^2/2)^{-1}\|q\|_\phi^2$, where $\|f\|_\phi^2=\int\phi f^2$. Uniform convexity and bounded branch derivatives make $\mathcal E_y$ comparable to $\|q\|_\phi^2$, uniformly over $y$.

Set $w=B(\phi q)-\phi z$. Then

$$
(I-\partial_x^2)w=2\phi'z'+\phi''z=:\phi F,
\qquad
\|F\|_\phi\le C\varepsilon(\|z\|_\phi+\|z'\|_\phi).
$$

Testing this equation with $w/\phi$ and using $|\phi'|\le\varepsilon\phi$ yields

$$
\|w\|_{\phi^{-1}}+\|w'\|_{\phi^{-1}}
\le C\varepsilon(\|z\|_\phi+\|z'\|_\phi).
$$

The Bessel kernel and its derivative have finite exponential moments below exponent one. Thus all weighted integrals are finite for the bounded fields under consideration, and compact cutoffs justify the integrations.

The exact differentiated potential is

$$
\frac d{dt}\frac12\int\phi qz
=\int\phi zq_t+\frac12\int wq_t.
$$

Insert $q_t=q''-\alpha\lambda(uz')'-\lambda u q$. The commutator term is bounded by

$$
C\varepsilon(\|q'\|_\phi+\alpha\lambda M\|z'\|_\phi+\lambda M\|q\|_\phi)
(\|z\|_\phi+\|z'\|_\phi).
$$

The principal diffusion and cubic terms obey

$$
\begin{aligned}
-\int\phi q'z'&=-\int\phi[(z')^2+(z'')^2]-\int\phi'z'z'',\\
\int\phi u(v')^2&=\int\phi v(v')^2+\frac13\int\phi'(v')^3.
\end{aligned}
$$

The last cubic flux is bounded by $\varepsilon\|v'\|_\infty\|v'\|_\phi^2/3$. The density entropy identity and elliptic multiplier identity have weight fluxes bounded by the same quadratic norms. Young's inequality absorbs all these errors into fixed fractions of

$$
h_{\rm convexity}\|q'\|_\phi^2+
\lambda G_{\rm derivative}\|z'\|_\phi^2+
\lambda\delta(\|q\|_\phi^2+\|z\|_\phi^2)
$$

by choosing $\varepsilon$ sufficiently small for the fixed parameters and rectangle. Hence $\mathcal E_y'\le-\omega\mathcal E_y$ with $\omega>0$ uniform over translation centers. Uniform positive-time Hölder bounds transfer this decay to $\|u-1\|_\infty$. The Bessel kernel and its derivative transfer it to $\|v-1\|_{W^{1,\infty}}$. Consequently

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}
\le Ce^{-\omega_0t},\qquad t\ge1,
$$

for positive constants depending on the parameters and datum.

## Smaller-alpha extension

For an accepted endpoint $\alpha$, use $\alpha_{\rm actual}=\theta\alpha$, $\gamma_{\rm actual}=\theta\gamma$ and $G_{\rm actual}=\theta G$, with $0<\theta\le1$. If $J$ denotes the joint expression above, then

$$
J_{\rm actual}=(1-\theta)R+\theta J\ge\theta\delta(q^2+z^2),
$$

because convexity and the anchors imply $R\ge0$. The corrected gradient obeys

$$
G_{\rm actual}'(r)-\gamma_{\rm actual}\alpha_{\rm actual}r
=\theta[G'(r)-\gamma\alpha r]+\theta(1-\theta)\gamma\alpha r
\ge\theta G_{\rm derivative}>0.
$$

The checker verifies both polynomial identities. The signal-square affine identity supplies the same comparison rectangle throughout $0<\alpha_{\rm actual}\le\alpha$.

## Reports and trusted-base verification

Run `python -m checker_potential_1d [certificate-directory ...] --output report.json`. The default directory set is `certificates-potential-1d/*`. Each receipt binds the coefficient bytes, all own Python sources, imported shared Python sources and this contract by SHA-256. It records `contract_id: ks-joint-entropy-potential-1d-v1`, `dimension_bound: "1"`, and `pde_reviewed: false`.

Coefficient acceptance recomputes all expressions and complete Bernstein covers from the JSON data. Archived subdivisions are parsed and compared with the regenerated cover. The workflow executes the established base checker against candidate coefficient data, freezes its own and shared sources, contract, controls, dependencies and workflow, and preserves every earlier certificate JSON. Initial infrastructure receives code and analytic review before subsequent coefficient acceptance through that base.
