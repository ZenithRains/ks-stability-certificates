# AI analytic review of the positive-potential criterion

Reviewer: Codex AI subagent, sharing sources with the proposing AI agent. The derivative signs, localized positivity and commutator estimates were derived separately. External mathematical review has status `pending`.

Consider $u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u)$, $v=(I-\Delta)^{-1}u$, on $\mathbb R^d$, with $\lambda>0$, $0<\alpha<1$, a global bounded classical solution, $u_0\in BUC(\mathbb R^d)$ and $\inf u_0>0$. Fix an eventual rectangle $a\le u\le M$, $a\le v\le V$. Write $q=u-1$, $z=v-1=Bq$. Let $c>0$, $h\in C^2([a,M])$, $h''\ge h_0>0$, $h(1)=h'(1)=0$, $G\in C^1([a,V])$, $G(1)=0$. Put $H(s)=sh'(s)-h(s)$ and $R(s)=s(s-1)h'(s)$. Assume on that rectangle

$$
R(s)-\alpha H(s)(s-r)+c s(s-1)(r-1)-G(r)(s-r)
\ge\delta[(s-1)^2+(r-1)^2],
$$

and $G'\ge c\alpha M+g_0$, with $\delta,g_0>0$. These conditions give $\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}\le C e^{-\omega t}$ for $t\ge1$, with $C,\omega>0$ depending on the parameters and datum.

## Unweighted derivative

For smooth fields with convergent integrals, self-adjointness of $B$ gives

$$
\frac d{dt}\frac c2\int qBq
=c\int zq_t
=-c\int\nabla q\cdot\nabla z+c\alpha\lambda\int u|\nabla z|^2-c\lambda\int u q z.
$$

The signs match the proposed joint inequality. Also

$$
\int\nabla q\cdot\nabla z=\int(|\nabla z|^2+(\Delta z)^2).
$$

## Positive whole-space localization

For $\phi=\exp(-\varepsilon\sqrt{1+|x-y|^2})$ and $0<\varepsilon\le1/2$, define

$$
\mathcal E_y=\int\phi h(u)+\frac c2\int\phi qz.
$$

The exact elliptic identity is

$$
\int\phi qz
=\int\phi(|\nabla z|^2+z^2)-\frac12\int\Delta\phi\,z^2
\ge\int\phi|\nabla z|^2+(1-\varepsilon^2/2)\int\phi z^2.
$$

Thus the localized pair is positive. Cauchy–Schwarz in the same identity gives

$$
\|z\|_\phi\le(1-\varepsilon^2/2)^{-1}\|q\|_\phi,\qquad
0\le\int\phi qz\le(1-\varepsilon^2/2)^{-1}\|q\|_\phi^2.
$$

Together with the two-sided quadratic bounds for $h$, these estimates make $\mathcal E_y$ comparable to $\|q\|_\phi^2$, uniformly in $y$.

## Commutator estimate

Set $w=B(\phi q)-\phi z$. Then

$$
(I-\Delta)w=2\nabla\phi\cdot\nabla z+z\Delta\phi=:\phi F,
$$

where

$$
\|F\|_\phi\le C_d\varepsilon(\|z\|_\phi+\|\nabla z\|_\phi).
$$

Test this equation with $w/\phi$. Since $|\nabla\log\phi|\le\varepsilon$, the left side is coercive on the squared $L^2(\phi^{-1})$ norms of $w$ and $\nabla w$. Consequently

$$
\|w\|_{\phi^{-1}}+\|\nabla w\|_{\phi^{-1}}
\le C_d\varepsilon(\|z\|_\phi+\|\nabla z\|_\phi).
$$

Here $|\Delta\phi|/\phi\le(d+1)\varepsilon$. The weighted integrals are finite: the Bessel kernel and gradient have finite exponential moments below exponent one, so $w,\nabla w=O(\phi)$ for the present bounded smooth fields. Compact cutoffs justify the test and their removal.

Differentiation now gives the exact formula

$$
\frac d{dt}\frac12\int\phi qz
=\int\phi zq_t+\frac12\int wq_t.
$$

