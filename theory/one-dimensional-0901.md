# One-dimensional stabilization through $\alpha=901/1000$

Let $d=1$, $\lambda>0$ and $0<\alpha\le901/1000$. Every global bounded classical solution of the normalized logistic Keller–Segel system on $\mathbb R$, with $u_0\in BUC(\mathbb R)$ and $\inf u_0>0$, satisfies

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}
\le C e^{-\omega t},\qquad t\ge1,
$$

for constants $C,\omega>0$ depending on the parameters and datum. In physical variables the damping condition is $\mu\ge1000\chi/901$.

## Rational square and comparison rectangle

Fix

$$
\alpha_0=\frac{901}{1000},\qquad
S=\frac{986771711}{10^9},\qquad
P=\frac{205495063}{10^9}.
$$

The [one-dimensional square identity](../docs/contract-1d.md) gives

$$
\mathcal Q_{\alpha_0}(x)=Kv(x)^2+(S+\alpha_0/2)v'(x)^2
+B[(v''+S\operatorname{sgn}(\cdot-x)v'+Pv)^2](x)
+c_1B(v'^2)(x)+c_0B(v^2)(x),
$$

where

$$
K=\frac{957771777918562793}{10^{18}},\qquad
c_1=\frac{5370132479}{10^{18}},\qquad
c_0=\frac{582031619}{5\cdot10^{17}}.
$$

Both remainder coefficients are strictly positive. The strict eventual comparison rectangle has parameters

$$
a=\frac{11974317}{20000000},\qquad
V=\frac{104409207}{10^8},\qquad
M=\frac{465211111}{10^8}.
$$

The exact comparison margins are

$$
\begin{aligned}
K-1/V
&=\frac{191819457251796835151}{104409207000000000000000000},\\
K-\frac{\alpha_0}{1-(1-\alpha_0)a}
&=\frac{2231353450542605238193}{1106737801000000000000000000},\\
M-\frac{1-\alpha_0a}{1-\alpha_0}
&=\frac{99037}{4950000000}.
\end{aligned}
$$

## Joint entropy and decay

The [fixed rational coefficients](../certificates-1d/one-d-0901/coefficients.json) reconstruct the density entropy and signal multiplier under `ks-joint-entropy-1d-v1`. They satisfy $h(1)=h'(1)=G(1)=0$, $h''(1)=1$, and

$$
h''\ge10^{-7},\qquad G'\ge10^{-7},
$$

$$
R(s)-[\alpha_0H(s)+G(r)](s-r)
\ge10^{-6}[(s-1)^2+(r-1)^2]
$$

throughout $[a,M]\times[a,V]$, where $H(s)=sh'(s)-h(s)$ and $R(s)=s(s-1)h'(s)$. The [arithmetic receipt](../verification/kernel-research-20261015/one-d-0901-arithmetic.json) covers all eleven obligations using 277 exact Bernstein subrectangles, with maximum depth 16. The [archived subdivision](../certificates-1d/one-d-0901/subdivision.json) records the complete recomputed cover.

The weighted entropy argument in the [source proof](refined_stabilization.tex) gives exponential decay uniformly over translation centers. Positive-time regularity upgrades this to uniform density decay, and the Bessel resolvent gives the signal estimate. For $\theta=\alpha/\alpha_0$, the affine signal identity and $G_\alpha=\theta G$ preserve the comparison rectangle and supply the joint margin $\theta10^{-6}>0$.

## Search provenance and review

The search chose a rational square close to the sharp real square boundary and used degree-40 Legendre families for density curvature and signal derivative. The derivative-Legendre linear program used target margin $10^{-5}$, derivative floor $10^{-6}$, coefficient bound $10^5$, HiGHS-IPM and 20 initial rounds. Multistart separation then located local minima across all eight joint regions. An exact negative corner from an intermediate candidate supplied an additional linear constraint. Refinement index 7 supplied the fixed accepted snapshot.

The common coefficient denominator is $10^{18}$. Exact anchored normalization, exported joint margin $10^{-6}$ and derivative margins $10^{-7}$ define the accepted data. The coefficient SHA-256 is `f83d3cefeaf1d1f77b8bed18cd45c8139d78eace5218b5f1f1c3bc76ed317c63`.

The [AI analytic review of the one-dimensional argument](../docs/reviews/one-dimensional-090-20261015.md) establishes the kernel boundary terms and weighted analytic closure. Arithmetic status is `algebra-certified`; external independent mathematical review has status `pending`.

```sh
python -m checker_1d certificates-1d/one-d-0901 --output verification/kernel-research-20261015/fresh-one-d-0901.json
```
