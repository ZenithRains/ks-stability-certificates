# Growth-independent periodic stability from exact resolvent overlap

Research date: 2026-10-26.

## 1. A spatial-scale theorem uniform in density diffusion

On the circle \(\mathbb T_L=\mathbb R/(L\mathbb Z)\), in reaction time,
consider

\[
 u_\tau=\varepsilon u_{xx}-\alpha(uv_x)_x+u(1-u),\qquad
 v=(I-\partial_{xx})^{-1}u=:B_Lu,
 \qquad \varepsilon\ge0,\quad 0\le\alpha<1.
 \tag{1}
\]

For the original parabolic equation, \(\varepsilon=1/\lambda\) and
\(\tau=\lambda t\). The case \(\varepsilon=0\) is the zero-density-
diffusion equation; the elliptic signal operator is unchanged.

Define

\[
 \kappa_L=1-\operatorname{sech}(L/4),\qquad
 c_L=1-\alpha(2-\operatorname{sech}(L/4)).
 \tag{2}
\]

**Theorem.** Suppose \(c_L>0\). Every strictly positive smooth
\(L\)-periodic initial density produces a global smooth positive solution
of (1), and that solution converges exponentially and uniformly to one.
The estimates below are uniform over all \(\varepsilon\ge0\).
There is no small-amplitude condition.

Let

\[
 m_0=\min u_0>0,\quad M_0=\max u_0,\quad
 R_0=M_0/m_0,\quad \omega_0=\log R_0,\quad \beta=1-\alpha,
\]

\[
 M_* =\max\{M_0,1/\beta\},\qquad
 a_* =\min\left\{m_0,\frac1{\beta+\alpha R_0}\right\},
 \qquad k=c_La_*.
 \tag{3}
\]

Then, for every \(\tau\ge0\),

\[
 a_*\le u(\tau,x)\le M_*,\qquad
 \operatorname{osc}(\log u(\tau))\le\omega_0e^{-k\tau},
 \tag{4}
\]

\[
 \|u(\tau)-v(\tau)\|_\infty
 \le M_*\omega_0e^{-k\tau},\qquad
 \int_0^\infty\|u-v\|_\infty\,d\tau
 \le\frac{M_*\omega_0}{k}.
 \tag{5}
\]

With normalized mean \(P_0=\langle u_0\rangle\), put

\[
 \rho=\min\{k,1/2\},\qquad
 C=M_*\left[\omega_0+\left|P_0^{-1}-1\right|
                       +\frac{M_*^2\omega_0^2}{2a_*^2}\right].
 \tag{6}
\]

An explicit stabilization estimate is

\[
 \|u(\tau)-1\|_\infty\le Ce^{-\rho\tau},\qquad
 \|v(\tau)-1\|_\infty+\|v_x(\tau)\|_\infty
 \le 2Ce^{-\rho\tau}.
 \tag{7}
\]

The same parabolic conclusion holds for strictly positive continuous
periodic initial data when \(\varepsilon>0\), by positive-time smoothing
and continuity at zero. Periodic solutions also give solutions on the
whole line with the same uniform bounds and estimates.

## 2. Exact oscillation contraction of the periodic resolvent

The periodic probability kernel, written on \([-L/2,L/2]\), is

\[
 K_L(x)=\frac{\cosh(L/2-|x|)}{2\sinh(L/2)}.
 \tag{8}
\]

For every bounded periodic function f,

\[
 \operatorname{osc}(B_Lf)\le\kappa_L\operatorname{osc}(f).
 \tag{9}
\]

Moreover, \(\kappa_L\) is the exact operator coefficient in (9).
Here is its direct calculation. By translation and reflection, it
suffices to compare kernels whose centers have separation
\(0\le s\le L/2\). The arc where
\(K_L(x)-K_L(x-s)\ge0\) is

\[
 A_s=[s/2-L/2,s/2]\quad\text{modulo }L.
\]

Reflection about \(s/2\) exchanges the two kernels and the complementary
arcs. Their positive difference therefore has integral

\[
\begin{split}
 \int_{A_s}[K_L(x)-K_L(x-s)]\,dx
 &=2\int_{A_s}K_L(x)\,dx-1\\
 &=1-\frac{\sinh(s/2)+\sinh(L/2-s/2)}{\sinh(L/2)}\\
 &=1-\frac{\cosh(L/4-s/2)}{\cosh(L/4)}.
\end{split}
\tag{10}
\]

