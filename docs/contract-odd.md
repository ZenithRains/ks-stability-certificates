# Odd-dimensional radial Bessel-kernel joint entropy contract

Contract ID: `ks-joint-entropy-odd-v1`.

The fixed dimension bounds are the strings `"5"`, `"7"`, `"9"`. A record at bound $D$ covers every integer $1\le d\le D$ through constant extension and resolvent marginalization. The normalized system is

$$u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u),
\qquad v=(I-\Delta)^{-1}u=:Bu$$

on $\mathbb R^d$. Parameters satisfy $\lambda>0$ and $0<\alpha<1$. The solution is global, bounded and classical, with $u_0\in BUC(\mathbb R^d)$ and $\inf u_0>0$. The conclusion is uniform exponential stabilization:

$$\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}\le Ce^{-\omega t},\qquad t\ge1.$$

Constants may depend on dimension, parameters and datum. The proof chain is the radial signal inequality, eventual comparison rectangle, joint entropy dissipation, and translated weighted entropy decay. Finite arithmetic and PDE review have separate statuses.

## Explicit Bessel radial measures

Let $B_D=(I-\Delta)^{-1}$ on $\mathbb R^D$, and let $K_D$ denote its positive mass-one kernel. Its radial measure is

$$w_D(r)=|S^{D-1}|r^{D-1}K_D(r)=\frac{rP_D(r)e^{-r}}{c_D}.$$

The fixed table is

| $D$ | $P_D(r)$ | $c_D$ | $P_D(0)$ |
| --- | --- | --- | --- |
| 3, reference | $1$ | $1$ | $1$ |
| 5 | $1+r$ | $3$ | $1$ |
| 7 | $3+3r+r^2$ | $15$ | $3$ |
| 9 | $15+15r+6r^2+r^3$ | $105$ | $15$ |

The heat representation $K_D(r)=\int_0^\infty e^{-t}(4\pi t)^{-D/2}e^{-r^2/(4t)}\,dt$ gives the exact recurrence $K_{D+2}(r)=-(2\pi r)^{-1}K_D'(r)$, starting from $K_3=e^{-r}/(4\pi r)$. Using $|S^{D+1}|/|S^{D-1}|=2\pi/D$, it gives