Use $q_t=\Delta q-\alpha\lambda\nabla\cdot(u\nabla z)-\lambda u q$ in the last integral. Integration by parts and the weighted commutator bound give an error bounded by

$$
C\varepsilon(\|\nabla q\|_\phi+\alpha\lambda M\|\nabla z\|_\phi+\lambda M\|q\|_\phi)
(\|z\|_\phi+\|\nabla z\|_\phi).
$$

The constant includes the fixed energy coefficient $c$.

## Main localized dissipation

The principal extra derivative equals

$$
\begin{aligned}
c\int\phi zq_t={}&-c\int\phi\nabla q\cdot\nabla z
+c\alpha\lambda\int\phi u|\nabla z|^2-c\lambda\int\phi u qz\\
&-c\int z\nabla\phi\cdot\nabla q
+c\alpha\lambda\int u z\nabla\phi\cdot\nabla z.
\end{aligned}
$$

Moreover,

$$
-\int\phi\nabla q\cdot\nabla z
=-\int\phi(|\nabla z|^2+(\Delta z)^2)-\int\Delta z\nabla\phi\cdot\nabla z.
$$

The last term is absorbed by half of the negative Laplacian-square term and an $O(\varepsilon^2)\|\nabla z\|_\phi^2$ term. Combine the principal reaction term with the local entropy identity and the stated joint inequality. The elliptic multiplier contributes $-\lambda\int\phi G'(v)|\nabla z|^2$. It absorbs $c\alpha\lambda\int\phi u|\nabla z|^2$, leaving $-\lambda g_0\|\nabla z\|_\phi^2$.

The remaining local and nonlocal weight fluxes are quadratic errors. Young's inequality absorbs them, together with the commutator error, into fixed fractions of

$$
h_0\|\nabla q\|_\phi^2+\lambda g_0\|\nabla z\|_\phi^2
+\lambda\delta(\|q\|_\phi^2+\|z\|_\phi^2)
$$

by choosing $\varepsilon>0$ sufficiently small for the fixed parameters, bounds and margins. Thus $\mathcal E_y'\le-\omega\mathcal E_y$ with $\omega>0$ uniform in the translation center. The standard uniform Hölder-ball argument and integrability of the Bessel kernel and gradient yield uniform exponential density and $W^{1,\infty}$ signal decay.

This proves the analytic closure of the proposed criterion. Fixed rational witnesses and a distinct finite-arithmetic acceptance contract supply its coefficient records.

## Improved one-dimensional derivative condition

In dimension one, the exact cancellation

$$
\int\phi u(v')^2=\int\phi v(v')^2+\frac13\int\phi'(v')^3
$$

follows from $u=v-v''$. Consequently the sufficient signal condition is the weaker pointwise bound

$$
G'(r)\ge c\alpha r+g_0\qquad(a\le r\le V).
$$

The additional flux is bounded by $c\alpha\lambda\varepsilon\|v'\|_\infty\|v'\|_\phi^2/3$ and is absorbed by half the signal-gradient margin by choosing $\varepsilon$ sufficiently small. This supplies the same localized exponential decay proof on the line.

## Parameter descent

For a record at $\alpha_0$, set $\theta=\alpha/\alpha_0$ and scale both the potential-energy coefficient and signal multiplier:

$$
c_\alpha=\theta c,\qquad G_\alpha=\theta G.
$$

Writing $D$ for the new joint expression, the exact identity is

$$
D_\alpha=(1-\theta)R+\theta D_{\alpha_0}.
$$

Convexity and the anchor imply $R\ge0$, so the quadratic margin is $\theta\delta>0$. In the one-dimensional derivative condition,

$$
G_\alpha'(r)-c_\alpha\alpha r
=\theta[G'(r)-c\alpha_0r]+\theta(1-\theta)c\alpha_0r
\ge\theta g_0>0.
$$

The same argument applies to the all-dimensional sufficient derivative bound using $M$ in place of $r$. This establishes the entire interval $0<\alpha\le\alpha_0$.

The zero-potential case recovers the established local entropy criterion. The accepted one-dimensional coefficient records use $C^2$ density entropies with both second derivatives normalized to one at equilibrium.