This expression increases from zero to \(1-\operatorname{sech}(L/4)\).
For an f taking values in \([m,M]\), subtract m inside the kernel
difference and use that its integral is zero. The absolute output
difference is at most \((M-m)\) times the positive-difference integral.
This proves (9). At separation \(L/2\), taking f equal to the indicator
of the positive-difference arc attains the coefficient; smooth
approximations attain it in the limit.

This sharpness statement concerns the linear resolvent contraction.
It does not state a necessary parameter condition for nonlinear PDE
stabilization.

## 3. Logarithmic oscillation and the positive floor

For a smooth positive solution on any interval of existence, let

\[
 U(\tau)=\max_xu(\tau,x),\qquad
 m(\tau)=\min_xu(\tau,x),\qquad
 \omega(\tau)=\log U(\tau)-\log m(\tau).
\]

Expanding the taxis divergence in (1) gives

\[
 u_\tau=\varepsilon u_{xx}-\alpha v_xu_x
              +u(1-\beta u-\alpha v).
 \tag{11}
\]

At density maxima and minima the drift vanishes and diffusion has its
favorable sign, for every \(\varepsilon\ge0\). The upper and lower
Dini inequalities for the extrema therefore give

\[
 D^+\omega
 \le-\beta(U-m)+\alpha\operatorname{osc}(v)
 \le-(\beta-\alpha\kappa_L)(U-m)
 =-c_L(U-m).
 \tag{12}
\]

These inequalities may equivalently be read almost everywhere: the
extremal values are locally Lipschitz on smooth compact time strips,
and their derivatives are values of the corresponding time derivatives
at extremizers. No smooth choice of an extremizing point is needed.

Because \(c_L>0\), (12) implies \(U/m\le R_0\). At a maximum,
positivity of v gives

\[
 D^+U\le U(1-\beta U),
\]

and hence \(U\le M_*\). At a minimum, using \(v\le U\le R_0m\),

\[
 D_-m\ge m[1-(\beta+\alpha R_0)m].
 \tag{13}
\]

Scalar logistic comparison proves \(m\ge a_*\). Positivity on every
finite interval follows first from the bounded reaction coefficient
and the maximum principle (or characteristics when epsilon is zero),
so the logarithms used to obtain (12) are legitimate.

Finally,

\[
 U-m=m(e^\omega-1)\ge a_*\omega.
\]

Equation (12), with its explicit scalar integrating factor, proves (4).
Since \(U-m=U(1-e^{-\omega})\le M_*\omega\), and v lies between the
density extrema, it also proves (5). This is an actual finite cumulative
mismatch budget, rather than an additional smallness assumption on that
budget.

## 4. The remaining spatially constant mode

Let \(P=\langle u\rangle\) and
\(\mathcal V=\langle(u-P)^2\rangle\). The exact total-mass equation is

\[
 P'=P-P^2-\mathcal V.
 \tag{14}
\]

The elementary variance bound
\(\mathcal V\le(U-m)^2/4\) follows from
\(\langle(u-m)(U-u)\rangle\ge0\): it first gives
\(\mathcal V\le(U-P)(P-m)\), whose right side is at most
\((U-m)^2/4\). Thus

\[
 0\le\mathcal V/P^2
 \le\frac{M_*^2\omega_0^2}{4a_*^2}e^{-2k\tau}=:C_0e^{-2k\tau}.
\]

The reciprocal mean has the exact scalar equation

\[
 (P^{-1})'=-P^{-1}+1+\mathcal V/P^2.
\]

Consequently

\[
 |P^{-1}(\tau)-1|
 \le e^{-\tau}|P_0^{-1}-1|
       +C_0\int_0^\tau e^{-(\tau-r)}e^{-2kr}\,dr
 \le[|P_0^{-1}-1|+2C_0]e^{-\rho\tau}.          \tag{15}
\]

