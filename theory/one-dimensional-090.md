# One-dimensional stabilization through $\alpha=9/10$

Let $d=1$, $\lambda>0$ and $0<\alpha\le9/10$. Every global bounded classical solution of the normalized logistic Keller–Segel system on $\mathbb R$, with $u_0\in BUC(\mathbb R)$ and $\inf u_0>0$, satisfies

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}\le C e^{-\omega t},\qquad t\ge1,
$$

for constants $C,\omega>0$ depending on the parameters and datum. In physical variables the damping condition is $\mu\ge10\chi/9$.

## Kernel square and comparison rectangle

The [one-dimensional contract](../docs/contract-1d.md) uses the exact Bessel kernel $Bf(x)=\frac12\int e^{-|y-x|}f(y)\,dy$. Fix

$$
\alpha_0=\frac9{10},\qquad S=\frac{9867}{10000},\qquad P=\frac{821}{4000}.
$$

The global kernel-square identity gives

$$
\begin{aligned}
\mathcal Q_{\alpha_0}(x)={}&K v(x)^2+(S+\alpha_0/2)v'(x)^2\\
&+B[(v''+S\operatorname{sgn}(\cdot-x)v'+Pv)^2](x)
+c_1B(v'^2)(x)+c_0B(v^2)(x),
\end{aligned}
$$

where

$$
K=\frac{38310807}{40000000},\qquad
c_1=\frac{22311}{100000000},\qquad
c_0=\frac{8181}{80000000}.
$$

Every term after $Kv^2$ is nonnegative. Scalar signal and density comparisons yield finite entry into $[a,M]\times[a,V]$, with

$$
a=\frac{603}{1000},\qquad V=\frac{10441}{10000},\qquad M=\frac{2287}{500}.
$$

The exact strict margins are

$$
K-1/V=\frac{3135887}{417640000000},\quad
K-\frac{\alpha_0}{1-(1-\alpha_0)a}=\frac{6653379}{375880000000},\quad
M-\frac{1-\alpha_0a}{1-\alpha_0}=\frac1{1000}.
$$

## Joint entropy and decay

The [fixed rational coefficients](../certificates-1d/one-d-090/coefficients.json) give a twice continuously differentiable density entropy and an increasing signal multiplier, normalized by $h(1)=h'(1)=G(1)=0$ and $h''(1)=1$. Exact reconstruction proves

$$
h''\ge10^{-6},\qquad G'\ge10^{-6},\qquad
R(s)-[\alpha_0H(s)+G(r)](s-r)
\ge10^{-5}[(s-1)^2+(r-1)^2]
$$

on the full comparison rectangle. The [arithmetic receipt](../verification/one-dimensional-20261015/arithmetic.json) covers all eleven conditions with 119 exact Bernstein subrectangles, to depth 10.

The weighted entropy argument in [the source proof](refined_stabilization.tex) gives exponential decay uniformly over translation centers. Positive-time regularity upgrades this to uniform density decay; the Bessel resolvent gives the signal estimate. For $\theta=\alpha/\alpha_0$, the affine signal identity and $G_\alpha=\theta G$ preserve the comparison rectangle and supply the joint margin $\theta10^{-5}>0$.

The [AI analytic review](../docs/reviews/one-dimensional-090-20261015.md) rederives the kernel boundary terms and analytic closure. The [independent Fraction review](../verification/one-dimensional-20261015/one-d-090-review.json) reconstructs every polynomial and complete cover. Arithmetic status is `algebra-certified`; external independent mathematical review has status `pending`.

```sh
python -m checker_1d certificates-1d/one-d-090 --output verification/one-dimensional-20261015/fresh.json
```
