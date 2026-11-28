# Radial signal and piecewise joint entropy contract for dimensions 6 and 8

Contract ID `ks-joint-entropy-even-radial-d6-d8-v1`.

The schema and entropy acceptance follow the
[contract for radial dimensions 2 and 4](contract-even-radial.md).

## Model and conditional claim

Consider the normalized logistic Keller-Segel system on $\mathbb R^d$,

$$
u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u),
\qquad v=Bu,\qquad B=(I-\Delta)^{-1}.
$$

Assume $\lambda>0$ and a global bounded classical solution with initial
density $u_0\in BUC(\mathbb R^d)$ and $\inf u_0>0$. The general-data class
allows $u_0-1$ without global spatial integrability. A witness at
$\alpha_{\max}=\texttt{alpha}<1$ covers $0<\alpha\le\alpha_{\max}$ within its
dimension range, conditional on separate PDE review. The label
`dimension_bound` is either `"6"` for $1\le d\le6$ or `"8"` for $1\le d\le8$.
The claim is that there exist $C,\omega>0$, depending on the dimension,
parameters and datum, such that

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}\le Ce^{-\omega t}
\qquad(t\ge1).
$$

Below, $\alpha$ denotes the witness endpoint and $\alpha'$ denotes an actual
parameter at or below that endpoint.

## Strict input schema

The exact keys of `coefficients.json` are `contract_id`, `dimension_bound`,
`alpha`, `a`, `V`, `M`, `signal_K`, `radial_calibration`,
`potential_coefficient`, `delta`, `h_convexity`, `modified_G_derivative`,
`denominator`, `h_knots`, `h_curvatures`, `signal_knots` and
`modified_G_derivatives`. The contract ID and dimension labels are strings.
Scalar coefficients and knots are canonical reduced rational strings.
The common denominator is a positive JSON integer. Each input integer and
each integer component of a rational string has at most 120 decimal digits.
The shared JSON reader requires unique keys, rejects floating-point and
nonfinite values, and bounds each file by 8 MiB.

Write $K=\texttt{signal_K}$, $c=\texttt{potential_coefficient}$,
$h_0=\texttt{h_convexity}$ and $m_0=\texttt{modified_G_derivative}$. Require

$$
0<\alpha<1,\qquad 0<a<1<\min(V,M),\qquad
\alpha<K<1,\qquad c\ge0,\qquad \delta,h_0,m_0>0.
$$

Density knots increase strictly from $a$ to $M$ and signal knots from $a$ to
$V$. Each list contains $1$. The listed length bounds are 2 to 33 for density
and 2 to 21 for signal, with the interior knot $1$ forcing at least three
entries. There is one coefficient row per consecutive interval. Each row
contains 1 to 17 JSON integers in ascending Legendre degree.

The calibration object has precisely `kind`, `beta`, `g`, `s`,
`steps_per_unit` and `tail_start`. The kind is
`"even-jensen-polynomial"` and $1/2<\beta\le12$ is a canonical rational.
Each of `g` and `s` contains 1 to 25 canonical rational strings. They are the
coefficients of $g_0$ and $s_0$ in ascending monomial degree, with $g_0(0)=1$.
The integer $N=\texttt{steps_per_unit}$ is a power of two with
$32\le N\le32768$. The integer $T=\texttt{tail_start}$ satisfies
$4\le T\le32$ and $NT\le524288$.

## Radial signal identity

The signal equation is $v_t=\Delta v+\lambda v-\lambda\mathcal Q_\alpha$, where

$$
\mathcal Q_\alpha=(1-\alpha)B(u^2)
+\frac{\alpha}{2}\bigl[v^2+B(v^2)+|\nabla v|^2\bigr]
+\frac{3\alpha}{2}B|\nabla v|^2+\alpha B|D^2v|^2.
$$

Since $u=v-\Delta v$, differentiation yields
$B(u^2)=v^2+2B|\nabla v|^2+B(\Delta v)^2$. With
$A=2-\alpha/2$ and $C=\alpha/2$, the quadratic reduces to

$$
\mathcal Q_\alpha=(1-\alpha/2)v^2+\frac{\alpha}{2}|\nabla v|^2
+B\bigl[(1-\alpha)(\Delta v)^2+\alpha|D^2v|^2+A|\nabla v|^2+Cv^2\bigr].
$$

