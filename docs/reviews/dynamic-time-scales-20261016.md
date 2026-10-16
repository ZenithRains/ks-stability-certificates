# AI integration review of the dynamic time-scale constraints

Date: 2026-10-16. The integrating agent independently rederived the
time-scale note written by the parallel lifetime researcher. The results
apply to the domains and conditional bounds stated in the note. External
independent PDE review remains pending.

## Checked conclusions

1. Solving the spatially constant logistic equation gives the exact entry
   time. Iterating a hypothetical uniform finite-step contraction along
   backwards logistic preimages forces power growth of the scalar energy
   as density tends to zero. Bounded and reverse-KL errors fail that test;
   the example $(c-1)^2/c$ satisfies the stated scalar derivative identity.
2. The Fourier symbol is
   $s+\lambda(1-\alpha)+\alpha\lambda/(1+s)$. Minimizing over $s\ge0$
   gives the two branches of $\gamma$. Direct testing of the complete
   perturbation equation gives both cubic terms in the displayed energy
   identity. Their absolute values sum to at most
   $\lambda\|u-1\|_\infty\langle(u-1)^2\rangle$, proving the
   conditional local $L^2$ decay bound. This argument has the stated
   periodic scope and assumes the uniform tube throughout the interval.
3. At a maximizing signal point, the exact equations give
   $v_t=v-u+\lambda(v-\mathcal Q)$. Under the common density ceiling
   and fixed positive reaction-gap margin, the maximum-envelope derivative
   satisfies $V'\ge V-M+\lambda g$. Solving this scalar inequality and
   using $V\le M$ yields the displayed residence budget. The budget is
   conditional on both bounds persisting and is distinct from a computed
   trajectory exit time.
4. Spatial integration gives
   $m'=\lambda[m(1-m)-\sigma^2]$. Dividing by $m$ proves the signed
   occupation identity, its consecutive-residence bound, and the total
   bad-time inequality with the negative residual retained. Mean recovery
   can compensate repeated bad episodes, so the signed identity supplies
   exactly the limited occupation conclusion stated in the note.

The conditional comparisons have no claim of invariant neighborhoods or
global entry. The scalar low-density delay is explicitly separated from
positive entropy production. The original reviewed source is retained in
`verification/dynamics-20261016/constraints-review/lifetime-obstructions.md`.

Reviewed source SHA-256: `34b032beb4ec474477a62080332ed80fd9eaa81309c11f59bac9b6b6d8783c2f`.
