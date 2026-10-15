# AI analytic review of the one-dimensional 0.9 witness

Reviewer: Codex AI subagent, sharing the mathematical sources and collaborating
with the proposing AI agent. The resolvent identity and integration by parts
were derived separately; the coefficient inequalities were reconstructed using
an independent Python `Fraction` implementation. External PDE review is pending.

The accepted parameters are

$$
 \alpha_0=\frac9{10},\quad a=\frac{603}{1000},\quad
 V=\frac{10441}{10000},\quad M=\frac{2287}{500},\quad
 S=\frac{9867}{10000},\quad P=\frac{821}{4000}.
$$

The new contract's all-point resolvent square gives
$$
 \mathcal Q_{\alpha_0}(x)=K v(x)^2+(S+\alpha_0/2)v'(x)^2
 +B[(v''+S\operatorname{sgn}(\cdot-x)v'+Pv)^2](x)
 +c_1B(v'^2)(x)+c_0B(v^2)(x),
$$
with exact constants
$$
 K=\frac{38310807}{40000000},\qquad
 c_1=\frac{22311}{100000000},\qquad
 c_0=\frac{8181}{80000000}.
$$

Its derivation is the half-line integration formula in
[the signal-square review](signal-square-1d-20261015.md): the outward derivatives at the center have
opposite signs, so the mixed boundary terms cancel. The derivative-square
boundary terms have positive sign. The kernel's exponential weight removes
the boundaries at infinity. The center-dependent sign function occurs inside
the positive square integral; the argument uses its value pointwise in the
center. These calculations apply to bounded positive-time classical solutions
with the existing uniform derivative bounds.

The strict comparison margins are
$$
\begin{aligned}
 K-\alpha_0&=\frac{2310807}{40000000},\\
 K-V^{-1}&=\frac{3135887}{417640000000},\\
 K-\frac{\alpha_0}{1-(1-\alpha_0)a}
 &=\frac{6653379}{375880000000},\\
 M-\frac{1-\alpha_0a}{1-\alpha_0}&=\frac1{1000}.
\end{aligned}
$$

The signal evolution, the global pointwise square, and constant logistic
comparisons therefore provide a finite eventual entry into
$[a,M]\times[a,V]$. For smaller coefficients,
$\mathcal Q_{\theta\alpha_0}=\theta\mathcal Q_{\alpha_0}
+(1-\theta)B(u^2)\ge K v^2$, with
$\theta=\alpha/\alpha_0\in(0,1]$. The density lower capacity decreases
with $\alpha$, and its upper capacity increases, so the same rectangle
holds throughout this interval.

The candidate's two density entropy branches match to second order at one,
with $h(1)=h'(1)=0$, $h''(1)=1$; $G(1)=0$. Independent exact
Legendre reconstruction and Bernstein checks establish
$$
 h''\ge10^{-6},\qquad G'\ge10^{-6},\qquad
 R(s)-[\alpha_0H(s)+G(t)](s-t)
 \ge10^{-5}[(s-1)^2+(t-1)^2].
$$
All 11 checks pass on 119 closed subrectangles with maximum depth 10. Every
reported rational minimum was recomputed and agrees exactly. Each polynomial
cover has disjoint interiors, lies in the unit square and has total area one.
The equilibrium second-order vanishing is checked before radial division.

Scale the multiplier to $G_\alpha=\theta G$. The exact entropy identity
gives joint dissipation margin $\theta10^{-5}>0$ and signal derivative
margin $\theta10^{-6}>0$, because convexity implies $R\ge0$. Uniform
convexity gives two-sided quadratic comparison for $h$. Exponentially
localized integration by parts, with the spatial weight chosen sufficiently
small for each $\alpha,\lambda>0$, supplies entropy decay uniformly over
translations. Uniform positive-time Hölder regularity then gives uniform
density decay; the Bessel kernel and its gradient give signal decay.

Thus the proof closes on $\mathbb R$ for every $\lambda>0$,
$0<\alpha\le9/10$, and every global bounded classical solution with
$u_0\in BUC(\mathbb R)$ and $\inf u_0>0$:
$$
 \|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}
 \le C e^{-\omega t}\qquad(t\ge1).
$$
The physical-variable condition is $\mu\ge10\chi/9$. The constants may
depend on the parameters and datum.

The new module strictly accepts dimension `"1"`, positive rational $S,P$,
nonnegative square remainders and strictly positive comparison margins. It
reconstructs the entire entropy recipe and continuous-domain covers. The
coefficient receipt binds its own Python files, the three shared input and
Bernstein source files, and the separate contract. The independently checked
hashes agree with the published receipt. The machine-readable review is
[the independent receipt review](../../verification/one-dimensional-20261015/one-d-090-review.json).
