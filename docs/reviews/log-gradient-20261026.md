# Independent AI review: log-gradient compensation

Date: 2026-10-26. Reviewed source:
`log-gradient-compensation.md`, SHA256
`de7a04f2941776adac606cceafcee05e759bef67035dada94f4b29055a94b328`.

**Decision: the stated identities and both fixed-box initial-growth
propositions pass independent mathematical review.** The review rederives
the weighted identity from the original PDE and verifies the actual
spatial construction, rather than accepting a density--signal pair as
automatically realizable.

## 1. Exact evolution and cancellation

Writing R=1-(1-alpha)u-alpha v and z=(log u)_x gives

\[
 u_\tau=u\{\varepsilon(z_x+z^2)-\alpha v_xz+R\},
\]

\[
 z_\tau=\varepsilon(z_{xx}+2zz_x)-\alpha v_xz_x
       +[(2\alpha-1)u-\alpha v]z-\alpha v_x.
\]

These follow by direct differentiation using v_xx=v-u. Multiplication
of the second equation by z and periodic integration gives equation (1)
of the source. Independently applying B to the first density equation
and dividing by v gives the signal logarithmic derivative. Subtracting
the density logarithmic derivative yields equation (2), including the
sign +alpha C. Thus J+I/2 has exactly the claimed cancellation (3).

For the remaining term, D=v^2-v_x^2 satisfies D_x=2u v_x. The identity
C=<D_x (B(1/v))_x>/2, followed by one integration by parts, proves (4).
The even-monotone sign assertion also holds: on a half-circle the spatial
derivative of the heat evolution obeys a Dirichlet heat problem and
preserves its sign. Averaging the heat semigroup against e^(-t) proves
the same fact for B. Hence v_x and (B(1/v))_x have opposite signs when
u is even and nonincreasing there. No general sign for C is used later.

## 2. General positive density weight

Differentiate G_w=<w(u)z^2>/2 directly. The diffusion terms, before the
last integration by parts, are

