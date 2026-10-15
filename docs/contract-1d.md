# One-dimensional joint entropy contract

Contract ID: `ks-joint-entropy-1d-v1`.

The checker accepts exact rational data for the normalized system

$$
u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),\qquad v=(I-\partial_x^2)^{-1}u
$$

on $\mathbb R$, for $\lambda>0$, global bounded classical solutions, and $u_0\in BUC(\mathbb R)$ with $\inf u_0>0$. Its algebraic obligations support uniform exponential stabilization through an eventual density–signal rectangle and joint entropy dissipation. PDE argument review is recorded separately from exact algebra acceptance.

This is a distinct acceptance contract with its own `checker_1d` module. It shares the hardened JSON/rational input primitives and exact Bernstein subdivision algorithm of `checker`.

## Inputs and square comparison

Inputs are the frozen coefficient fields `alpha`, `a`, `V`, `M`, `lo`, `hi`, `G`, `denominator`, `delta`, `h_convexity`, `G_derivative`, with `dimension_bound` exactly the string `"1"`, and two additional positive canonical rational strings `square_S`, `square_P`. All rational strings are reduced, all coefficient vectors contain 1 to 65 bounded integers, and `denominator` is a positive integer. Unknown fields, duplicate keys, JSON floats and nonfinite numbers fail acceptance.

Require $0<\alpha<1$, $0<a<1<V,M$, and strictly positive $\delta,h_{\rm convexity},G_{\rm derivative},S,P$. Define

$$
c_1=2-\alpha/2-(S^2+S-2P),\quad
c_0=\alpha/2-[P^2+(1+S)P],\quad
K=1-\alpha/2+P(1+S).
$$

Acceptance requires $c_1,c_0\ge0$, $\alpha<K<1$, and the strict comparisons

$$
K>V^{-1},\qquad K>\frac{\alpha}{1-(1-\alpha)a},\qquad
M>\frac{1-\alpha a}{1-\alpha}.
$$

## Global one-dimensional square

Write $Bf(x)=\tfrac12\int_{\mathbb R}e^{-|y-x|}f(y)\,dy$, $u=v-v''$, and

$$
\mathcal Q_\alpha=(1-\alpha)B(u^2)+\frac\alpha2[v^2+B(v^2)]
+\frac\alpha2(v')^2+\frac{3\alpha}2B[(v')^2]+\alpha B[(v'')^2].
$$

The exact pointwise identity is

$$
\mathcal Q_\alpha(x)=Kv(x)^2+(S+\alpha/2)v'(x)^2
+B[(v''+S\operatorname{sgn}(\cdot-x)v'+Pv)^2](x)
+c_1B[(v')^2](x)+c_0B[v^2](x).
$$

For a full proof, expand $u=v-v''$ and use
$B(vv'')=[B(v^2)-v(x)^2]/2-B[(v')^2]$ to obtain

$$
\mathcal Q_\alpha=(1-\alpha/2)v(x)^2+(\alpha/2)v'(x)^2
+B[(v'')^2]+(2-\alpha/2)B[(v')^2]+(\alpha/2)B[v^2].
$$

For the outward restrictions $f_\pm(s)=v(x\pm s)$, integration by parts on each halfline gives

$$
\begin{aligned}
\int_0^\infty e^{-s}(f''+Sf'+Pf)^2\,ds
={}&\int_0^\infty e^{-s}\{(f'')^2+(S^2+S-2P)(f')^2
+P(P+S+1)f^2\}\,ds\\
&-Sf'(0)^2-2Pf(0)f'(0)-P(1+S)f(0)^2.
\end{aligned}
$$

Averaging the two formulas cancels the mixed boundary terms, since $f_+'(0)=-f_-'(0)=v'(x)$. The derivative boundary terms give $Sv'(x)^2$ with positive sign. The exponential weight removes the boundaries at infinity for bounded derivatives; compact cutoffs give the same formula by dominated convergence. In the PDE class, the calculation applies at positive times with the regularity already used to obtain the signal evolution. The identity yields $\mathcal Q_\alpha\ge Kv^2$ at every point.

The signal equation is $v_t=v_{xx}+\lambda v-\lambda\mathcal Q_\alpha$. Scalar logistic comparison gives the eventual strict box $a\le u\le M$, $a\le v\le V$. The signal upper capacity is $1/K$; the density lower and upper capacities are $[1-\alpha/K]/(1-\alpha)$ and $[1-\alpha a]/(1-\alpha)$. All strict margins above are required.

For $0<\alpha_{\rm actual}\le\alpha$, put $\theta=\alpha_{\rm actual}/\alpha$. The exact affine identity
$\mathcal Q_{\theta\alpha}=\theta\mathcal Q_\alpha+(1-\theta)B(u^2)$, together with $B(u^2)\ge v^2$, preserves the square bound and comparison box.

## Entropy polynomial obligations

Let $q=s-1$, $z=t-1$, and $D=\texttt{denominator}$. The vectors are Legendre coefficients with the fixed interpretations

$$
\begin{aligned}
h_-(1+q)&=q^2\sum_j(\texttt{lo}_j/D)L_j(-2q/(1-a)-1),\\
h_+(1+q)&=q^2\sum_j(\texttt{hi}_j/D)L_j(2q/(M-1)-1),\\
G(1+z)&=z\sum_j(\texttt{G}_j/D)L_j(2(1+z-a)/(V-a)-1).
\end{aligned}
$$

Both density pieces satisfy $h(1)=h'(1)=0$ and $h''(1)=1$; the signal satisfies $G(1)=0$. Exact Bernstein certificates establish both convexity margins $h''\ge h_{\rm convexity}>0$, signal monotonicity $G'\ge G_{\rm derivative}>0$, and

$$
R(s)-[\alpha H(s)+G(t)](s-t)\ge\delta[(s-1)^2+(t-1)^2]
$$

on the whole box, where $H=sh'-h$ and $R=s(s-1)h'$. There are eight joint checks: two density sides, two signal sides, and two triangles per subrectangle. The equilibrium zero is checked to have order at least two before exact division by the radial square. Together with two density convexity checks and one signal monotonicity check, acceptance requires eleven continuous-domain checks.

For smaller alpha, scale $G$ by $\theta$. The exact decomposition is

$$
R-[\theta\alpha H+\theta G](s-t)
=(1-\theta)R+\theta\{R-[\alpha H+G](s-t)\}.
$$

The convexity and normalization imply $R\ge0$, so the joint margin becomes $\theta\delta>0$.

## Reports and provenance

The analytic conclusion is: for some $C,\omega>0$,

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}
\le C e^{-\omega t},\qquad t\ge1.
$$

The constants may depend on the parameters and datum. The positive joint margin
and uniform convexity give exponential weighted entropy decay uniformly over
translation centers. Uniform regularity converts that estimate to density
convergence in the uniform norm, and the one-dimensional Bessel resolvent gives
the signal estimate. The weighted argument is recorded in the
[source proof](../theory/refined_stabilization.tex) and the
[AI analytic review](reviews/signal-square-1d-20261015.md).

Run `python -m checker_1d [certificate-directory ...] --output report.json`. With no explicit directory, the checker uses `certificates-1d/*`. The program recomputes all expressions and covers from coefficient data. Historical subdivision files are inspected as data and compared with the recomputed cover. Reports bind the coefficient bytes, all own Python sources, the imported shared Python sources, and this contract with SHA-256 hashes. Reports carry `contract_id: ks-joint-entropy-1d-v1`, `dimension_bound: "1"`, and the separate `pde_reviewed: false` field.