Use $D\in\{6,8\}$ for the dimension label. At a fixed spatial point $x$,
rotation average $v(x+\cdot)$ to obtain $f(r)$ with $f(0)=v(x)$ and
$f'(0)=0$. Squared norms are convex under the rotation average. For the
Bessel resolvent kernel $K_D$, set $w_D=|S^{D-1}|r^{D-1}K_D$ and
$L_D=-K_D'/K_D$. The radial Hessian has squared norm
$(f'')^2+(D-1)(f'/r)^2$. Integrate the mixed term from the radial
Laplacian using $w_D'/w_D=(D-1)/r-L_D$. The resulting bound is

$$
\begin{aligned}
\mathcal Q_\alpha(x)&\ge(1-\alpha/2)v(x)^2+E_D[f],\\
E_D[f]&=\int_0^\infty w_D\bigl[(f'')^2+D_D(f')^2+Cf^2\bigr]\,dr,\\
D_D(r)&=A+\frac{D-1}{r^2}+(1-\alpha)\frac{(D-1)L_D(r)}r.
\end{aligned}
$$

Here $\mathrm K_\nu$ denotes the modified Bessel function of the second
kind. The weights and logarithmic slopes are

$$
w_6(r)=\frac{r^3\mathrm K_2(r)}8,\qquad
w_8(r)=\frac{r^4\mathrm K_3(r)}{48},\qquad
L_D(r)=\frac{\mathrm K_{D/2}(r)}{\mathrm K_{D/2-1}(r)} .
$$

The mixed-term boundary is proportional to $w_D(f')^2/r$. It vanishes at
zero since $f'=O(r)$ and $w_D(r)\sim r/(D-2)$. The exponential decay of the
kernel and bounded positive-time derivatives handle the boundary at infinity.

## Riccati and Jensen bounds

The kernel equation gives $L_D'=L_D^2-(D-1)L_D/r-1$. Set

$$
\ell_6=1+\frac{5}{2r}+\frac{15}{8r(r+3/2)},\qquad
\ell_8=1+\frac{7}{2r}+\frac{35}{8r(r+9/4)}.
$$

The verifier recomputes the residuals $\ell_D'-\ell_D^2+(D-1)\ell_D/r+1$.
Their respective formulas are

$$
\frac{15(8r+9)}{16r^2(2r+3)^2},\qquad
\frac{35(5r+7)}{r^2(4r+9)^2}.
$$

Write $E=L_D-\ell_D$, $b=L_D+\ell_D-(D-1)/r$, and let $\mathcal R_D$ be the
positive residual. Then $E'=bE-\mathcal R_D$. Since $L_D\to1$ and
$\ell_D\to1$, we have $b\to2$ and $E$ is bounded at infinity. Integrating
backwards gives, for $r>0$,

$$
E(r)=\int_r^\infty e^{-\int_r^t b(s)\,ds}\mathcal R_D(t)\,dt\ge0.
$$

Define

$$
D_{D,*}(r)=A+\frac{D-1}{r^2}+(1-\alpha)\frac{(D-1)\ell_D(r)}r.
$$

The verifier checks by exact coefficient signs that $\ell_D>0$,
$-\ell_D'>0$, and $(r\ell_D)'>0$, using the identities

$$
(r\ell_6)'=\frac{8r^2+24r+3}{2(2r+3)^2},\qquad
(r\ell_8)'=\frac{16r^2+72r+11}{(4r+9)^2}.
$$

In particular, $D_D\ge D_{D,*}\ge A$, and $D_{D,*}$ strictly decreases.

The integral representations used for the radial weights are

$$
\begin{aligned}
e^r\mathrm K_0(r)&=2\int_0^\infty \frac{e^{-2z^2}}{\sqrt{r+z^2}}\,dz,\\
e^r\mathrm K_1(r)&=2\int_0^\infty e^{-2z^2}
\left(\frac1{\sqrt{r+z^2}}+\frac1{2(r+z^2)^{3/2}}\right)\,dz .
\end{aligned}
$$

For the first formula substitute $\cosh t=1+2z^2/r$ in the integral for
$\mathrm K_0$. The same substitution for $\mathrm K_1$ adds the factor
$1+2z^2/r$. Integration by parts in the extra term yields the second
formula. The functions $y\mapsto e^{-2y}(r+y)^{-p}$ are convex for
$p=1/2,3/2$, as follows by differentiation. Apply Jensen on each of the
96 intervals $[j/32,(j+1)/32]$ to the variable $y=z^2$. Its panel mean is
$y_j=(3j^2+3j+1)/3072$. For $T_k(x)=\sum_{i=0}^k x^i/i!$ set

$$
b_j=\frac{\lfloor 10^{24} T_{79}(-2y_j)/16\rfloor}{10^{24}}.
$$

The odd Taylor degree gives a lower bound for $e^{-2y_j}$. The checker
requires every $b_j>0$ and $y_j<9$. Dropping the positive integral beyond
the last panel gives $e^r\mathrm K_0(r)\ge A_2(r)$ and
$e^r\mathrm K_1(r)\ge A_4(r)$, where

$$
A_2(r)=\sum_j\frac{b_j}{\sqrt{r+y_j}},\qquad
A_4(r)=\sum_j b_j\left(\frac1{\sqrt{r+y_j}}+\frac1{2(r+y_j)^{3/2}}\right).
$$

Both sums strictly decrease. For $r>0$, the verifier strengthens $A_4$ to
$\widehat A_4(r)=\max\{A_4(r),1/r\}$, which also decreases. Substituting
$y=\sinh t$ in the integral for $\mathrm K_1$ gives

$$
e^r\mathrm K_1(r)=\int_0^\infty e^{-r(\sqrt{1+y^2}-1)}\,dy
>\int_0^\infty e^{-ry}\,dy=\frac1r.
$$

Indeed, $(1+y)^2-(1+y^2)=2y>0$ for $y>0$, so $\sqrt{1+y^2}-1<y$.

## Positive Bessel recurrences and finite cells

The verifier checks the following identities symbolically by expanding
$\mathrm K_2=\mathrm K_0+2\mathrm K_1/r$ and
$\mathrm K_3=\mathrm K_1+4\mathrm K_2/r$.

$$
\begin{aligned}
w_6(r)&=\frac{r^2e^{-r}}8
    \bigl(r e^r\mathrm K_0(r)+2e^r\mathrm K_1(r)\bigr),\\
w_8(r)&=\frac{r^2e^{-r}}{48}
    \bigl(4r e^r\mathrm K_0(r)+(r^2+8)e^r\mathrm K_1(r)\bigr).
\end{aligned}
$$

Define $W_D(r)=e^{-r}r^2/w_D(r)$ for $r>0$ and extend by $W_D(0)=0$.
On cell $[r_L,r_R]=[(i-1)/N,i/N]$, for $1\le i\le NT$, the polynomial
factors are nonnegative and nondecreasing. Evaluate those factors at the
left endpoint $r_L$ and the decreasing lower bounds $A_2,\widehat A_4$ at
the right endpoint $r_R$. This gives

$$
W_6(r)\le\frac{8}{r_L A_2(r_R)+2\widehat A_4(r_R)},\qquad
W_8(r)\le\frac{48}{4r_L A_2(r_R)+(r_L^2+8)\widehat A_4(r_R)} .
$$

Equivalently, multiplying these bounds by $e^{r_R}$ bounds $r^2/w_D(r)$
on the cell. The integration below uses $W_D$, keeping the exponential
factor $e^r$ combined with $e^{-2\beta r}$.

## Dual point evaluation and outward integration

Define $\mathcal D_\beta=\partial_r-\beta$. Enforce
$s_0(0)=2(g_0'(0)-\beta)$ and divide exactly to obtain the polynomial $q_0$
from

$$
r q_0=\mathcal D_\beta(rs_0)-\mathcal D_\beta^2(rg_0).
$$

The three weighted dual functions are
$w_D\mathfrak g=re^{-\beta r}g_0$,
$w_D\mathfrak s=re^{-\beta r}s_0$ and
$w_D\mathfrak q=re^{-\beta r}q_0$. The first has value zero and derivative
one at zero. The second has value zero there. The exponential removes
all infinity terms. Two integrations by parts for the $\mathfrak g$ term
and one for the $\mathfrak s$ term give

$$
f(0)=\int_0^\infty w_D(\mathfrak g f''+\mathfrak s f'+\mathfrak q f)\,dr .
$$

Cauchy-Schwarz gives $f(0)^2\le J_D E_D[f]$, where the squared dual norm
$J_D=\int_0^\infty w_D(\mathfrak g^2+\mathfrak s^2/D_D+\mathfrak q^2/C)\,dr$
is bounded above, with $\gamma=2\beta-1>0$, by

$$
\int_0^\infty e^{-\gamma r} W_D(r)
\left[g_0(r)^2+\frac{s_0(r)^2}{D_{D,*}(r)}+\frac{q_0(r)^2}{C}\right]\,dr .
$$

Let $h=1/N$. On each cell $[r_L,r_R]$, use
$1/D_{D,*}(r_R)$ as the upper bound for the reciprocal denominator.
This endpoint is positive even on the first cell. For each polynomial
shifted to $p(r_L+t)=\sum_k a_k t^k$, use the absolute bound
$\max(|L|,|U|)$ with

$$
L=a_0+\sum_{k\ge1}\min(a_k,0)h^k,\qquad
U=a_0+\sum_{k\ge1}\max(a_k,0)h^k .
$$

The implementation uses the equivalent variable $Nt\in[0,1]$ and shifts
integer numerators by nested Horner steps over a common exact denominator.

To enclose the Jensen sums at the right endpoint, for each
$r_R+y_j=n/d$ take the integer
$u=\operatorname{isqrt}(\lfloor S_{\rm root}^2 n/d\rfloor)+1$ with
$S_{\rm root}=2^{26}$. This gives a strict upper bound
$u/S_{\rm root}>\sqrt{r_R+y_j}$. Substitution and downward rounding of
each panel term to denominator $10^{24}$ give lower bounds on $A_2,A_4$.
In the sum for $A_4$, round the entire panel contribution once. Take the
maximum of the resulting $A_4$ units and $\lfloor N\,10^{24}/i\rfloor$ to
bound $\widehat A_4(r_R)$ from below. Both lower bounds must be positive.

The exponential integrates on each cell to at most
$e^{-\gamma r_L}h[1-\gamma h/2+(\gamma h)^2/6]$. This follows from
$e^{-z}<1-z+z^2/2$ for $z>0$, since the difference and its derivative
vanish at zero and its second derivative is $1-e^{-z}>0$.
Use $S=10^{60}$ and $P=\lceil S/T_{16}(\gamma h)\rceil$, with
$T_{16}(\gamma h)\le e^{\gamma h}$ from the positive exponential series. Require
$T_{16}(\gamma h)>0$ and $0<P<S$ so the fixed-point step decreases at unit
weight. The recurrence $U_0=S$, $U_{i+1}=\lceil U_iP/S\rceil$ ensures
$U_i/S\ge e^{-\gamma i/N}$. Each recurrence rounding adds at most $1/S$.
The polynomial energy bounds and cell contributions are rounded upward
to fixed denominator $S$.

For $t=r-T\ge0$, use the absolute coefficients of the shifted polynomials
as nonnegative majorants and use $D_{D,*}\ge A$. Set $b_*=\sum_j b_j$.
Since $(r+3)^2-(r+y_j)=r^2+5r+9-y_j>0$ for $r\ge0$,
$\widehat A_4(r)\ge A_4(r)\ge A_2(r)\ge b_* /(r+3)$ for $r>0$.
In each recurrence, bound the polynomial factors below by their values at
$T$. The resulting tail bounds are

$$
W_6(T+t)\le\frac{8(T+3+t)}{(T+2)b_*},\qquad
W_8(T+t)\le\frac{48(T+3+t)}{(T^2+4T+8)b_*}.
$$

Integrate the resulting polynomial using the exact moments
$e^{-\gamma T}k!/\gamma^{k+1}$ with $e^{-\gamma T}\le U_{NT}/S$.
Round the tail upward to denominator $S$ and add it to the cell sum.
Require the resulting rational $J^+>0$ and

$$
K<K_{\rm cert}:=1-\alpha/2+1/J^+.
$$

## Comparison rectangle and smaller parameters

The signal bound is $\mathcal Q_\alpha\ge Kv^2$. Constant extension in
the extra coordinates preserves the equations, derivative norms and
resolvent by heat-kernel marginalization, so the estimate holds in every
lower dimension. For $\alpha'=\theta\alpha$, $0<\theta\le1$, the identity

$$
\mathcal Q_{\theta\alpha}=\theta\mathcal Q_\alpha+(1-\theta)B(u^2)
$$

and $B(u^2)\ge v^2$ give the same lower bound since $K<1$. Require

$$
K>1/V,\qquad K>\frac{\alpha}{1-(1-\alpha)a},\qquad
M>\frac{1-\alpha a}{1-\alpha}.
$$

Signal logistic comparison gives eventual $v\le\bar V$ for any
$1/K<\bar V<\min\{V,[1-(1-\alpha)a]/\alpha\}$. In the density equation the
reaction is $\lambda u[1-\alpha' v-(1-\alpha')u]$. Its lower carrying
capacity at $v=\bar V$ is above $a$, and its upper carrying capacity at
$v=a$ is below $M$. These strict bounds persist as $\alpha'$ decreases.
A positive starting density floor follows from the bounded coefficients
and $\inf u_0>0$. Scalar comparisons and positivity of $B$ then yield
the eventual rectangle $[a,M]\times[a,V]$.

## Piecewise entropy and the universal potential criterion

On each density interval $[l,u_*]$, the coefficient row $(d_j)$ defines

$$
h''(s)=\frac1{\texttt{denominator}}\sum_j d_j L_j\left(
2\frac{s-l}{u_*-l}-1\right),
$$

where $L_j$ is the Legendre polynomial with $L_j(1)=1$. Integrate from
$h(1)=h'(1)=0$ outward and continue $h$ and $h'$ across every knot. Require
$h''(1^-)+h''(1^+)=2$ and $h''\ge h_0$ on each closed segment. The signal
rows define $m$ by the same Legendre convention. The verifier reconstructs
the continuous multiplier

$$
G(r)=c\alpha M(r-1)+\int_1^r m(t)\,dt
$$

and checks $G(1)=0$ and $G'-c\alpha M=m\ge m_0$ on all segments.
The multidimensional gradient bound uses the $F\equiv0$ case of the
[positive-potential criterion](../theory/dimension-dependent-potential-criterion.md).
The potential contributes $c\alpha\lambda\int u|\nabla v|^2$, and testing the
signal elliptic equation with $G(v)$ supplies the matching dissipation
with coefficient $G'(v)-c\alpha u\ge m_0$.

Put $H(s)=sh'(s)-h(s)$, $R(s)=s(s-1)h'(s)$ and
$\mathcal J=R(s)-[\alpha H(s)+G(r)](s-r)+c s(s-1)(r-1)$. Require

$$
\mathcal J\ge\delta[(s-1)^2+(r-1)^2]\qquad
\text{on }[a,M]\times[a,V].
$$

All segment products receive exact checks. The four products adjoining
$(1,1)$ each use two maps, with signed endpoint displacements $Q,Z$,

$$
(s-1,r-1)=(Q\rho,Z\rho\tau)\quad\text{or}\quad
(s-1,r-1)=(Q\rho\tau,Z\rho),\qquad 0\le\rho,\tau\le1.
$$

The verifier checks order at least two at equilibrium, then divides each
transformed residual exactly by $\rho^2$. Its value at $\rho=0$ retains
the directional quadratic form. The other segment products use affine
square maps. For $J$ density and $L$ signal intervals there are
$J+L+JL+4$ Bernstein checks, including the segment shape checks. Both
children of each unresolved box are generated, up to depth 55 and 10,000
visited nodes per check. Every completed leaf has a nonnegative exact
lower bound.

At smaller $\alpha'=\theta\alpha$, use $c'=\theta c$ and $G_{\alpha'}=\theta G$.
The exact identities are

$$
\mathcal J_{\alpha'}=(1-\theta)R+\theta\mathcal J,\qquad
\frac{dG_{\alpha'}}{dr}-c'\alpha'M=\theta m+\theta(1-\theta)c\alpha M .
$$

Convexity gives $R\ge0$. Both strict margins are preserved with factors
$\theta\delta$ and $\theta m_0$.

## Analytic bridge and receipts

Finite polynomial pieces and the continuity checks give $h\in C^{1,1}$
and Lipschitz $G$. The level sets at knots have vanishing spatial gradient
almost everywhere, so the piecewise derivative formulas suffice in the
weak chain rules. With $q=u-1$, $z=Bq$, use translated weights
$\phi_y=e^{-\varepsilon\sqrt{1+|x-y|^2}}$ and the positive localized energy

$$
\mathcal E_y=\int\phi_y h(u)+\frac c2\int\phi_y qz.
$$

The weighted elliptic identity gives positivity of the potential for
small $\varepsilon$. The curvature bound gives quadratic coercivity.
Whole-space comparison, weighted commutator control and absorption by the
strict margins, positive-time regularity, and the passage from weighted
decay to uniform decay are analytic review obligations.

Run `python -m checker_even_radial_d6_d8 [directories ...] --output report.json`.
The default directory family is `certificates-even-radial-d6-d8/*`. The receipt
binds the coefficient bytes, the six verifier sources, the three shared
checker sources, and this contract by SHA-256. Every cover is regenerated
internally. An optional `subdivision.json` must match the regenerated data
in values, JSON types, and the order of checks and leaves. A successful
receipt sets `"status": "algebra-certified"` and `"pde_reviewed": false`.