$$w_{D+2}(r)=-\frac rD\left[w_D'(r)-\frac{D-1}{r}w_D(r)\right].$$

Thus $c_{D+2}=Dc_D$ and

$$P_{D+2}=(r+D-2)P_D-rP_D'.$$

This exactly generates the table. Each $P_D$ has positive coefficients. The mass identities are

$$\sum_{j\ge0}(P_D)_j(j+1)!=c_D,$$

and $P_D(0)/c_D=1/(D-2)$. Hence $\int_0^\infty w_D=1$ and $w_D(r)\sim r/(D-2)$ at zero. The kernel logarithmic derivative is

$$h_D=-K_D'/K_D=1+(D-2)/r-P_D'/P_D.$$

These formulas follow directly from the exact kernel recurrence; no floating Bessel evaluation participates in acceptance.

## Radial signal energy

Put $A=2-\alpha/2$, $C=\alpha/2$, $m=D-1$ and $t=1-\alpha$. The exact signal equation is $v_t=\Delta v+\lambda v-\lambda\mathcal Q_\alpha$, where

$$\mathcal Q_\alpha=(1-\alpha)B(u^2)+\frac\alpha2\{v^2+B(v^2)\}
+\frac\alpha2|\nabla v|^2+\frac{3\alpha}2B|\nabla v|^2+\alpha B|D^2v|^2.$$

The signal quadratic obeys at every point

$$\mathcal Q_\alpha(x)\ge(1-\alpha/2)v(x)^2+
\int_0^\infty w_D\{(f'')^2+D_D(f')^2+C f^2\}\,dr,$$

where $f$ is the average of $v(x+\cdot)$ through rotations, $f(0)=v(x)$, $f'(0)=0$, and

$$D_D=A+\frac m{r^2}+t\frac{m h_D}r
=\frac{\mathscr D_D(r)}{r^2P_D(r)}.$$

The exact polynomial is

$$\mathscr D_D=Ar^2P_D+mP_D+tm\{rP_D+(D-2)P_D-rP_D'\}.$$

Every coefficient is positive for $0<\alpha<1$. Explicitly, coefficients in increasing degree are

| $D$ | $\mathscr D_D$ coefficients |
| --- | --- |
| 5 | $4+12t,\;4+12t,\;A+4t,\;A$ |
| 7 | $18+90t,\;18+90t,\;6+36t+3A,\;6t+3A,\;A$ |
| 9 | $120+840t,\;120+840t,\;48+360t+15A,\;8+80t+15A,\;8t+6A,\;A$ |

The derivation uses $B(u^2)=v(x)^2+2B|\nabla v|^2+B(\Delta v)^2$, Jensen under rotations, and the radial Hessian norm $|D^2f|^2=(f'')^2+m(f'/r)^2$. The integrated cross boundary $tmw_D(f')^2/r$ vanishes: $f'=O(r)$ and $w_D\sim r/(D-2)$ at zero; bounded derivatives and exponential kernel decay handle infinity.

## Calibrations, pole cancellation and point evaluation

Fix rational $\beta>1/2$ and a rational polynomial $b(r)$. Write

$$P=P_D,\quad W=rP,\quad s_0=\mathscr D_D b,\quad
N=(Ws_0)'-\beta Ws_0-W''+2\beta W'-\beta^2W.$$

Acceptance requires exact polynomial divisibility $N=Wq_0$. Equivalently,

$$W'\mathscr D_D b\equiv W''-2\beta W'\pmod W.$$

The checker performs exact polynomial division and requires zero remainder. Search may construct a solution by polynomial modular inversion and add an arbitrary multiple of $W$; the acceptance input is the fixed monomial vector $b$, and its exact remainder is recomputed.

Set $p_0=P(0)>0$ and define

$$p(r)=\frac{W(r)e^{-\beta r}}{p_0},\qquad
w_D g=p,\quad w_D s=p s_0,\quad w_D q=p q_0.$$

The divisibility identity gives $(w_Dq)=(w_Ds)'-(w_Dg)''$. At zero, $p(0)=0$, $p'(0)=1$ and $p s_0\to0$; at infinity all polynomial factors have exponential decay. Consequently

$$f(0)=\int_0^\infty w_D(gf''+sf'+qf)\,dr.$$

All three dual functions are polynomials times $e^{-(\beta-1)r}$, multiplied by the fixed positive factor $c_D/p_0$; they are bounded at zero. Their squared weighted norm is integrable because $2\beta-1>0$. Cauchy–Schwarz yields

$$E_D[f]\ge\frac{f(0)^2}{J_D},$$

$$J_D=\frac{c_D}{p_0^2}\int_0^\infty
rP(r)e^{-(2\beta-1)r}
\left\{1+r^2P(r)\mathscr D_D(r)b(r)^2+\frac{q_0(r)^2}{C}\right\}\,dr.$$

Every factor inside this integral is a polynomial. With $\gamma=2\beta-1$, the exact moments are

$$\int_0^\infty r^{j+1}e^{-\gamma r}\,dr=(j+1)!/\gamma^{j+2}.$$

Acceptance computes $J_D>0$ exactly and requires

$$\alpha<K<1,\qquad K<1-\alpha/2+1/J_D.$$

This proves $\mathcal Q_\alpha\ge Kv^2$ globally. The kernel and energy identities cover every smooth bounded elliptic pair; positivity of the density is retained in the PDE application. No spatial integrability of the perturbation is introduced.

## Bounded acceptance interface

The coefficient object has exactly these fields: `alpha`, `a`, `V`, `M`, `lo`, `hi`, `G`, `denominator`, `delta`, `h_convexity`, `G_derivative`, `dimension_bound`, `signal_K`, `radial_calibration`. The calibration object has exactly `kind`, `beta`, `b`, with kind `"odd-polynomial"`.

The frozen resource bounds are: dimensions precisely `"5"`, `"7"`, `"9"`; $1/2<\beta\le8$; 1–17 canonical rational coefficients for $b$; 120 decimal digits per numerator/denominator; shared entropy coefficient bounds and exact Bernstein resource bounds. The fixed table $P_D,c_D$ belongs to the trusted implementation. Coefficient inputs supply $b,\beta,K$, while $\mathscr D_D,q_0,J_D$ are reconstructed.

The strict comparison conditions are

$$K>V^{-1},\qquad K>\frac\alpha{1-(1-\alpha)a},\qquad
M>\frac{1-\alpha a}{1-\alpha}.$$

The exact entropy recipe and its eleven full-domain checks are fixed below. The shared JSON parser enforces canonical reduced rational strings, integers with at most 120 digits, unique object keys and an 8 MiB file limit. The three entropy vectors have 1–65 integer entries and a positive common integer denominator. Require $0<a<1<V,M$ and strictly positive `delta`, `h_convexity`, `G_derivative`. The rational `signal_K` satisfies the strict calibration and comparison inequalities above.

Dimension descent and smaller-alpha extension are identical to the radial contract. Extend a lower-dimensional solution constantly in the extra coordinates; $B_D$, gradients and Hessian norms preserve the original values. For $\theta=\alpha_{\rm actual}/\alpha$, the affine identity $\mathcal Q_{\theta\alpha}=\theta\mathcal Q_\alpha+(1-\theta)B(u^2)$ and $B(u^2)\ge v^2$ preserve $K<1$. Scale the elliptic multiplier by $\theta$ in the joint entropy inequality.


## Fixed joint-entropy recipe

Write $q=s-1$, $z=r-1$ and $L=\texttt{denominator}$. Interpret the integer arrays in ascending Legendre degree, with $L_j(1)=1$:

$$\begin{aligned}
h_-(1+q)&=q^2\sum_j(\texttt{lo}_j/L)L_j(-2q/(1-a)-1),\\
h_+(1+q)&=q^2\sum_j(\texttt{hi}_j/L)L_j(2q/(M-1)-1),\\
G(1+z)&=z\sum_j(\texttt{G}_j/L)L_j(2(1+z-a)/(V-a)-1).
\end{aligned}$$

The branches apply to $q\in[a-1,0]$ and $q\in[0,M-1]$. Require exactly $h(1)=h'(1)=0$, $h''_-(1)=h''_+(1)=1$ and $G(1)=0$. Define $H(s)=sh'(s)-h(s)$ and $R_h(s)=s(s-1)h'(s)$. Acceptance requires

$$h''\ge h_{\rm convexity}>0,\qquad G'\ge G_{\rm derivative}>0,$$

$$R_h(s)-[\alpha H(s)+G(r)](s-r)
\ge\delta[(s-1)^2+(r-1)^2]$$

on the whole rectangle $[a,M]\times[a,V]$. Two density-curvature checks and one signal-derivative check are followed by eight joint polynomial checks. Split the rectangle at equilibrium, transform each sign quadrant to $[0,1]^2$, then use the triangles $(x,y)=(\rho,\rho\tau)$ and $(\rho\tau,\rho)$. Every monomial is checked to have order at least two before exact division by $\rho^2$. The tensor Bernstein checker constructs each cover internally and replaces every unresolved rectangle by both children. All eleven checks must finish with nonnegative certified leaves. The resource bounds are depth 55 and 10000 visited nodes per polynomial.

For smaller alpha, the exact identity is

$$R_h-[\theta\alpha H+\theta G](s-r)
=(1-\theta)R_h+\theta\{R_h-[\alpha H+G](s-r)\}.$$

Uniform convexity and the anchor imply $R_h\ge0$, so the margin becomes $\theta\delta>0$.

## Weighted entropy closure

For $\phi_y(x)=e^{-\varepsilon\sqrt{1+|x-y|^2}}$, set $E_y=\int\phi_y h(u)$. Uniform convexity and compactness give two-sided bounds between $h(u)$ and $(u-1)^2$. Testing the density and elliptic equations gives

$$\begin{aligned}
E_y'={}&-\int\phi_y h''(u)|\nabla u|^2-\lambda\int\phi_y R_h(u)
+\alpha\lambda\int\phi_y H(u)(u-v)\\
&+\int\Delta\phi_y h(u)+\alpha\lambda\int h(u)\nabla\phi_y\cdot\nabla v,
\end{aligned}$$

$$\int\phi_yG(v)(u-v)=\int\phi_yG'(v)|\nabla v|^2+
\int G(v)\nabla\phi_y\cdot\nabla v.$$

The joint margin supplies positive quadratic density and signal terms. The multiplier margin supplies a positive signal-gradient term. Since $|\nabla\phi_y|\le\varepsilon\phi_y$ and $\Delta\phi_y\le\varepsilon^2\phi_y$, Young's inequality absorbs all weight errors for sufficiently small fixed $\varepsilon>0$. The resulting exponential energy decay is uniform in $y$. Positive-time uniform Hölder bounds transfer it to the density uniform norm. The Bessel kernel and its integrable gradient give signal decay in $W^{1,\infty}$. Compact cutoffs, bounded positive-time derivatives and exponential weights justify each integration and its limiting passage.

## Reports and trusted verification

Run `python -m checker_odd [certificate-directory ...] --output report.json`. Default inputs are `certificates-odd/*`. The report binds coefficient bytes, all own Python sources, the three imported shared sources and this contract with SHA-256. It records the exact calibration norm, strict comparison margins, all eleven internally recomputed covers, and a separate `pde_reviewed: false` field. Archived subdivision data are validated and compared with recomputation.

The workflow runs the established base checker against candidate JSON. It freezes the own module, contract, workflow, controls, shared imported files and dependency pins; every retained coefficient JSON is compared byte for byte. The initial infrastructure receives a distinct code and analytic review. Subsequent coefficient PRs add fixed data and their bound arithmetic and review records.
