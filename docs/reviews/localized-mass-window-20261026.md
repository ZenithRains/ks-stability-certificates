# Independent AI review: whole-line localized mass-window entry

Date: 2026-10-26. Reviewer: a separate mathematical review agent.
Decision: **passed** for the stated conditional convergence theorem and
its non-entry alternative. External independent PDE review remains pending.

## Reviewed scope

The proof is `localized-window/localized-mass-window.md`. It concerns the
one-dimensional whole-line parabolic-elliptic equation, a fixed positive
growth rate, alpha in [0,1], and a global positive classical solution
with a specified ceiling M. A global bound is assumed at the endpoint
alpha one. The criterion is a sufficient full-PDE trajectory certificate;
it supplies no new general-data coefficient record.

## Independent derivation

1. With v_xx=v-u, differentiating D=v^2-v_x^2 gives D_x=2u v_x.
   The kernel e^{-|x|}/2 gives |v_x|<=v, so D lies in [0,M^2].
   Both the factor one half in the taxis flux and the positive range
   of D are essential and are correct.
2. The direct resolvent identity B_R f_xx=(B_R f-f)/R^2 gives
   h_R'+h_R=B_R((u-1)^2)-F_R with exactly the sign and coefficient
   displayed in the proof. Because two numbers in [0,M] differ by at
   most M, and similarly for D, the bound C/R^2 has no missing factor two.
3. The integrated endpoint relation has a plus sign in front of the
   integral of F_R when solving for the integrated squared error.
   Kernel domination B_R>=B/R holds precisely for R>=1. Multiplying the
   localization error by R produces C/R in the final budget, as stated.
4. The bound on v_tau uses the full PDE and the L1 norm of the derivative
   kernel, which equals one. It requires no bound on u_x. The resulting
   temporal Lipschitz constant K is valid uniformly over alpha in [0,1].
5. A terminal deviation at one fixed spatial point persists backward
   for a quantitatively positive interval. Jensen's inequality for B
   converts it into a lower bound on the time integral of B((u-1)^2).
   The proof keeps the same spatial point throughout that integral and
   takes an approximating sequence only at the terminal supremum.
   There is no interchange of supremum and time integration.
6. The exact expression for Psi and its a^3/(16K) lower bound are correct.
   The latter uses a<=1, K>=3 and T>=a/(2K). The displayed scale choice
   in the non-entry alternative leaves the claimed positive margin.
7. The signal threshold is inherited from the prior local-basin and
   signal-entry theorems. Their waiting time is a physical-time statement;
   multiplying by lambda gives the stated reaction-time waiting bound.
   The global ceiling M ensures the bound during the additional interval.

The regularity statements can be read distributionally before applying
the smoothing resolvent, then at positive times classically. BUC
continuity handles the initial endpoint. No integration over an infinite
constant density is used.

## Limits checked

The center witnessing the non-entry budget may change from one window
to the next. The proof explicitly retains this quantifier. Its positive
increment cannot be telescoped along one fixed center without a further
argument. Consequently neither finite total occupation of growth states
nor unconditional stabilization is concluded.

## Finite replay

`check_windows_independently.py --scope localized` reconstructs the
complete divergence-form PDE from rational Fourier coefficients with
nonzero phases and checks the localized identity at every generated
mode for 27 combinations of profile, parameters and coarse scale. It
also checks the resolvent scaling independently. This finite replay is
an algebraic cross-check; the continuum implication rests on the proof
review above. Source bindings are in
`independent-localized-window-receipt.json`.

An initial description of the author's checker overstated its scope by
including resolvent scaling; the description was corrected before this
review was frozen. No mathematical change was required.
