# AI review of radial Bessel calibrations

Reviewer: Codex AI subagent, sharing sources and collaborating with the proposing AI agents. The radial identities, center boundaries and elementary Bessel comparison were rederived separately. Separate standard-library `Fraction` implementations replay the three-dimensional moment identity and four-dimensional outward integral. External mathematical review has status `pending`.

## Model, scope and conclusion

The normalized system is posed on the whole space, with $\lambda>0$, $0<\alpha<1$, global bounded classical solutions and $BUC$ initial density of positive infimum. Write $B=(I-\Delta)^{-1}$, $v=Bu$ and let $\mathcal Q_\alpha$ be the signal quadratic from the established signal equation $v_t=\Delta v+\lambda v-\lambda\mathcal Q_\alpha$.

The reviewed calibrations give the full-point comparisons

| Dimensions | Endpoint | Signal constant |
| --- | --- | --- |
| $1\le d\le3$ | $\alpha=83/100$ | $K=1-\alpha/2+1/J>877/1000$, with $J$ the exact rational moment in the compact calibration |
| $1\le d\le4$ | $\alpha=409/500$ | $K=861/1000$ |

In each row, $\mathcal Q_\alpha(x)\ge K v(x)^2$ for every point. The affine identity in $\alpha$ preserves the stated constant for every smaller positive coefficient. Scalar signal and density comparisons give the corresponding eventual rectangles. A joint entropy certificate on a rectangle supplies the stabilization step.

## Radial reduction

The product identity

$$
B(u^2)=v(x)^2+2B(|\nabla v|^2)+B((\Delta v)^2)
$$

gives, with $A=2-\alpha/2$ and $C=\alpha/2$,

$$
\mathcal Q_\alpha=(1-\alpha/2)v(x)^2+(\alpha/2)|\nabla v(x)|^2
+B[(1-\alpha)(\Delta v)^2+\alpha|D^2v|^2+A|\nabla v|^2+C v^2].
$$

Average $v$ over rotations about $x$. Convexity of each squared Euclidean or Frobenius norm bounds the integrated quadratic below by that of the radialized function $f(r)$. Its center value is $v(x)$ and $f'(0)=0$. With $w_d(r)=|S^{d-1}|r^{d-1}K_d(r)$ and $h_d=-K_d'/K_d$, expansion of the radial Hessian and one integration of the mixed term give

