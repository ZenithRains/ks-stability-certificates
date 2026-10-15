# Radial-kernel joint entropy contract

Contract ID: `ks-joint-entropy-radial-v1`.

## Model, dimensions and conclusion

The normalized logistic Keller–Segel system is

$$
u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u),
\qquad v=(I-\Delta)^{-1}u=:Bu
$$

on $\mathbb R^d$. Parameters satisfy $\lambda>0$ and $0<\alpha<1$. The solution is global, bounded and classical; $u_0\in BUC(\mathbb R^d)$ and $\inf u_0>0$. The two dimension bounds are the strings `"3"` and `"4"`, covering every integer $1\le d\le3$ and $1\le d\le4$, respectively. The analytic conclusion is exponential stabilization:

$$\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}\le Ce^{-\omega t},\qquad t\ge1.$$

The constants depend on parameters and datum. The proof uses an eventual comparison rectangle, joint entropy dissipation, and translated weighted entropy decay. The arithmetic and PDE review statuses are recorded separately.

## Strict data schema

The coefficient object has precisely these fields:

`alpha`, `a`, `V`, `M`, `lo`, `hi`, `G`, `denominator`, `delta`, `h_convexity`, `G_derivative`, `dimension_bound`, `signal_K`, `radial_calibration`.

The scalar fields are reduced canonical rational strings with at most 120 digits per integer. The positive integer `denominator` and integer arrays `lo`, `hi`, `G` have the shared bounds: 120 digits per integer and 1–65 entries per array. Require $0<\alpha<1$, $0<a<1<V,M$, positive margins and $\alpha<K<1$, where $K=\texttt{signal_K}$. JSON objects have unique keys; JSON numbers use integer syntax.

For dimension bound `"3"`, the calibration has precisely `kind`, `beta`, `b`, with `kind: "d3-polynomial"`. The rational vector `b` has 1–17 entries in ascending monomial degree. For dimension bound `"4"`, it has precisely `kind`, `beta`, `b`, `c`, `steps_per_unit`, `tail_start`, with `kind: "d4-quadratic"`. Here `b` and `c` are rational strings in $[-100,0)$; `steps_per_unit` is an integer power of two from 32 to 32768; `tail_start` is an integer from 4 to 32; their product is at most 524288. Both calibrations require $1/2<\beta\le4$.

The shared JSON reader caps each input file at 8 MiB. Exact Bernstein coverage has a maximum depth of 55 and 10000 visited nodes per polynomial. Acceptance requires all checks to finish within these bounds.

## Radial signal energy

Put $A=2-\alpha/2$, $C=\alpha/2$. The signal equation is

$$v_t=\Delta v+\lambda v-\lambda\mathcal Q_\alpha,$$

$$\mathcal Q_\alpha=(1-\alpha)B(u^2)+\frac\alpha2\{v^2+B(v^2)\}
+\frac\alpha2|\nabla v|^2+\frac{3\alpha}2B|\nabla v|^2+\alpha B|D^2v|^2.$$

Since $u=v-\Delta v$, product differentiation gives

$$B(u^2)=v^2+2B|\nabla v|^2+B(\Delta v)^2.$$

Consequently

$$\mathcal Q_\alpha=(1-\alpha/2)v^2+(\alpha/2)|\nabla v|^2+
B\{(1-\alpha)(\Delta v)^2+\alpha|D^2v|^2+A|\nabla v|^2+C v^2\}.$$

Fix a point $x$ and average $v(x+\cdot)$ through rotations, obtaining $f(r)$ with $f(0)=v(x)$ and $f'(0)=0$. Jensen's inequality decreases each quadratic term under rotation averaging. Let $K_d$ be the Bessel resolvent kernel,

$$w_d(r)=|S^{d-1}|r^{d-1}K_d(r),\qquad h_d=-K_d'/K_d.$$

Radial Hessian decomposition and one integration by parts give

$$\mathcal Q_\alpha(x)\ge(1-\alpha/2)v(x)^2+E_d[f],$$

