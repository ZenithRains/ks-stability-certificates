# One-dimensional stabilization through alpha=73/80

For every $\lambda>0$ and $0<\alpha\le73/80=0.9125$, a global bounded classical solution of the normalized logistic Keller–Segel system on $\mathbb R$, with $u_0\in BUC(\mathbb R)$ and $\inf u_0>0$, satisfies

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}
\le Ce^{-\omega t},\qquad t\ge1,
$$

for positive constants depending on the parameters and datum. The physical damping condition is $\mu\ge80\chi/73$.

## Fixed comparison rectangle

The [fixed certificate](../certificates-piecewise-1d/one-d-09125/coefficients.json) uses

$$
\alpha_0=\frac{73}{80},\qquad
 a=\frac{2688938413}{5000000000},\qquad
 V=\frac{10443217281}{10000000000},\qquad
 M=\frac{14550535443}{2500000000}.
$$

The positive-floor signal comparison starts from the strict raw floor
$a_0=26440417/50000000$. Its one-dimensional Bessel square uses

$$
S=\frac{9864670239}{10000000000},\qquad
P=\frac{2079171069}{10000000000}.
$$

Six positive normalized Gamma atoms, with common rate $6$ and degrees $28,29,41,42,53,64$, define an exact adjoint polynomial and its squared norm. Seven strict scalar comparison stages raise the density floor from $a_0$ to $a$ and reduce the signal ceiling to $V$. The final strict upper-density comparison supplies $M$. The atom weights and every stage endpoint are fixed in the coefficient object; the [contract](../docs/contract-piecewise-1d.md#positive-floor-signal-comparison) reconstructs their identities and margins with rational arithmetic.

## Piecewise entropy and potential correction

Set

$$
c=\frac{148790261215619}{500000000000000},\qquad
\delta=10^{-7},\qquad h_0=m_0=10^{-8}.
$$

The density entropy has nineteen polynomial-curvature intervals, and the modified signal derivative $m=G'-c\alpha_0 r$ has fourteen. Every curvature has degree at most four. Integration from $h(1)=h'(1)=G(1)=0$ fixes all continuity constants. The one-sided density curvatures are

$$
h''(1-)=\frac{1606258602959749}{10^{15}},\qquad
h''(1+)=\frac{393741397040251}{10^{15}}.
$$

Thus the witness belongs to $C^{1,1}$ and uses distinct one-sided curvatures. The signal multiplier is Lipschitz and continuous across all of its knots.

Exact reconstruction proves $h''\ge h_0$, $m\ge m_0$, and, for $H(s)=sh'(s)-h(s)$ and $R(s)=s(s-1)h'(s)$,

$$
R(s)-[\alpha_0 H(s)+G(r)](s-r)+c s(s-1)(r-1)
\ge\delta[(s-1)^2+(r-1)^2]
$$

throughout $[a,M]\times[a,V]$. The [complete arithmetic receipt](../verification/continuation-20261015/one-d-09125-arithmetic.json) covers all $19\cdot14$ segment-product cells, all shape conditions and every directional equilibrium limit. It has 303 regenerated checks, 846 complete-cover leaves and maximum depth 15.

## Stabilization argument

Use the localized positive-potential entropy

$$
\mathcal E_y(t)=\int\eta_y h(u)+\frac c2\int\eta_y(u-1)B(u-1),
\qquad \eta_y=e^{-\varepsilon\sqrt{1+|x-y|^2}}.
$$

The elliptic identity makes this energy comparable to the weighted squared density deviation. The one-dimensional cancellation

$$
\int\eta_y u(v')^2=\int\eta_y v(v')^2
+\frac13\int\eta_y'(v')^3
$$

pairs the potential-energy gradient with $G'-c\alpha_0 r\ge m_0$. The potential reaction term pairs with the cubic contribution in the joint inequality. The piecewise $C^{1,1}$ and Lipschitz chain rules give the same identities at all density and signal knots. Weighted commutator and flux estimates are absorbed into the positive shape and joint margins. The [contract proof](../docs/contract-piecewise-1d.md#piecewise-regularity-and-positive-nonlocal-energy) then gives exponential entropy decay uniformly over translation centers, followed by uniform density decay and the Bessel-resolvent signal estimate.

For $\theta=\alpha/\alpha_0$, scale both $c$ and $G$ by $\theta$. The joint expression becomes $(1-\theta)R+\theta J$, and

$$
G_\alpha'-c_\alpha\alpha r
=\theta(G'-c\alpha_0r)+\theta(1-\theta)c\alpha_0r
\ge\theta m_0.
$$

The floor descriptor's exact compatibility preserves the comparison chain. This proves the entire parameter interval $0<\alpha\le\alpha_0$.

## Reproduction and review

```sh
python -m checker_piecewise_1d certificates-piecewise-1d/one-d-09125 --output fresh-piecewise-arithmetic.json
python verification/continuation-20261015/one-d-09125-review.py certificates-piecewise-1d/one-d-09125 --repo . --receipt fresh-piecewise-arithmetic.json --output fresh-piecewise-review.json
```

The [independent Fraction replay](../verification/continuation-20261015/one-d-09125-review.py) reconstructs every integrated polynomial, knot identity, floor adjoint, scalar stage and Bernstein cover. Its [review receipt](../verification/continuation-20261015/one-d-09125-review.json) binds the fixed coefficient bytes and frozen verifier sources. Arithmetic status is `algebra-certified`. The AI analytic and arithmetic reviews record separate derivations with shared sources; external independent mathematical review has status `pending`.
