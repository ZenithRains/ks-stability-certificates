# Independent AI review: outward crossing of the signal-velocity boundary

Review date: 2026-10-26. Scope: alpha=457/500, every lambda>=3000,
the complete one-dimensional PDE on the real line, reaction time
tau=lambda t, and the smooth positive one-parameter profile family in
`outward-signal-boundary.md`.

**Verdict: pass for the supplement.** Its polynomial interpolation,
uniform smoothing argument, unique boundary parameter, positive actual
signal acceleration, and transition from decreasing to growing are valid.
The base exponential-polynomial first-jet evaluator has its separate
spatial audit; this review independently verifies how its certified point
enclosures imply the stronger boundary-crossing theorem.

This is an AI analytic and arithmetic review. The result gives one local
transition. It does not provide a uniform return time, arbitrarily many
returns, or a nonconvergent trajectory. External PDE review is separate.

## Polynomial dependence and exact whole-interval signs

The unsmoothed density and signal are affine in W. The functional R is
linear plus quadratic in those fields, hence has degree at most two in W.
The inviscid density velocity is at most quadratic in W, so applying DR
gives P of degree at most three. The diffusion variation u_xx is affine
in W, so D=DR[u]u_xx has degree at most two.

For a quadratic polynomial p on [0,1], its Bernstein coefficients are
\(p(0),\ 2p(1/2)-(p(0)+p(1))/2,\ p(1)\).
For a cubic, the inner two Bernstein coefficients are

\[
-\tfrac56p(0)+3p(1/3)-\tfrac32p(2/3)+\tfrac13p(1),
\]
\[
\tfrac13p(0)-\tfrac32p(1/3)+3p(2/3)-\tfrac56p(1).
\]

These independently derived interpolation weights agree with the
supplement's computation. The audit replay applies them with exact
rational interval arithmetic to the stored first-jet enclosures. Every
resulting coefficient satisfies the claimed strict bound. In particular,

\[
P>1/25,\quad D>11/2,\quad R>-1/1000,\quad R_W<-1
\]

on the full W interval, with the two endpoint signs and density ceiling
also accepted. The derivative coefficients are the two consecutive
Bernstein coefficient differences multiplied by 2/(W_high-W_low).
Known polynomial degrees make these full-interval certificates.

The supplement replay and the independently implemented interpolation
replay both pass. The latter does not import the supplement or its base
evaluator; it records its dependence on the base point enclosures.

## Smoothing and the boundary root

Here W parametrizes the signal peak before heat smoothing. The smoothed
family remains affine in W, with no renormalization of its signal peak.
The manuscript explicitly preserves this distinction.

The weak-measure and uniform convergence argument from the base profile
applies to the finitely many W-polynomial coefficients. Consequently
R, P, D and R_W converge uniformly over the compact W interval. The strict
certificate margins, v(0)>1, u(0)>v(0), and u_xx(0)<0 therefore persist
for one sufficiently small smoothing range independent of lambda.

At fixed smoothing and growth rate,

\[
H_\sigma(W)=R_\sigma(W)+\lambda^{-1}(v_{\sigma,W}(0)-u_{\sigma,W}(0)).
\]

The derivative of its second term with respect to W is negative because
\(Bf_\sigma(0)<f_\sigma(0)\): the latter function has a strict maximum
at zero and the Bessel kernel is a nontrivial positive average. Together
with R_W<-1, this gives H_sigma'(W)<-1.

At the lower endpoint,
\(H>46/100000-1/3000=19/150000>1/10000\).
At the upper endpoint both R and v-u are negative. The intermediate value
theorem and strict monotonicity therefore give one unique interior
boundary parameter for each fixed smoothing and lambda. The order of
parameter choices in the manuscript is correct.

## Full-PDE acceleration at the boundary

Writing F for the inviscid density velocity, direct differentiation of
H=R+epsilon(v-u) along u_tau=F+epsilon u_xx gives

\[
H_\tau=P+\varepsilon[D+BF(0)-F(0)]
+\varepsilon^2[v(0)-u(0)-u_{xx}(0)].
\]

At an even state BF(0)=R. Thus this is exactly the manuscript's formula;
both diffusion contributions are present. Since u(0)>=v(0)>1 and
alpha<=1,

\[
F(0)=u(0)[1-(1-\alpha)u(0)-\alpha v(0)]<0.
\]

Therefore D+R-F(0)>0. Also u(0)<1.903, v(0)>1 and u_xx(0)<0 imply
v(0)-u(0)-u_xx(0)>-1. The full acceleration consequently satisfies

\[
H_\tau>1/25-1/3000^2
=359999/9000000>39/1000.
\]

The potentially large negative central density curvature enters with the
helpful sign. It does not require taking lambda after an unquantified
curvature-dependent bound. The assertion holds for every lambda>=3000
once the common small smoothing has been fixed.

## From a boundary jet to an actual transition

Smooth bounded initial profiles generate a local classical solution with
continuous dependence on W and continuity of H and H_tau at the initial
time. At the boundary state, H(0)=0 and H_tau(0)>39/1000, so H(T)>0 for
small positive T. Continuous dependence preserves H(T;W)>0 for W close
to the boundary parameter. Choosing W on the larger-parameter side gives
H(0;W)<0. By reducing T and the parameter neighborhood, H_tau remains
positive, so an actual crossing occurs within (0,T).

The velocity is that of the signal maximum, not only a fixed spatial
sample: evenness persists, the initial signal has strict negative second
derivative near zero, and it has a positive height gap outside any fixed
small neighborhood. Short-time uniform continuity of v and v_xx preserves
both properties, so zero remains its unique global maximum. The initial
signal peak remains above one after a further time reduction if required.

The data have a common positive floor and a common ceiling. If bounds are
needed throughout the short transition rather than only at the initial
time, one may reduce the interval to retain 0.526<u<1.903: the initial
family has a uniform positive margin from those two boundaries. This
uses only short-time uniform continuity, not a general long-time
persistence argument.

The notation H(tau;W) in the reviewed final version correctly separates
the trajectory label W from the parameter derivative R_W.
