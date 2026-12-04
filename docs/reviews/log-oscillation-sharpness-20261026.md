# Independent AI review: sharp logarithmic-oscillation coefficient

Date: 2026-10-26. Reviewer: a separate mathematical review agent.
Decision: **passed** for optimality of the stated universal instantaneous
coefficient and for the initial-growth construction when c_L<0.
External independent PDE review remains pending.

## Scope

The reviewed source is `budget/log-oscillation-sharpness.md`.
It considers a fixed one-dimensional circle, each fixed epsilon >= 0,
and 0<alpha<1. The initial density range [m,M], with 0<m<M, can be fixed
before constructing the datum. The result concerns the initial right
derivative of log(max u/min u). It gives no necessary condition for
eventual convergence and does not claim nonconvergent trajectories.

## Independent checks

1. **Correct orientation of the kernel optimizer.** With witnesses
   x_0=0 and x_1=L/2, H(y)=K_L(x_1-y)-K_L(x_0-y) has zero integral and
   positive-part integral kappa_L. An indicator of {H>0} maximizes
   the desired signal difference v(x_1)-v(x_0). This optimizer initially
   puts high density near x_1, so the subsequent reversal of the density
   at the two witnesses is essential and is handled explicitly.

2. **Smooth approximation with prescribed plateaus is feasible.**
   Let g be a smooth [0,1]-valued approximation to that indicator in L1.
   Choose two smooth cutoffs theta_0 and theta_1 with disjoint small
   supports around the witnesses, each equal to one near its witness.
   The concrete formula
   \[
   f=(1-\theta_0-\theta_1)g+\theta_0
   \]
   remains in [0,1], equals one near x_0, and equals zero near x_1.
   Its L1 change from g is bounded by the sum of the two support lengths.
   Since H is bounded on the fixed circle,
   \[
   \left|\int H(f-\mathbf1_{\{H>0\}})\right|
   \le\|H\|_\infty
        \|f-\mathbf1_{\{H>0\}}\|_1.
   \]
   Approximation error and support sizes can therefore make this loss
   smaller than any prescribed rho>0. The reversal at the witnesses
   imposes no positive lower bound on the loss. The source assumes no
   bound on the initial derivative norms, which would have changed this
   conclusion.

3. **The density range is preserved exactly.** Setting
   u_0=m+(M-m)f keeps the entire density in [m,M]. The two plateaus attain
   the endpoints, so the true maximum and minimum are M and m. Both
   u_x and u_xx vanish at the witnesses. All data are smooth, positive,
   and periodic, so local classical evolution is available for fixed
   positive epsilon and for the smooth transport equation at epsilon zero.

4. **Evaluation uses the full PDE.** At time zero and at either witness,
   diffusion and the first-order transport derivative vanish exactly.
   The difference of logarithmic time derivatives is
   \[
   -(1-\alpha)(M-m)+\alpha[v_0(x_1)-v_0(x_0)]
   \ge(M-m)(-c_L-\alpha\rho).
   \]
   This identity is valid for every fixed epsilon >= 0 using the same
   initial profile. No small-diffusion limit or finite-mode evolution
   replaces the full PDE.

5. **The Dini direction is correct.** Put
   g(t)=log u(t,x_0)-log u(t,x_1). At all small positive times one has
   omega(t)>=g(t), and equality holds at time zero. Thus
   \[
   \liminf_{t\downarrow0}
   \frac{\omega(t)-\omega(0)}t\ge g'(0).
   \]
   This proves the lower right Dini bound in the source. It does not
   require either witness to remain a density extremizer after time
   zero. The upper right Dini derivative is at least the lower one.

6. **Sharpness and initial growth have the stated quantifiers.** For
   any proposed larger universal coefficient c_tilde>c_L, taking
   rho<(c_tilde-c_L)/alpha makes the derived lower Dini bound strictly
   larger than -c_tilde(M-m), contradicting that universal upper bound.
   If c_L<0, the choice rho<-c_L/alpha gives a strictly positive lower
   right derivative. By the definition of liminf, omega(t)>omega(0)
   for every sufficiently small positive time. When c_L=0, the argument
   excludes every positive universal coefficient; it does not assert
   positive initial growth at the boundary.

## Relationship to the positive theorem

The companion theorem's exact kernel coefficient was reviewed separately.
This construction shows that the corresponding logarithmic-oscillation
estimate is also optimal over all smooth initial profiles, even at any
fixed density diffusion and fixed density range. It leaves open stronger
functionals, later-time contraction, and eventual stability outside that
instantaneous criterion. The source preserves these distinctions.

This increment needs analytic approximation and Dini reasoning, rather
than numerical sampling. The proof and this review are bound in
`sharpness-review-source-hashes.json`.
