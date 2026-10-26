# Independent AI review: periodic total-mass window entry

Date: 2026-10-26. Reviewer: a separate mathematical review agent.
Decision: **passed** for the stated entry criterion, equivalences, and
quantitative mean-deficit alternative. External independent PDE review
remains pending.

## Reviewed scope

The proof is `window/periodic-mass-window-entry.md`. It applies on any
fixed rectangular flat torus, in any dimension, at fixed growth rate,
alpha in [0,1], and under a specified global positive classical solution
and ceiling M. Its threshold depends on the periods. The theorem is a
conditional dynamic criterion, with no general-data coefficient increase.

## Independent derivation

1. Averaging the complete PDE removes both divergence terms. With
   m=<u>, Q=<(u-1)^2> and h=1-m, the identity h'+h=Q is exact.
   The normalized endpoint expression is therefore a positive weighted
   time average of Q. A value at most q_* supplies a time with Q<=q_*.
2. For dimensions at most three, normalized Fourier Parseval yields
   ||B(u-1)||_infinity <= sqrt(S_L Q), where
   S_L=sum_n(1+|k_n|^2)^(-2). The series converges exactly in those
   dimensions. The one-dimensional closed formula for S_L agrees with
   direct integration of the squared periodic Green kernel, including
   the factor L caused by normalized spatial averages.
3. In all dimensions, splitting the resolvent heat integral at
   ell=eta_*/(2 max(1,M-1)) bounds the short part by eta_*/2.
   Fourier Cauchy-Schwarz bounds the remaining part by sqrt(R_L(ell) Q).
   The product constant follows from
   sum_n exp(-a n^2)<=1+sqrt(pi/a); all powers of 2 and pi are consistent
   with dual frequencies 2*pi*n_j/L_j. Thus the all-dimensional q_*
   is positive and valid.
4. If two independently valid thresholds are available, their maximum
   is valid because one of the corresponding proofs applies. The
   rational one-dimensional coefficient 8/13 is also valid from the
   verified strict upper bound S_(2*pi)<13/8.
5. The signal-entry and local-basin theorems give uniform convergence
   from Q<=q_*. Waiting times and exponential rates have been converted
   from physical time to reaction time correctly.
6. If a trajectory does not stabilize, Q>q_* holds at every time.
   Integrating the scalar balance gives limsup m<=1-q_*.
   This proves the asserted equivalence between stabilization and
   limsup m=1. Stabilization also makes every fixed-length endpoint
   window tend to zero, proving the fixed-length window equivalence.

The word variance was replaced by mean squared error before freezing,
because Q is measured relative to one and the mean need not equal one.
This was a terminology correction, not a change to the formulas.

## Limits checked

The thresholds depend on the compact domain. In one dimension S_L grows
as L/4, so the proof does not infer a whole-line uniform bound from a
large-interval spatial mean. A compactly supported nonzero perturbation
has vanishing normalized squared average on longer and longer circles
while retaining a nonzero local signal. The note states this obstruction.

## Finite replay

The author's standard-library checker was rerun successfully.
`check_windows_independently.py --scope periodic` separately reconstructs
the full-PDE zero mode using rational coefficients with nonzero complex
phases. It recomputes the Green norm bound with cutoff 8 rather than the
author's cutoff 32 and bounds the complete remaining tail by its integral.
It confirms 8/5<S_(2*pi)<13/8. These finite checks support the algebra
and series bound; the all-dimensional PDE theorem is covered by the
analytic review above. Source bindings are in
`independent-periodic-window-receipt.json`.