$$E_d[f]=\int_0^\infty w_d\{(f'')^2+D_d(f')^2+C f^2\}\,dr,
\quad D_d=A+\frac{d-1}{r^2}+(1-\alpha)\frac{(d-1)h_d}{r}.$$

The integrated cross-term boundary is $(d-1)(1-\alpha)w_d(f')^2/r$. It tends to zero at the origin because $f'=O(r)$ and $w_d\sim r/(d-2)$ in dimensions three and four. Exponential kernel decay handles infinity. The positive-time regularity of the solution justifies bounded derivatives; compact radial cutoffs give the same identities by passage to the limit.

## Dual calibration identity

For $p(r)=r e^{-\beta r}$ and a polynomial $s_0$, define

$$w_dg=p,\qquad w_ds=p s_0,\qquad
w_dq=(w_ds)'-(w_dg)''.$$

Require $s_0(0)=-2\beta$. Then $q$ is bounded at zero, as are $g,s$; the weight asymptotic is linear. Integration by parts gives

$$f(0)=\int_0^\infty w_d(gf''+sf'+qf)\,dr.$$

The zero boundary contributes $f(0)$ through $p'(0)=1$, $p(0)=0$, $(p s_0)(0)=0$. The factors $e^{-\beta r}$ remove the infinity boundaries. Weighted Cauchy–Schwarz yields

$$E_d[f]\ge\frac{f(0)^2}{J_d},\qquad
J_d=\int_0^\infty w_d\{g^2+s^2/D_d+q^2/C\}\,dr.$$

### Dimension three: exact moments

Here $w_3=r e^{-r}$ and

$$D_3=A+\frac{B_3}{r}+\frac{E_3}{r^2},\qquad
B_3=2(1-\alpha),\quad E_3=4-2\alpha.$$

Interpret the rational vector as $b(r)=\sum b_jr^j$ and put

$$s_0(r)=(E_3+B_3r+Ar^2)b(r),\quad
q_0=s_0'+s_0/r-\beta s_0-\beta^2+2\beta/r.$$

Acceptance requires $E_3b_0=-2\beta$, making $q_0$ a polynomial. With $\gamma=2\beta-1>0$,

$$J_3=\int_0^\infty r e^{-\gamma r}
\{1+r^2(E_3+B_3r+Ar^2)b(r)^2+q_0(r)^2/C\}\,dr.$$

Every term is computed exactly from

$$\int_0^\infty r^{j+1}e^{-\gamma r}\,dr=(j+1)!/\gamma^{j+2}.$$

Require $J_3>0$ and $K<1-\alpha/2+1/J_3$.

### Dimension four: fixed elementary kernel bounds

Write $\mathrm K_\nu$ for the modified Bessel function. Then $w_4=r^2\mathrm K_1/2$. Define

$$R(r)=\frac{31}{20}r+\frac{93}{80}-\frac{13/80}{1+169r/100},
\qquad U(r)=e^{-r}\sqrt{R(r)}/r.$$

For $L=\partial_r^2+r^{-1}\partial_r-(1+r^{-2})$, exact differentiation gives

$$\frac{LU}{U}=\frac{N(r)}{r(169r+100)^2(20956r^2+28117r+8000)^2},$$

$$\begin{aligned}
N(r)={}&(890000r^2+110000r-235000)^2+3488447043r^4\\
&+150653498300r^3+25139247850r^2+788132500r+895000000.
\end{aligned}$$

All remainder coefficients are positive. At zero, $\mathrm K_1-U\to1403/16000>0$. At infinity, their leading amplitudes are $\sqrt{\pi/2}$ and $\sqrt{31/20}$; $\pi>31/10$ makes the difference positive. The scalar maximum principle on compact annuli, followed by passage to the endpoints, gives

$$w_4(r)\ge\tfrac12r e^{-r}\sqrt{R(r)}.$$

The logarithmic derivative satisfies $h_4'=h_4^2-3h_4/r-1$. Set $\ell=1+3/(2r)$. At a zero of $h_4-\ell$, its derivative equals $-3/(4r^2)<0$, while $h_4-\ell\sim3/(8r^2)>0$ at infinity. The zero-crossing argument proves $h_4\ge\ell$, and hence

$$D_4\ge D_*=A+\frac{3(1-\alpha)}r+\frac{3+(9/2)(1-\alpha)}{r^2}.$$

Take

$$s_0=-2\beta+br+cr^2,\quad
q_0=2b+\beta^2+(3c-\beta b)r-\beta cr^2.$$

The sign conditions $b,c<0$, $q_0(0)>0$, and
$4q_{0,0}q_{0,2}-q_{0,1}^2>0$ ensure that $q_0$ is a positive convex quadratic. Then

$$J_4\le J_*:=\int_0^\infty
\frac{2r e^{-(2\beta-1)r}}{\sqrt{R(r)}}
\{1+s_0^2/D_*+q_0^2/C\}\,dr.$$

The program recomputes the differential identity, positive polynomial decomposition and logarithmic-derivative identity, then encloses the entire scalar integral with exact arithmetic.

### Outward quadrature and infinite tail

Let $N=\texttt{steps_per_unit}$, $T=\texttt{tail_start}$, $h=1/N$, $S=10^{24}$ and $\gamma=2\beta-1$. The upper step bound for the exponential is

$$P=\left\lceil\frac{S}{\sum_{k=0}^{16}(\gamma h)^k/k!}\right\rceil.$$

Set $W_0=S$ and $W_{i+1}=\lceil W_iP/S\rceil$. Induction gives $W_i/S\ge e^{-\gamma ih}$. On a cell $[l,r]$, $R$ increases and its reciprocal square root is bounded at $l$. The exact integer root

$$Z=\left\lfloor\sqrt{\left\lfloor S^2R(l)\right\rfloor}\right\rfloor$$

gives $1/\sqrt{R(l)}\le S/Z$. The functions $r$ and $r^2/(Ar^2+3(1-\alpha)r+3+(9/2)(1-\alpha))$ increase. Since $s_0$ is negative and decreasing, its absolute value increases. The positive convex quadratic $q_0$ attains its maximum over the cell at an endpoint. These facts give an explicit upper rectangle bound. Each cell contribution is rounded upward to denominator $S$.

On $[T,\infty)$ use $R\ge1$, $D_*\ge A$, and the positive polynomial majorant obtained from the absolute monomial coefficients of $2r(1+s_0^2/A+q_0^2/C)$. Its tail is computed from

$$\int_T^\infty r^je^{-\gamma r}\,dr
=e^{-\gamma T}\sum_{k=0}^j\frac{j!}{(j-k)!}\frac{T^{j-k}}{\gamma^{k+1}},$$

using the same upper exponential enclosure $W_{TN}/S$. This supplies an exact upper bound $J^+>0$ for $J_*$. Acceptance requires $K<1-\alpha/2+1/J^+$.

## Comparison, dimensions and parameter descent

Every accepted calibration proves $\mathcal Q_\alpha(x)\ge K v(x)^2$ at every point. A bound in dimension three or four passes to every lower dimension by extending $u,v$ constantly in the extra coordinates. Resolvent marginalization preserves $B$, and the gradient and Hessian norms retain the same values.

Scalar comparison supplies an eventual strict rectangle $a\le u\le M$, $a\le v\le V$ when

$$K>V^{-1},\qquad K>\frac{\alpha}{1-(1-\alpha)a},\qquad
M>\frac{1-\alpha a}{1-\alpha}.$$

For $0<\alpha_{\rm actual}\le\alpha$, let $\theta=\alpha_{\rm actual}/\alpha$. The exact identity

$$\mathcal Q_{\theta\alpha}=\theta\mathcal Q_\alpha+(1-\theta)B(u^2)$$

and $B(u^2)\ge v^2$ give $\mathcal Q_{\theta\alpha}\ge K v^2$. The rectangle comparisons remain valid at smaller parameters.

## Joint entropy and continuous-domain checks

The fixed polynomial interpretation uses $q=s-1$, $z=t-1$, $D=\texttt{denominator}$:

$$\begin{aligned}
h_-(1+q)&=q^2\sum_j(\texttt{lo}_j/D)L_j(-2q/(1-a)-1),\\
h_+(1+q)&=q^2\sum_j(\texttt{hi}_j/D)L_j(2q/(M-1)-1),\\
G(1+z)&=z\sum_j(\texttt{G}_j/D)L_j(2(1+z-a)/(V-a)-1).
\end{aligned}$$

Require $h(1)=h'(1)=0$, $h''(1)=1$, $G(1)=0$, $h''\ge\texttt{h_convexity}>0$ and $G'\ge\texttt{G_derivative}>0$. With $H=sh'-h$ and $R_h=s(s-1)h'$, require

$$R_h(s)-[\alpha H(s)+G(t)](s-t)
\ge\delta[(s-1)^2+(t-1)^2]$$

on the whole rectangle. Two density branches, two signal sides, and two radial triangles per subrectangle give eight joint polynomials. Every monomial has order at least two at equilibrium before exact division by the radial square. The exact Bernstein algorithm generates both children of each unresolved split and accepts when the leaves cover the entire unit square. Together with the three derivative checks, there are eleven continuous-domain checks.

At smaller alpha use $G_{\theta\alpha}=\theta G$ and

$$R_h-[\theta\alpha H+\theta G](s-t)
=(1-\theta)R_h+\theta\{R_h-[\alpha H+G](s-t)\}.$$

Convexity gives $R_h\ge0$, preserving the positive margin $\theta\delta$. The translated weighted entropy argument in `theory/refined_stabilization.tex`, with its quadratic comparison clarified in `docs/errata.md`, supplies the stated exponential decay. The review record identifies the analytic reviewer and status.

## Reports and trusted verification

Run `python -m checker_radial [certificate-directory ...] --output report.json`. Default inputs are `certificates-radial/*`. Each report binds coefficient bytes, every own Python source, the three imported shared sources, and this contract by SHA-256. It records the calibration, strict comparison margins, recomputed eleven covers, and a separate `pde_reviewed: false` field. Archived subdivisions are validated and compared against recomputation.

The radial workflow runs the established base checker against candidate JSON, retains existing coefficient records, and compares the frozen radial module, contract, workflow, trusted tests, shared imports and dependency pins. The initial infrastructure receives a distinct code and analytic review. Subsequent coefficient PRs add fixed data and bound verification records.
