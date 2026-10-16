# Independent AI review of the parameter and initial-data extension

Date: 2026-10-16. This reviews the extension of the fixed Fourier trajectory
certificate to coefficients approaching 1 and nearby initial data. The
full-PDE error proof in fourier-review.md is assumed and was independently
derived there. This is an AI mathematical and arithmetic review; external
independent PDE review remains a separate activity.

## Decision and exact scope

The following statement passes review. On the one-dimensional circle of
length pi, with normalized norms, lambda = 100, r = 10^(-16), and

    u_ref = 7/10 + (133/200) cos(2x),

every alpha in [1-r,1] and every smooth real periodic initial density with

    0 < u0 <= 2,   ||u0-u_ref||_2 <= r

has a classical solution on [0,1/20] satisfying

    E(1/20) < E(0)/2,
    E'(t) < -1 on [1/50,3/100],
    A'(t) < -1 on [1/100,3/100],

where E=(1/2) average (u-1)^2 and A=2 average u cos(2x).

For the smooth initial data in the open normalized H1 ball

    ||u0-u_ref||_H1 < r,

positivity and the upper bound 2 follow automatically. Moreover E'(0)>1.
Thus this open family starts with increasing energy and subsequently has the
certified interval of decreasing energy and factor-one-half net contraction.

The larger L2 class itself does not imply positive initial energy derivative:
high-frequency perturbations can have a large negative initial diffusion
contribution. This distinction is correctly retained in the manuscript.

The endpoint alpha=1 assertion is a finite-time statement. These results do
not change the general-data coefficient record or prove global convergence.

## Reviewed hashes and replay

| File | SHA-256 |
| --- | --- |
| validate_lifetime_parameters.py | a56a9ada19a3f65015c500215f048f810955e945bd365fb271d529a21973771e |
| parameter_neighborhood.md | 4638fa0fd33c1f2643deda6a38c44f4fd28a2a9e74c199cb6e69fde8e6e2f059 |

The endpoint-interval run was independently replayed using alpha center 1,
initial radius r, and parameter radius r. All exact fields in the resulting
receipt agree with the author's receipt; elapsed time is excluded from that
comparison. The final upper energy is less than 0.068376, while half the
actual initial energy is bounded below by (24889/160000-r)/2 > 0.07777812.

The interval improvement from mere negative signs to the displayed bounds
below -1 was checked directly against the rational per-step certificate
fields. The same rational checks pass the supplied fixed-alpha 99/100 and
999/1000 receipts. The endpoint-interval run, rather than those two separate
sample values, supplies the uniform approach-to-1 assertion.

## Independent checks of the new PDE estimates

For alpha <= 1, the expanded equation at a positive maximum gives
M_tau <= M. Hence u0 <= 2 implies

    u(tau) <= 2 exp(5) <= 2(20/19)^100 < 512

throughout 0 <= tau <= 5. The last inequality is rationally checked. This
finite-time upper bound has no singular factor 1/(1-alpha). Positivity and
the bound give classical continuation throughout the certified interval.

If the polynomial path is built at alpha0 but the PDE coefficient is alpha,
their vector fields differ by

    -(alpha-alpha0) d_x[p (Kp)_x].

Given ||p||_infinity, ||p||_2 <= P and ||p_x||_infinity <= P1, the multiplier
bound ||d_x K||_(2->2) <= 1/2 and (Kp)_xx=Kp-p give

    ||d_x[p(Kp)_x]||_2 <= P P1/2 + 2P^2 = S.

Thus adding delta S to the residual is valid for |alpha-alpha0| <= delta.
The same forcing changes D_alpha(p) by at most delta(P+1)S and its
fundamental cosine derivative by at most 2 delta S. The program includes
both additions, including the per-step interval calculations. The L2 error
constant uses alpha's upper endpoint; the one-sided energy-transfer constant
uses the worst permitted endpoint of each nonnegative coefficient. These
choices remain valid at alpha=1.

The initial L2 radius is added to the exact rounding error. Since
sqrt(2 E(u_ref)) < 1,

    E(u0) >= E(u_ref) - r.

The final energy comparison in the program therefore proves contraction
relative to each actual initial datum's own energy, rather than merely to
the reference state's energy.

## Independent H1 initial-growth check

For period pi and normalized norms, Fourier Cauchy-Schwarz gives

    ||w||_infinity <= sqrt(sum_n 1/(1+4n^2)) ||w||_H1
                    <= sqrt(2) ||w||_H1.

The last estimate follows from sum_(n>=1) n^(-2) <= 2. Thus an H1 perturbation
of size r keeps u0 strictly positive and below 2.

The reference D_alpha(u_ref)=dE/dtau is increasing and affine in alpha; its
value at alpha=9/10 is 349699/20000000. For u0=u_ref+w, integrate the gradient
cross term by parts to obtain

    -epsilon average (u0_x^2-u_ref_x^2)
      = 2 epsilon average u_ref_xx w - epsilon ||w_x||_2^2.

With both densities bounded by 2, the absolute coefficient for the remaining
nonlinear and lower-order energy terms is at most 21 times ||w||_2: the
cubic and nonlocal terms together contribute at most 12, the quadratic
term at most 8, and the linear term at most 1. Since
||u_ref_xx||_infinity < 3 and epsilon=1/100, the complete linear error is
less than 21.06 ||w||_2, hence is bounded by the manuscript's 28 ||w||_2.
It follows that

    D_alpha(u0) >= 349699/20000000 - 28r - r^2/100 > 1/100.

Multiplication by 100 gives the claimed E'(0)>1 in original time. This
argument does not require a bound on the second derivative of the
perturbation; its H1 bound supplies exactly the needed negative square term.