For the last step, factor out \(e^{-\rho\tau}\); the remaining integral
is at most \((1-\rho)^{-1}\le2\), since \(2k\ge\rho\) and
\(\rho\le1/2\). Multiplying (15) by \(P\le M_*\), and adding
\(\|u-P\|_\infty\le U-m\), gives the first estimate in (7).
The probability-kernel bound and \(\|K_L'\|_1\le1\) give the signal
estimate there.

For completeness, the bounds also ensure global smooth continuation
for smooth positive data. Differentiating (11), with \(p=u_x\), gives

\[
 p_\tau=\varepsilon p_{xx}-\alpha v_xp_x
          +[1+(3\alpha-2)u-2\alpha v]p-\alpha u v_x.       \tag{16}
\]

All coefficients and the forcing are bounded by the already established
density ceiling, because \(|v_x|\le M_*\). Linear parabolic comparison
for positive epsilon, or the complete Lipschitz characteristic flow
for zero epsilon, bounds p on every finite time interval. Differentiating
further and using \(v_{xx}=v-u\) gives finite bounds successively for
higher derivatives. These are the usual local continuation bounds for
the parabolic or transport equation, respectively. Thus no finite maximal
existence time remains. For continuous positive data and positive epsilon,
apply the estimates from a positive smoothing time and pass it to zero.

## 5. An entire-trajectory Liouville consequence

**Corollary.** Under the same condition \(c_L>0\), every smooth entire
solution of (1) on the circle with fixed bounds
\(0<a\le u(\tau,x)\le M<\infty\) for all real tau equals one.

Indeed, (12) gives, for any \(s<t\),

\[
 \omega(t)\le\log(M/a)e^{-c_La(t-s)}.
\]

Sending \(s\to-\infty\) makes the density spatially constant at every
time. The remaining logistic equation has only the constant solution
one among entire solutions with a common positive lower and finite
upper bound: its reciprocal is \(1+Ce^{-\tau}\), which forces \(C=0\).
The corollary includes epsilon zero and is uniform in the diffusion
coefficient. It excludes nonconstant periodic entire trajectories in
this spatial-scale class.

## 6. Explicit scales and comparison with the earlier periodic result

The exact condition is

\[
 \alpha<\frac1{2-\operatorname{sech}(L/4)}.
 \tag{17}
\]

For every fixed \(\alpha<1\), it holds at sufficiently small positive
period L. For \(\alpha>1/2\), its equivalent scale condition is

\[
 L<4\operatorname{arcosh}\left(\frac\alpha{2\alpha-1}\right).
 \tag{18}
\]

As \(L\downarrow0\), the right side of (17) is
\(1-L^2/32+O(L^4)\). A convenient sufficient estimate is
\(\kappa_L\le L^2/32\). To verify it, put \(x=L/4\). If
\(x\ge\sqrt2\), it is immediate from \(\kappa_L<1\). Otherwise
\((2n)!\ge2^n\) gives
\(\cosh x\le(1-x^2/2)^{-1}\), and inversion gives the claim.
Thus

\[
 L^2\le16(1-\alpha)/\alpha
 \quad\Longrightarrow\quad c_L\ge(1-\alpha)/2
 \qquad(0<\alpha<1).                                     \tag{19}
\]

The companion exact program also verifies the more generous fixed pairs

\[
 (\alpha,L)=(99/100,1/2),\quad(999/1000,1/6),\quad
                         (9999/10000,1/32).
\]

For the first pair, for example, the positive Taylor series gives
\(\cosh(1/8)\le773/767<99/98\). Hence
\(c_L\ge179/77300>0\), for every growth rate.

Milestone 13 / PR #14 established the sufficient periodic condition
\(k_{\rm freq}^2\ge\alpha^2\lambda/4\), where
\(k_{\rm freq}=2\pi/L\) in one dimension. That condition uses density
diffusion and becomes more restrictive as the growth rate increases.
The present overlap condition is independent of lambda and remains
valid at zero density diffusion. For example alpha 99/100 and period
1/2 are covered here for every positive growth rate, including rates
outside the earlier sufficient scale condition.

The two criteria have complementary parameter dependence. The present
result concerns periodic data on the specified spatial scale and does
not change the general nonperiodic coefficient record. It supplies an
actual upper bound on the cumulative mismatch budget in this class.
No literature-priority claim is made for the general oscillation-
contraction method.

## Verification scope

`verify_periodic_overlap.py` checks the hyperbolic-function algebra in
formal rational variables, the extrema and reciprocal-mean identities,
and the three fixed parameter pairs with rational Taylor bounds.
The kernel sign regions, PDE comparison, continuation and entire-time
argument are analytic parts of the proof and require independent review.
