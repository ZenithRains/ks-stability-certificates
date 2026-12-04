# Independent AI review: growth-independent periodic stability

Date: 2026-10-26. Reviewer: a separate mathematical review agent.
Decision: **passed** for the spatial-scale theorem, the stated explicit
estimates, and the entire-trajectory consequence. External independent
PDE review remains a separate pending stage.

## Scope reviewed

The source is `budget/growth-independent-periodic-stability.md`.
It treats the one-dimensional circle of fixed period L, reaction time,
alpha in [0,1), and every density diffusion coefficient epsilon >= 0.
The condition is

\[
c_L=1-\alpha(2-\operatorname{sech}(L/4))>0.
\]

For strictly positive smooth periodic data the conclusion is global
smooth positive existence and uniform exponential convergence to one.
For positive diffusion, strictly positive continuous periodic data are
also covered. The quantitative bounds are uniform in epsilon. This is
a spatially restricted all-amplitude theorem; it does not change the
general nonperiodic coefficient record.

## Independent mathematical reconstruction

1. **Kernel overlap and its maximum.** For a separation s between zero
   and L/2, the positive-difference arc of the two periodic resolvent
   kernels is [s/2-L/2,s/2], modulo the period. Integrating the kernel on
   this arc, and using the zero integral of the kernel difference, gives
   the total-variation coefficient
   \[
   1-\frac{\sinh(s/2)+\sinh((L-s)/2)}{\sinh(L/2)}
   =1-\frac{\cosh(L/4-s/2)}{\cosh(L/4)}.
   \]
   It is increasing over the stated separation interval and is maximal
   at the half-period. An indicator of the positive-difference arc
   attains the coefficient for bounded functions; smooth approximation
   gives the same sharp operator norm. The sharpness is correctly
   restricted to the linear resolvent estimate, not to a necessary
   nonlinear stability threshold.

2. **Logarithmic oscillation.** At maxima and minima of the density,
   the transport derivative vanishes and density diffusion has the
   favorable sign. Taking the difference of logarithmic extremal
   derivatives gives
   \[
   D^+\operatorname{osc}(\log u)
   \le -(1-\alpha)(U-m)+\alpha\operatorname{osc}(v)
   \le-c_L(U-m).
   \]
   The proof uses Dini or almost-everywhere extremal derivatives, so it
   requires no differentiable choice of a maximizing point. On a compact
   circle the extrema exist. Positive-time smoothing and continuity
   handle continuous initial data when epsilon is positive.

3. **Positive lower bound without circularity.** Local positivity and
   the maximum bound first make the logarithms legitimate on finite
   intervals. The oscillation inequality then preserves U/m <= R_0.
   At a minimum, v <= U <= R_0 m gives
   \[
   D_-m\ge m[1-(1-\alpha+\alpha R_0)m].
   \]
   Logistic comparison therefore yields exactly the source's
   a_* = min{m_0,1/(1-alpha+alpha R_0)}. This bound is independent of
   epsilon and is obtained from the initial density, rather than assumed
   as an additional long-time hypothesis.

4. **Decay and the cumulative mismatch.** Since
   U-m >= a_* log(U/m), the oscillation decays at rate k=c_L a_*.
   Also U-m <= M_* log(U/m). The signal lies between m and U, so the
   mismatch is bounded by the same span. Its exponentially decaying
   bound is integrable and gives the stated finite cumulative budget.

5. **The constant spatial mode.** The averaged equation is exactly
   P'=P-P^2-Var(u). The elementary range-based variance bound gives
   Var(u) <= (U-m)^2/4. Passing to the reciprocal mean produces the
   linear equation
   \[
   (P^{-1})'=-P^{-1}+1+\operatorname{Var}(u)/P^2.
   \]
   For rho=min{k,1/2}, the source's convolution estimate is valid:
   after factoring out exp(-rho tau), its integral is at most
   1/(1-rho) <= 2. This verifies both the explicit prefactor C and the
   rate rho, including the possible resonance 2k=1.

6. **Signal estimates.** The periodic kernel is a probability kernel.
   Its derivative has L1 norm tanh(L/4) <= 1. Applying these facts to
   u-1 proves the displayed uniform signal and signal-gradient bound.

7. **Global smooth continuation, including epsilon zero.** Independent
   differentiation of the expanded PDE gives
   \[
   p_\tau=\varepsilon p_{xx}-\alpha v_xp_x
   +[1+(3\alpha-2)u-2\alpha v]p-\alpha u v_x,
   \quad p=u_x.
   \]
   Its coefficients and forcing are bounded on finite intervals by
   the amplitude ceiling. For epsilon zero the velocity is uniformly
   Lipschitz in space because v_xx=v-u is bounded; its characteristic
   flow remains invertible for finite time. The linear equation for p
   gives finite-time C1 control, and higher differentiated equations
   give successive finite bounds. These are the relevant continuation
   bounds for the local transport or parabolic solution. No uniform
   bound on all density derivatives as tau tends to infinity is needed
   or claimed.

8. **Entire trajectories.** Under a fixed positive lower and finite
   upper bound on the whole time axis, the oscillation estimate can be
   started at every past time. Sending that start time to minus infinity
   forces spatial constancy. The reciprocal of the remaining scalar
   logistic solution is 1+C exp(-tau); positivity and boundedness on
   the full axis force C=0. This proves the stated Liouville conclusion.

9. **Parameter and domain limits.** The criterion works for every
   alpha<1 at a sufficiently small fixed positive period. It is
   independent of the growth rate and retains epsilon=0. It does not
   imply stability on arbitrary periods or for arbitrary nonperiodic
   whole-line data, and alpha=1 is outside the theorem. The source
   states these distinctions correctly.

## Independent finite replay and comparison with the earlier criterion

`check_periodic_independently.py` reconstructs the positive-arc integral
in formal rational Laurent variables, without sampling real parameters.
It verifies the overlap simplification and the half-period value.

For the three stated examples it uses the independent, coarser bound

\[
\cosh x\le(1-x^2/2)^{-1},\qquad
\operatorname{sech}x\ge1-x^2/2,
\]

valid for x^2/2<1 by the factorial bound (2n)!>=2^n. The resulting positive
lower bounds on c_L are respectively

\[
29/12800,\qquad17/128000,\qquad22769/327680000.
\]

The example alpha=99/100, L=1/2, lambda=3000 also lies outside the older
exact spectral sufficient condition, not just its simpler corollary.
Indeed k_freq=4 pi lies between 1 and 88/7; monotonicity of
k/(1+k^2) on k>1 gives c(k)>616/7793, and rational arithmetic verifies
alpha^2 lambda (616/7793)^2>4. Thus the new theorem adds a concrete
parameter/data class beyond that earlier certificate. The two criteria
retain complementary parameter dependence.

The independent finite receipt binds the reviewed source bytes. Finite
algebra and example checks supplement the analytic review above; they do
not replace its extrema, continuation or entire-time arguments.