\[
 -\varepsilon\langle w z_x^2\rangle
 +\varepsilon\langle(2w-uw'/2)z^2z_x\rangle
 +\frac\varepsilon2\langle uw'z^4\rangle.
\]

Since u_x=u z, integration of z^2 z_x gives

\[
 \langle(2w-uw'/2)z^2z_x\rangle
 =\left\langle\left(-\frac12uw'+\frac16u^2w''\right)z^4\right\rangle.
\]

The uw' terms cancel, leaving exactly the two diffusion integrals in
equation (10). This calculation requires only two derivatives of w.

The taxis integration by parts cancels the terms proportional to
u w' v_x z^3. Its remaining contribution to the z^2 coefficient is
alpha w(v-u)/2. Combining that with the direct reaction and transport
terms gives

\[
 \frac12\{uw'R+w[(3\alpha-2)u-\alpha v]\},
\]

as asserted. On R=0, substituting alpha v=1-(1-alpha)u removes w'
and gives w(u)[(2alpha-1)u-1]/2. This establishes the structural sign
claim without estimating any of the original cross terms.

The independent script encodes these identities as exact polynomials
in the independent jets u,w,w',w'',alpha,v. Every difference vanishes
coefficient by coefficient; it does not import the author's checker.

## 3. The explicit unweighted fixed box

The support conditions in (5) place every oscillation inside the flat
background u=2. Therefore u_N is positive, bounded between 53/100 and
9/4, and its excess over 53/100 is nonnegative, at most 43/25, and
supported on a set of length 1/4. The periodic Green kernel has unit
mass and maximum less than one, proving the claimed signal interval.
The distinction between raw convolution measure and normalized entropy
averages is consistent throughout.

On the oscillation support the worst gradient coefficient occurs at
alpha=9/10, u=7/4, v=24/25. It is -361/2000. On the central interval
of length 1/16, z_N^2>=N^2 sin^2(Nx)/81. Direct integration, for N>=32,
gives its normalized average at least N^2/(10368 pi). These constants
and their product have been reproduced independently with rational
arithmetic.

All derivatives of the fixed cutoffs are bounded. Thus I_N=O(N^2)
and <(z_N)_x^2>=O(N^4), with constants independent of alpha. Taking
epsilon_N=N^(-4) leaves the diffusion contribution bounded below by a
constant. The positive production is cN^2. The kernel inequality
|K'|<=K bounds both A and C uniformly, while the density outside the
oscillation support is fixed. This proves the first proposition with
one N threshold uniform over alpha in [9/10,1].

## 4. Realizing the balanced pairs for a fixed weight

For alpha in [9/10,1], r_alpha=2-1/alpha belongs to [8/9,1]. The
quantity kappa_alpha=(r_alpha-53/100)/(147/100) lies in
[323/1323,47/147]. A narrow smooth monotone cutoff rho with
kappa_0=B rho(0)<1/8 therefore gives a parameter theta_alpha strictly
between zero and one. The formula in the source then yields the
actual pointwise identity

\[
 \bar u_\alpha(0)=2,\qquad B\bar u_\alpha(0)=r_\alpha,
\]

and the whole signal is at most r_alpha, by even monotonicity. The
backgrounds and their derivatives form a uniformly bounded smooth
family as alpha ranges over its compact interval.

At those pairs the production coefficient in braces is at least
3w(2)/5. Continuity allows one fixed small amplitude and one fixed
support to retain at least 3w(2)/10 on the full perturbation support,
uniformly in alpha and N. The initial density and signal boxes follow
from positivity of B and its L-infinity contraction. The optional
O(1/N) signal estimate is also correct: one periodic integration by
parts uses the weak L1 derivative of K, so its corner introduces no
point-mass term in that first derivative.

The positive gradient production is cN^2. The diffusion terms are
bounded in absolute value at epsilon_N=N^(-4), including the term
containing w''. The remaining weighted cross term is bounded by the
exact primitive identity P'=w/u and

\[
 \langle w(u)zv_x\rangle=-\langle P(u)(v-u)\rangle.
\]

The Jensen derivative is uniformly bounded: its apparent gradient
cross term equals <log u (u-v)>, and its diffusion contribution is
O(N^(-2)). Thus the claimed strict positivity for J+G_w follows.

The extension to alpha>2/3 uses h with
1/(2alpha-1)<h<1/(1-alpha), giving r>0 and r<h. A smaller background
floor and sufficiently narrow cutoff realize this pair by the same
construction. During review, the author clarified that w must be
defined on a neighborhood of this new alpha-dependent density box.
The reviewed hash contains that correction.

## 5. Accepted scope

- The conclusion is an initial-time obstruction for actual smooth
  periodic PDE data, with finite lambda_N=N^4. The fixed boxes concern
  these initial states and their elliptic signals.
- For each fixed positive C2 density weight, the construction is uniform
  in alpha in [9/10,1]. Its cutoffs, amplitude, and N threshold may depend
  on that weight.
- The weight is independent of lambda. The argument does not exclude
  weights chosen as functions of lambda, signal-dependent gradient
  weights, or suitable time-integrated estimates.
- The sufficient N threshold is an analytic existence conclusion; no
  explicit numerical N or certified subsequent residence time is claimed.
- Local classical existence suffices. No global existence or stability
  theorem at alpha=1 is assumed.

## 6. Reproduction and source checks

Run `python independent_log_gradient_checks.py --source-dir <directory>`
where that directory contains the reviewed theory note and the author's
two verification files. If all files are placed together, omit the flag.
The output `independent-log-gradient-receipt.json` records the source
hashes, exact polynomial identities, and independently computed constants.

The source's literature descriptions were checked against the primary
arXiv pages on 2026-10-26:
[Cieslak--Fujie--Hosono, 2509.01475](https://arxiv.org/abs/2509.01475)
and [Kang--Kim--Seo, 2401.08188v5](https://arxiv.org/abs/2401.08188v5).
Their displayed abstracts and version metadata support the limited
model-and-method comparisons made in the source. No priority claim is
being certified by this review.

This is an independent AI analytic and arithmetic review. External
independent PDE review retains its separate status.
