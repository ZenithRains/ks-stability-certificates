# Independent sign and localization review of the positive-potential criterion

Reviewer: Codex AI radial-kernel agent. The positive-potential criterion and checker were proposed by a different collaborating AI agent. The derivative, localization and scaling identities below were derived separately. External mathematical review has status `pending`.

Review target: `docs/contract-potential-1d.md` and `checker_potential_1d/`, 2026-10-15.

The analytic criterion is valid for the normalized whole-line parabolic–elliptic logistic Keller–Segel equation, every positive growth rate, and global bounded classical solutions with BUC positive-infimum initial density. On an eventual rectangle, its strict joint inequality and corrected signal-gradient inequality imply uniform exponential stabilization.

Write $q=u-1$, $z=v-1=Bq$ and $\gamma\ge0$. The positive quadratic addition is $\gamma\int qBq/2$. With a fixed exponential translation weight $\phi$, the exact identities are

$$\int\phi qz=\int\phi\{(z')^2+z^2\}-\frac12\int\phi''z^2,$$

$$\frac d{dt}\frac\gamma2\int\phi qz
=\gamma\int\phi zq_t+\frac\gamma2\int wq_t,
\qquad w=B(\phi q)-\phi z,$$

$$(I-\partial_x^2)w=2\phi'z'+\phi''z.$$

Since $\phi''\le\varepsilon^2\phi$, the localized pair is nonnegative and bounded above by $(1-\varepsilon^2/2)^{-1}\|q\|_\phi^2$. The density entropy has positive lower and finite upper quadratic bounds. Their sum is therefore comparable to $\|q\|_\phi^2$, uniformly in the translation center.

Substituting $q_t=q''-\alpha\lambda(uz')'-\lambda uq$ gives the principal additional derivative

$$\begin{aligned}
\gamma\int\phi zq_t={}&-\gamma\int\phi q'z'
+\gamma\alpha\lambda\int\phi u(z')^2
-\gamma\lambda\int\phi uqz\\
&-\gamma\int\phi'zq'
+\gamma\alpha\lambda\int\phi'uzz'.
\end{aligned}$$

The reaction term has negative sign. Consequently the joint dissipation polynomial has the positive term $\gamma s(s-1)(r-1)$. The elliptic multiplier term contributes $-\lambda\int\phi G'(v)(z')^2$ after the joint inequality is inserted. The one-dimensional cancellation is

$$\int\phi u(z')^2=\int\phi v(z')^2+\frac13\int\phi'(z')^3.$$

Thus the corrected gradient margin is exactly $G'(r)-\gamma\alpha r>0$. The remaining cubic flux has absolute value at most $\varepsilon\|v'\|_\infty\|v'\|_\phi^2/3$ before its fixed coefficient is included.

The additional diffusion term obeys

$$-\int\phi q'z'=-\int\phi\{(z')^2+(z'')^2\}-\int\phi'z'z''.$$

Its last term is absorbed by part of the negative second-derivative square and an $O(\varepsilon^2)\|z'\|_\phi^2$ remainder.

Testing the commutator equation with $w/\phi$ gives

$$\|w\|_{\phi^{-1}}+\|w'\|_{\phi^{-1}}
\le C\varepsilon(\|z\|_\phi+\|z'\|_\phi).$$

Integration by parts in $\int wq_t$ produces a quadratic error bounded by

$$C\varepsilon(\|q'\|_\phi+\alpha\lambda M\|z'\|_\phi+\lambda M\|q\|_\phi)
(\|z\|_\phi+\|z'\|_\phi).$$

All principal density-gradient, signal-gradient and reaction margins are strictly positive. Young's inequality absorbs these errors for sufficiently small fixed $\varepsilon>0$. The weight fluxes from the local entropy and elliptic multiplier satisfy the same estimates. Hence the translated weighted energies decay exponentially with a rate independent of their centers. Uniform positive-time regularity and the Bessel convolution bounds give the stated uniform density and signal decay.

For a smaller coefficient $\alpha_{\rm actual}=\theta\alpha_0$, scale $\gamma_{\rm actual}=\theta\gamma$ and $G_{\rm actual}=\theta G$. The joint dissipation is $(1-\theta)R+\theta J$, and the gradient remainder is

$$G_{\rm actual}'-\gamma_{\rm actual}\alpha_{\rm actual}r
=\theta(G'-\gamma\alpha_0r)+\theta(1-\theta)\gamma\alpha_0r.$$

Convexity gives $R\ge0$, while $r\ge a>0$. Both endpoint margins persist throughout $0<\alpha_{\rm actual}\le\alpha_0$.

The current checker uses precisely these two corrected polynomials. It requires matching values of $h,h',h''$ at equilibrium, so its accepted density entropy is $C^2$. Its strict continuous-domain coverage, scalar comparisons, source hashes and separate PDE-review flag match the contract. The review finds no blocking sign, localization or parameter-scaling defect.