$$
\mathcal Q_\alpha(x)\ge(1-\alpha/2)v(x)^2+
\int_0^\infty w_d\{f''^2+D_d f'^2+C f^2\}\,dr,
$$

$$
D_d=A+\frac{d-1}{r^2}+(1-\alpha)(d-1)\frac{h_d}{r}.
$$

The mixed-term boundary is a constant multiple of $w_df'^2/r$. It vanishes at zero because $f'=O(r)$ and $w_d\sim r/(d-2)$ in dimensions three and four; exponential decay removes its infinity boundary. Positive-time regularity gives all bounded derivatives used here.

## Three-dimensional exact moment calibration

For $d=3$, $w_3=re^{-r}$ and

$$
D_3=A+\frac{2(1-\alpha)}r+\frac{4-2\alpha}{r^2}.
$$

Fix $\beta>1/2$, write $E=4-2\alpha$, $B_1=2(1-\alpha)$, and take a polynomial $b$ with $b(0)=-2\beta/E$. Define

$$
s_0=(Ar^2+B_1r+E)b,\qquad
q_0=s_0'+\frac{s_0+2\beta}{r}-\beta s_0-\beta^2.
$$

The divided expression is a polynomial because $s_0(0)=-2\beta$. Set

$$
g=e^{-(\beta-1)r},\qquad s=g s_0,\qquad q=g q_0.
$$

Direct differentiation gives $(w_3g)''-(w_3s)'+w_3q=0$. Integration by parts therefore yields

$$
f(0)=\int_0^\infty w_3(gf''+sf'+qf)\,dr.
$$

At zero, $w_3g\to0$, $(w_3g)'\to1$, $w_3s\to0$; hence the center contribution is $+f(0)$. At infinity, the polynomial factors multiply $e^{-\beta r}$ and vanish. Weighted Cauchy–Schwarz gives the energy bound $f(0)^2/J$, where

$$
J=\int_0^\infty re^{-(2\beta-1)r}
\left[1+(Ar^4+B_1r^3+Er^2)b(r)^2+\frac{q_0(r)^2}{C}\right]dr.
$$

Every term is an exact rational factorial moment. The separate keyed-polynomial verifier reconstructs $s_0,q_0$, checks the differential residual is zero, and recomputes $J$ and $K=1-\alpha/2+1/J$. The compact degree-eight calibration at $\alpha=83/100$, $\beta=9/5$ passes; its diagnostic decimal is $K=0.8770524018938494\ldots$. Acceptance uses the exact rational value.

## Four-dimensional elementary kernel comparison

For $d=4$, $w_4=r^2K_1(r)/2$. Put

$$
R(r)=\frac{31}{20}r+\frac{93}{80}-\frac{13}{80(1+169r/100)},\qquad
U(r)=e^{-r}\frac{\sqrt{R(r)}}r.
$$

For $L=\partial_r^2+r^{-1}\partial_r-(1+r^{-2})$, separate symbolic differentiation verifies

$$
\frac{LU}{U}=\frac{N(r)}{r(169r+100)^2(20956r^2+28117r+8000)^2},
$$

where the exact positive decomposition is

$$
\begin{aligned}
N={}&(890000r^2+110000r-235000)^2+3488447043r^4\\
&+150653498300r^3+25139247850r^2+788132500r+895000000.
\end{aligned}
$$

The origin gap is $K_1-U\to1403/16000>0$. The infinity amplitudes are $\sqrt{\pi/2}$ and $\sqrt{31/20}$, with $\pi>31/10$. The scalar maximum principle gives $U\le K_1$, hence $w_4\ge re^{-r}\sqrt R/2$.

Also $h_4$ solves $h_4'=h_4^2-3h_4/r-1$. For $\ell=1+3/(2r)$, at a zero of $h_4-\ell$ its derivative is $-3/(4r^2)<0$, while $h_4-\ell\sim3/(8r^2)>0$ at infinity. The zero-crossing argument gives $h_4\ge\ell$. Consequently

$$
D_4\ge D_*=A+\frac{3(1-\alpha)}r+\frac{3+(9/2)(1-\alpha)}{r^2}.
$$

For $p=re^{-\beta r}$, take $s_0=-2\beta+br+cr^2$ and

$$
q_0=2b+\beta^2+(3c-\beta b)r-\beta cr^2.
$$

Define $wg=p$, $ws=ps_0$, $wq=pq_0$. The same differential identity and center boundary yield the evaluation formula. The energy denominator is bounded above by

$$
J_* =\int_0^\infty\frac{2re^{-(2\beta-1)r}}{\sqrt R}
\left[1+\frac{s_0^2}{D_*}+\frac{q_0^2}{C}\right]dr.
$$

At $\alpha=409/500$, $\beta=99/50$, $b=-1377/1000$, $c=-1121/1000$, the independent outward replay gives

$$
J_*\le\frac{148128633152263224977783}{40000000000000000000000}
<\frac{100}{27}.
$$

This supplies $K=1-\alpha/2+27/100=861/1000$.

The exact replay covers 131072 cells up to radius 16 and the complete infinite tail. The exponential step uses a positive truncated Taylor lower bound for the increasing exponential and an upward rational reciprocal. Integer recurrence, cell contributions and the tail are rounded upward; square roots use downward integer square roots. Monotonicity of $R$, $D_*$, the negative decreasing $s_0$ and the positive convex $q_0$ supplies each cell bound. The positive polynomial tail has exact exponential moments. The replay reproduces every stored scalar and the strict target margin.

## Dimension and parameter descent

A full-point bound in dimension $D$ descends to every $d\le D$ by extending the density and signal constantly in the extra coordinates. The heat-kernel representation shows $B_D$ of an extension equals the extension of $B_d$, and the derivative norms agree. For $\theta=\alpha_{\rm actual}/\alpha_0$,

$$
\mathcal Q_{\alpha_{\rm actual}}=\theta\mathcal Q_{\alpha_0}+(1-\theta)B(u^2)
\ge[\theta K+1-\theta]v^2\ge K v^2.
$$

Thus each endpoint covers every smaller positive coefficient. The standard strict scalar comparisons and localized entropy proof apply to exact joint witnesses on its resulting rectangle.
