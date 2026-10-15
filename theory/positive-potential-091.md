# One-dimensional stabilization through $\alpha=91/100$

Let $d=1$, $\lambda>0$ and $0<\alpha=\chi/\mu\le91/100$. Every global bounded classical solution of

$$
u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),
\qquad v=(I-\partial_x^2)^{-1}u,
$$

on $\mathbb R$, with $u_0\in BUC(\mathbb R)$ and $\inf u_0>0$, satisfies

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}
\le Ce^{-\omega t},\qquad t\ge1,
$$

for constants $C,\omega>0$ depending on the parameters and datum. In physical variables the damping condition is $\mu\ge100\chi/91$.

## Exact comparison rectangle

The [positive-potential contract](../docs/contract-potential-1d.md) uses the one-dimensional Bessel square with

$$
\alpha_0=\frac{91}{100},\qquad S=\frac{98653}{100000},\qquad P=\frac{20739}{100000}.
$$

Its signal-square constant and nonnegative remainders are

$$
K=\frac{9569864567}{10000000000},\qquad
c_1=\frac{85591}{10000000000},\qquad
c_0=\frac{229}{78125000}.
$$

The resulting strict comparison rectangle is

$$
a=\frac{109}{200},\qquad V=\frac{209}{200},\qquad M=\frac{5601}{1000}.
$$

Its exact margins are

$$
K-\frac1V
=K-\frac{\alpha_0}{1-(1-\alpha_0)a}
=\frac{101694503}{2090000000000},\qquad
M-\frac{1-\alpha_0a}{1-\alpha_0}=\frac1{2250}.
$$

Scalar signal and density comparisons therefore give finite entry into $a\le u\le M$, $a\le v\le V$.

## Positive potential and the one-dimensional cancellation

Write $q=u-1$, $z=v-1=Bq$, and set

$$
\gamma=\frac{1558074494630}{892446874477}.
$$

The method adds a positive signal potential to the localized density entropy:

$$
\mathcal E_y(t)=\int\phi h(u)+\frac\gamma2\int\phi qz,
\qquad \phi(x)=e^{-\varepsilon\sqrt{1+|x-y|^2}}.
$$

The elliptic identity

$$
\int\phi qz=\int\phi[(z')^2+z^2]-\frac12\int\phi''z^2
$$

makes this potential positive for sufficiently small $\varepsilon$. Its differentiated reaction term is $-\gamma\lambda\int\phi u(u-1)(v-1)$. Its transport term uses the exact one-dimensional cancellation

$$
\int\phi u(v')^2
=\int\phi v(v')^2+\frac13\int\phi'(v')^3.
$$

The cubic flux is bounded by $\varepsilon\|v'\|_\infty\int\phi(v')^2/3$ and is absorbed by the strict signal-gradient margin.

## Fixed entropy certificate

The [rational coefficient object](../certificates-potential-1d/one-d-091/coefficients.json) defines a $C^2$ convex density entropy $h$ and a signal multiplier $G$ through the contract's fixed Legendre recipe. Both density branches have $h(1)=h'(1)=0$ and $h''(1)=1$, and $G(1)=0$. Put $H(s)=s h'(s)-h(s)$ and $R(s)=s(s-1)h'(s)$. The exact inequalities are

$$
h''\ge10^{-8},\qquad G'(r)-\gamma\alpha_0r\ge10^{-8},
$$

and

$$
R(s)-[\alpha_0H(s)+G(r)](s-r)+\gamma s(s-1)(r-1)
\ge10^{-6}[(s-1)^2+(r-1)^2]
$$

on the full rectangle $[a,M]\times[a,V]$. The [fresh arithmetic receipt](../verification/kernel-research-20261015/potential-091-arithmetic.json) reconstructs all eleven conditions with 196 exact Bernstein subrectangles, to depth 14. The archived subdivision agrees with the regenerated complete cover.

The joint inequality supplies coercive reaction dissipation. The corrected signal derivative absorbs the transport contribution from the positive potential. The weighted resolvent commutator is quadratic in $q,z,z'$ and carries a factor $\varepsilon$; the [contract's whole-space argument](../docs/contract-potential-1d.md#whole-space-localization) absorbs it by choosing $\varepsilon$ sufficiently small. The resulting weighted entropy decays exponentially uniformly over translation centers. Uniform positive-time regularity and the Bessel resolvent give the stated uniform norms.

## The complete interval $0<\alpha\le91/100$

For $\theta=\alpha/\alpha_0$, keep $h$ fixed and use $\gamma_\alpha=\theta\gamma$, $G_\alpha=\theta G$. The joint expression obeys

$$
J_\alpha=(1-\theta)R+\theta J_{\alpha_0}
\ge\theta10^{-6}[(s-1)^2+(r-1)^2].
$$

The corrected gradient obeys

$$
G_\alpha'(r)-\gamma_\alpha\alpha r
=\theta[G'(r)-\gamma\alpha_0r]
+\theta(1-\theta)\gamma\alpha_0r
\ge\theta10^{-8}>0.
$$

The signal-square affine identity preserves the same comparison rectangle. These identities establish the full interval $0<\alpha\le91/100$ for every $\lambda>0$.

The [AI analytic review](../docs/reviews/positive-potential-20261015.md) and [separate sign and localization review](../verification/kernel-research-20261015/positive-potential-independent-sign-review.md) rederive the energy, cubic cancellation, commutator and parameter descent. Arithmetic status is `algebra-certified`; external independent mathematical review has status `pending`.

```sh
python -m checker_potential_1d certificates-potential-1d/one-d-091 --output fresh-potential-091.json
```
