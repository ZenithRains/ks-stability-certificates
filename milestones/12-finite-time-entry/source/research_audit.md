# Finite-time entry: research and verification record

## Accepted scope

The previous unrestricted-data coefficient bounds remain alpha <= 781/1000 in arbitrary dimension and alpha <= 161/200 in dimensions at most four. Both previous exact rational verifiers were rerun successfully, from a separate extraction of the previous archive. Their certificate counts remained 227 and 163 pieces.

This run proves two additional sufficient data classes throughout 0 < alpha < 1, for every lambda > 0 and every dimension:

1. Positive bounded Lipschitz initial data with a prescribed positive lower bound and sufficiently small spatial Lipschitz seminorm. The explicit seminorm threshold is independent of the finite initial upper bound. The amplitude need not be small. Spatial variation is controlled only until a finite entry time; local nonlinear stability takes over thereafter.
2. Positive smooth data with common coordinate period 2*pi/k satisfying k^2 > lambda*(1+alpha*M), where M=max(initial supremum,1/(1-alpha)). The variance decays, the mean recovers to one, and the solution enters the same local stability neighborhood.

These statements add spatial conditions on the data. They do not improve the unrestricted-data coefficient bounds or prove convergence of every bounded positive trajectory when alpha<1. A fixed periodic profile has two controlled extreme dilation regimes. This does not assert a frequency-band reduction for arbitrary multiscale initial data.

## Analytic proof audit

- Reaction time is tau=lambda*t. The perturbation equation has linear generator lambda^{-1}*Delta-(1-alpha)*I-alpha*B and nonlinear terms -q^2-alpha*div(q*grad Bq).
- The formula for exp(-theta*B) follows by an operator-norm absolutely integrable expansion of B^n. The bound |J_1|<=1 gives 1+sqrt(pi*theta), with no spectral-to-L-infinity inference.
- The divergence estimate retains the heat-gradient factor sqrt(lambda/tau). The local radius therefore depends on lambda. No uniformity in lambda is claimed for that radius or for the long-scale cutoff.
- The local bootstrap uses an integrable tau^{-1/2} kernel and the exact scalar integral K_0. The first-crossing argument proves the local nonlinear estimate in BUC, without a global spatial integral.
- In the gradient estimate, the contribution alpha*u*||grad v|| is combined with the coefficient -alpha*v before taking the supremum. The identity 1-2*beta*u-alpha*v+alpha*u=1-2*beta*u+alpha*(u-v) is essential. It yields D^+L<=L+2*alpha*C_d*L^2. Replacing those terms separately by an upper density bound would lose the amplitude independence.
- The Lipschitz-to-resolvent estimate uses the finite first moment of the Bessel kernel. Its first moment and gradient L1 norm are bounded by the same C_d.
- Constant logistic lower and upper comparisons are used on a finite interval. The upper comparison at the chosen terminal time is uniform over all finite initial upper bounds. The lower comparison keeps the positive initial infimum explicitly.
- At the entry time, the sup norm is at most rho/4. Small variation is not assumed or propagated forever.
- Short-period variance uses normalized cell averages, the Poincare constant k^2, and ||I-B||_{L2->L2}<=1. The mean equation keeps the variance forcing.
- Uniform convergence of the shape prevents loss of the positive mean: once the shape deviation is <=1/4, a mean <=1/4 grows at least at rate lambda/2. The reciprocal-mean equation then proves convergence to one. No unproved uniform persistence lemma is needed for this step.
- The final physical decay rate may be chosen as lambda*(1-alpha)/2 after enlarging the prefactor over a finite initial interval.

## Reaction-adapted Jensen-gap calculation

The separate note proves exact logistic dissipation for J_p=(1/p)*average(u^{-p}-(Bu)^{-p}), 0<p<=1, and for the logarithmic endpoint. In this calculation v_t=B u_t, rather than an independently imposed logistic equation for v.

The note also proves a diffusion upper bound and records the full chemotactic remainder. The additional term is not controlled by these calculations. The Jensen gaps are not used in the two accepted stability theorems.

## Verification and numerical exploration

check_identities.py independently checks five exact algebraic identities, the scalar Bessel multiplier representation by quadrature, the Jensen-gap reaction/heat/chemotactic identities on smooth one- and two-dimensional periodic states, and the scalar entry comparisons on three parameter sets.

The Bessel quadrature discrepancy was below 3e-16. The periodic identity diagnostics were below 1.4e-15. These floating-point calculations are diagnostics, not interval certificates or replacements for the analytic proofs. The example constants are conservative: the admissible gradient thresholds have not been optimized.

Two local worker processes searched logarithmic Jensen-gap candidates in dimensions one and two. These searches found candidate states for which the reaction-plus-chemotaxis contribution was positive; no general Lyapunov claim was accepted. No independent language-model subagents or external referee agents were invoked. The previous exact verifier was run concurrently in a separate local process.

## Literature and files

The bibliography includes the original Salako--Shen existence/asymptotic paper and its 2023 corrigendum. The current note assumes the bounded classical solution framework and proves its additional estimates directly. Literature priority for these additional sufficient conditions has not been exhaustively assessed.

The primary manuscript is an English amsart source. The final PDF has six pages; the separate Jensen note has two. Both compile without undefined references, overfull/underfull boxes, or LaTeX warnings. All pages were rendered; the long derivations and final pages were additionally inspected at higher resolution. Earlier manuscripts and coefficient files were not overwritten.
