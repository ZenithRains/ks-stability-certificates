# Independent AI review of the finite-time Fourier certificate

Date: 2026-10-16. Review scope: the fixed one-dimensional periodic trajectory
with alpha = 9/10, lambda = 100, period pi, and
u(0,x) = 7/10 + (133/200) cos(2x). Spatial norms and integrals use normalized
periodic measure. This is a mathematical and arithmetic AI review, separate
from an external independent PDE review.

## Decision

The full-PDE finite-time claims pass the independent derivation and arithmetic
review described below:

- The fundamental cosine coefficient A has A'(t) < 0 on [1/100, 1/20].
- E(t) = (1/2) average (u(t)-1)^2 has E'(t) < 0 on [3/200, 1/20].
- E(1/20) < E(0)/2.
- At t = 1/50, E'(t) < -1, A'(t) < -5, and the mean density increases.

At t = 0, E'(0) > 0. Thus the initial connected episode of positive energy
growth ends before t = 3/200. The claims concern this trajectory and the
displayed intervals. They do not establish a uniform lifetime bound over all
positive initial states or monotonicity of every diagonal Fourier energy.

The integrated program corrects the opening docstring to the reviewed spatial
mode bounds 36/72. This editorial change preserves every calculation.

## Reviewed files and locking

The reviewed author files have the following SHA-256 values:

| File | SHA-256 |
| --- | --- |
| validate_lifetime.py | 181f1d682d90bff3b19506ac5f95e5a0ba32f426c843ecd7cf4a4f7d24acd098 |
| research_note.md | cd48b4f01429128498eb02c6cc825eafa77a4dd2885ee0918737b83f42b0961d |

The review directory retains snapshots of these files and the receipt. Changes
to alpha, the approximation parameters, or the asserted initial-data class
require a separate review. A correction to the docstring changes the source
hash without changing the verified calculations.

## Independent PDE derivation

Use tau = 100 t, epsilon = 1/100, K = (I-d_xx)^(-1), and write the equation as

    u_tau = epsilon u_xx - alpha (u (Ku)_x)_x + u - u^2.

The positive smooth initial density is bounded above by 273/200. The expanded
equation and the scalar maximum principle give 0 < u <= 10, and positivity of
K gives 0 <= Ku <= 10. These bounds give the required global periodic classical
solution by the usual one-dimensional elliptic/parabolic continuation argument.

Let p be the finite polynomial path, r = p_tau - F(p), w = u-p, z = Kw, and
v = Ku. Independently expanding the difference gives

    w_tau = epsilon w_xx - alpha (w v_x + p z_x)_x
            + (1-u-p)w - r.

Multiplication by w, followed by v_xx = v-u and z_xx = z-w, gives exactly

    (1/2)(||w||_2^2)_tau
      = -epsilon ||w_x||_2^2
        + average [1-(1-alpha/2)u-(1-alpha)p-alpha v/2] w^2
        -alpha average p w z -alpha average p_x w z_x -average w r.

Because alpha lies in (0,1), the terms involving u and v in the square bracket
are nonpositive. Using ||K||_(2->2) <= 1 and ||d_x K||_(2->2) <= 1/2 yields

    (1/2)(||w||_2^2)_tau
      <= [1+||p||_infinity+(alpha/2)||p_x||_infinity] ||w||_2^2
         + ||w||_2 ||r||_2.

This derivation uses neither positivity of p nor an estimate for u_x. The
author's per-step Gronwall comparison and e^(Lh) <= 1/(1-Lh), for Lh < 1,
are valid. The resulting end-of-step bound also bounds every time in that
step. It includes the infinite Fourier tail of u.

The independently derived energy derivative is

    D(u) = -epsilon average u_x^2 -(1-alpha/2) average u^3
           -(alpha/2) average u^2 Ku + 2 average u^2 - average u.

For its diffusion term,

    -epsilon average (u_x^2-p_x^2)
      = 2 epsilon average p_xx w - epsilon average w_x^2
      <= 2 epsilon ||p_xx||_infinity ||w||_2.

The remaining polynomial and nonlocal terms have exactly the one-sided
L2 error constant used in the program. In particular,

    u^2 Ku-p^2 Kp = (u^2-p^2)Ku+p^2 K(u-p),

and Ku <= 10 with L1 contractivity of K gives the displayed nonlocal constant.
Therefore a small L2 path error suffices for an upper bound on D(u), even
though an absolute two-sided bound for the diffusion contribution would not
follow from L2 error alone.

For the fundamental Fourier output, the symmetric quadratic multiplier is
uniformly bounded by 1+2 alpha. Cauchy-Schwarz on the complete Fourier
convolution gives the author's coefficient-derivative error bound. The mean
derivative follows from c_tau = c-average u^2. The positive factor 100
converts all tau derivative signs and thresholds into physical time correctly.

## Arithmetic and program review

The reviewed path uses |n| <= 36 at physical frequencies 2n, time degree 12,
and 100 steps of tau length 1/20. The following points were checked directly:

- The integer Taylor recurrence has the correct linear and symmetrized
  quadratic PDE coefficients. Its denominator clears every coefficient.
- The residual includes all generated spatial modes |n| <= 72 and all time
  degrees <= 24. Higher modes of the residual vanish exactly; higher modes
  of the true solution are handled by the PDE error estimate.
- The approximate path is continuous across step interfaces. Initial rounding
  and subsequent upward rounding of error bounds are included.
- Fourier coefficient absolute sums bound the normalized L2 and uniform
  norms used in the estimates.
- The interval energy polynomial is computed from (p-1)F(p), before adding
  the residual to recover p_tau. It is therefore the required D(p), not the
  derivative of the approximate-path energy substituted in its place.
- A polynomial's constant coefficient plus its positive higher coefficients
  is a valid upper bound on [0,1]. The selected step slices cover precisely
  the asserted closed time intervals, including their endpoints.

The frozen program was replayed successfully. Representative rigorous bounds
reported as decimals are ||u-p||_2 <= 1.226844e-13 at t = 1/50 and
||u-p||_2 <= 1.558506e-6 at t = 1/20. At the final time,

    E(p) = 0.0524967073546...,
    |E(u)-E(p)| <= 0.000003830938,
    E(0)/2 = 0.077778125.

Exact comparisons, rather than these rounded decimal summaries, determine
acceptance.

An additional independent script, independent_fourier_jets.py, uses the
unsymmetrized physical-time PDE convolution and verifies

    E(0)   = 24889/160000,
    E'(0)  = 349699/200000,
    E''(0) = -1051410855509/13600000000,
    A'(0)  = 532/125,
    A''(0) = -1319734927/2125000.

The initial jet calculation is independent of the author's Taylor recurrence
and agrees with the manuscript. Its receipt is independent-fourier-jets.json.

## Integrated file mapping

The author files and independent jet replay are preserved in
`verification/dynamics-20261016/fourier/`. The integrated validator has SHA-256
`d68ebecde61ad2f449f22203fedeeca7f9c5efabd6a727d70efec125ea54ccd7`. Its sole change from the reviewed snapshot is the mode-count docstring correction. The research note retains the reviewed content.
