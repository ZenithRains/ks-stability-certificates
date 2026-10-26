# Stationary rigidity and the curvature cost of a nonconstant state

For reaction time $\tau=\lambda t$, the stationary equation is

$$
0=\lambda^{-1}\Delta u-\alpha\nabla v\cdot\nabla u
 +u[1-(1-\alpha)u-\alpha v],\qquad v=(I-\Delta)^{-1}u.
$$

The [full proof](../verification/dynamics-20261026/steady/steady-rigidity-and-curvature.md)
establishes three structural results:

1. Setting the density diffusion coefficient to zero, every positive
   classical steady state on an arbitrary flat torus is $u=v=1$, for
   $0\le\alpha\le1$. The same rigidity holds on the real line for
   $C^1$ states with a positive lower bound and finite upper bound.
2. At finite $\lambda$, every nonconstant positive periodic steady state
   with $0<\alpha<1$, in every dimension, must satisfy
   $$
   \left\|\frac{\Delta u}{u}\right\|_\infty
   \ge\frac{\lambda(1-\alpha)}\alpha,g(\alpha,\lambda)
   \ge\frac{\lambda(1-\alpha)^2}\alpha,
   $$
   where $g=\min_{s\ge0}\{s/\lambda+1-\alpha+\alpha/(1+s)\}$.
3. If a positive periodic stationary density and its signal share a
   maximum point and a minimum point, then $u=v=1$ for every
   $\lambda>0$ and $0\le\alpha\le1$.

The zero-diffusion periodic proof evaluates the equation at signal
extrema. On the whole line, an auxiliary spatial gradient flow turns the
stationary equation into a scalar logistic equation with ordered signal
values. At finite growth, signal and density extrema give two amplitude
bounds; the exact stationary quadratic-energy identity then forces the
displayed curvature cost.

At fixed $\alpha<1$, a hypothetical nonconstant periodic stationary family
at large growth must develop relative Laplacian of order $\lambda$ or
larger. Time-dependent entire trajectories and such increasingly curved
families remain separate possibilities. These statements concern steady
states and do not assert convergence of arbitrary trajectories.

The [algebra replay](../verification/dynamics-20261026/steady/verify_steady_algebra.py)
checks the exact polynomial identities. The
[independent AI review](../docs/reviews/steady-20261026.md)
checks the auxiliary flow, endpoint, extrema arguments and energy proof.
External PDE review is pending. Reconstructed and strengthened on
2026-10-26 from the preceding October 16 research round.
