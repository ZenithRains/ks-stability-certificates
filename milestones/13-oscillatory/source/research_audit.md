# Signal entry and oscillatory perturbations: research record

## Accepted statements and scope

The unrestricted-data coefficient bounds inherited from the preceding work remain alpha <= 0.781 in every dimension and alpha <= 0.805 in dimensions at most four. They have not been enlarged in this run. The new analytic results apply throughout 0<alpha<1, with explicit spatial or entry assumptions.

1. **Signal-only entry.** For a trajectory bounded by M>=1/(1-alpha), small ||Bu(t0)-1||_infinity suffices for exponential stabilization. No density-gradient or signal-gradient smallness is imposed. If the signal deviation is epsilon, a short interval of length epsilon^(2/3) produces a density deviation bounded by C epsilon^(1/3). The constant depends on d, lambda, alpha, M. Nonnegative initial densities may vanish.
2. **A weak neighborhood of a stable trajectory.** If u0-U0=r0+div F0 with the sum of the two L-infinity norms sufficiently small, and the family has a fixed upper bound, then u0 stabilizes whenever the reference solution U stabilizes. The smallness depends on a finite entry time of U. Pointwise oscillation amplitude need not be small. The proof uses only a short-time heat estimate and a finite-time mild-solution dependence bound.
3. **Modulated oscillations.** For a bounded Lipschitz stable reference f and a smooth periodic mean-zero g>=-1, f(x)[1+g(kx)] stabilizes for sufficiently large k. The background can be nonperiodic. Its initial density may contain zeros. A periodic corrector makes the weak perturbation norm O(1/k).
4. **Periodic entropy criterion.** Nonzero nonnegative periodic data stabilize if alpha^2*lambda*c(k)^2<4, with c(k)=1/2 for k<=1 and c(k)=k/(1+k^2) for k>=1. The simple condition k^2>=alpha^2*lambda/4 suffices, including equality. This improves the preceding amplitude-dependent short-period condition. For alpha^2*lambda<16 every period is covered. No literature-priority claim is made for this spectral refinement.
5. **Moment inequality.** Two Cauchy--Schwarz inequalities retain explicit positive quadratic terms in the variance and the resolvent covariance; the complete expression is Proposition 6.1 of the manuscript (numbering subject to compilation).

## Proof checks

- Original time t is used in the mild estimates. Reaction time tau=lambda*t appears only in the recalled slow-reference argument. Both conversions preserve the rate lambda*(1-alpha)/2.
- q_t=[Delta-lambda*(1-alpha)-alpha*lambda*B]q-lambda*q^2-alpha*lambda*div(q grad Bq) is expanded directly.
- The Bessel-J1 representation of exp(-theta B) is justified by an operator-norm absolutely integrable series. Its L-infinity estimate is not inferred from a Fourier spectral gap.
- In the local bootstrap, one exponential factor in the quadratic term is discarded to bound the convolution by an integrable kernel. The resulting K0 is the exact scalar integral displayed in the manuscript.
- A preserved upper bound M is sufficient in the initial layer. Positivity of the initial infimum is not used in either perturbation theorem. The global bounded nonnegative solution framework is assumed/standard under alpha<1.
- The signal entry estimate uses q0=(I-Delta)z0 and ||Delta exp(s Delta)||<=d/s. The powers epsilon/s and sqrt(s) are balanced at s=epsilon^(2/3). This avoids an unjustified pointwise inverse-elliptic estimate.
- The bounded-primitive estimate uses a distributional identity only after heat regularization. It does not assume that the vector field F0 has small derivatives.
- The initial-layer comparison has two bounded solutions; the flux constant is 4*alpha*lambda*c_d*C_d*M^2 and the reaction constant is 2*lambda*M*(1+M). Signal-only entry compares with the constant 1 and uses half these bounds.
- The finite-time continuous-dependence estimate uses the kernel a1*(t-s)^(-1/2)+b1. The chosen exponential weight makes its integral <=1/2. It is finite on each reference entry interval but can be very large.
- In f(x)g(kx)=div[f(x)Psi(kx)/k]-(grad f).Psi(kx)/k, the second term is retained. The result is not restricted to globally periodic data.
- Periodic nonzero nonnegative solutions are strictly positive at each fixed positive time. Compactness of the cell legitimizes the logarithmic entropy at that time. Uniform persistence is not used to start the estimate.
- The mean Fourier mode is absent from grad B but retained in the reaction term ||u-1||_2^2. No zero-mean assumption is imposed on u-1.
- The periodic energy first gives integrability of ||u-1||_2^2, then time continuity gives its convergence, spatial Holder continuity gives uniform convergence, and the local lemma supplies the stated exponential rate.
- The moment inequality uses M3 >= M2^2/m and <u^2 v> >= <uv>^2/m. The identity <uv>=m^2+S has S>=0 by positivity of B on L2. Neither bound uses the pointwise upper amplitude.

## Verification and execution

`verify.py` launches two local worker processes. There are no independent language-model subagents and no external referee agents in this run.

One worker verifies the moment expansion symbolically and checks the exact variance identity on 27 positive trigonometric states with rational Fourier coefficients and rational alpha, lambda, and squared frequencies. All quantities are exact Fractions. These examples audit the algebra; the all-state proof is the analytic Cauchy--Schwarz argument.

The second worker checks the corrector identity and spectral factorization symbolically, checks 12 finite-time kernel constant examples, and independently checks the scalar Bessel representation with 45-digit quadrature. The maximum quadrature discrepancy was approximately 8.8e-47. Quadrature is a diagnostic, not the proof of the operator representation.

An initial verifier assertion compared two symbolic expression trees rather than their simplified difference; it was changed to a zero-difference check. This was a verifier implementation issue, with no change to the mathematical identity.

## What remains unresolved

For a general positive bounded trajectory with alpha<1, this work does not establish liminf ||v(t)-1||_infinity=0. It proves that this recurrence would suffice, and gives several data classes for which entry occurs. Neither the bounded-primitive hypothesis nor the high-frequency hypothesis follows automatically from boundedness.

A generic heat decomposition illustrates the remaining scale tradeoff. For an arbitrary bounded f, ||grad exp(R Delta)f|| is bounded by C M/sqrt(R), while a bounded primitive of f-exp(R Delta)f has a bound of order M sqrt(R). Taking a large smoothing radius decreases the slow-background gradient but does not make the remainder's primitive small. Actual evolution must supply more information than this static decomposition.

The Jensen-gap chemotactic remainder from the preceding note has not been given a new sign estimate here. No new Lyapunov monotonicity claim is made for it.

## Literature and artifacts

The existence/asymptotic reference of Salako--Shen (2017) and its 2023 corrigendum were checked against their publisher entries. Recent related works returned by the literature search concern different sensitivities or fractional/fully parabolic systems and were not used as proofs for the present model. Priority for the new sufficient data classes has not been exhaustively assessed.

The manuscript is an English amsart source. It contains complete analytic proofs of the entry, perturbation, modulated-data, periodic, and moment statements. The compiled PDF was rendered and visually inspected. The final build is checked for unresolved references and overfull or underfull boxes. Previous manuscripts and certificates were not modified.
