# Independent AI review of the piecewise one-dimensional mechanism

Reviewer: Codex AI subagent using shared mathematical sources and tools, with a separate standard-library Fraction reconstruction. External PDE review: pending.

The model is

\[
u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),\qquad v=(I-\partial_x^2)^{-1}u,
\]

on the line, with \(\lambda>0\), \(0<\alpha\le73/80\), a global bounded classical solution, and initial density in \(BUC(\mathbb R)\) with positive infimum. The conditional analytic conclusion is exponential convergence of the density in the uniform norm and the signal in \(W^{1,\infty}\).

The adjoint positive-floor estimate uses normalized nonnegative Gamma atoms. Independent coefficient back-substitution gives the adjoint polynomial, its exact norm \(N\), mass \(I\), and boundary coefficient \(C\). Averaging the two outward half-line identities cancels the first derivative at the center. The Cauchy norm is exactly \(N\). The raw signal square first establishes the initial floor. Every later comparison uses the already established previous floor, and the seven strict stages establish the final rectangle. The constant-profile compatibility bound preserves this entire comparison chain for all smaller positive \(\alpha\).

The density entropy is reconstructed by integrating the local curvatures from \(h(1)=h'(1)=0\). The integration constants give continuous \(h,h'\) at every knot. The signal multiplier is reconstructed from \(G'=m+c\alpha r\) and \(G(1)=0\), with continuity at every knot. Thus \(h\in C^{1,1}\) and \(G\) is Lipschitz on the final compact intervals. The Sobolev chain rules apply almost everywhere. On a level set at an interface, the spatial derivative of the corresponding smooth field is zero almost everywhere. Continuity of \(h'\) and \(G\) supplies the integration identities across the interfaces. The positive curvature margin gives quadratic comparability of \(h\) to \((u-1)^2\).

Every density segment is paired with every signal segment. Only the four products adjoining equilibrium require a quadratic blowup. Each of these products has both signed triangles, and the transformed polynomial retains the entire directional quadratic form at the closed boundary \(\rho=0\). The other products receive direct affine rectangle checks. Independent Fraction reconstruction verifies all 303 polynomials, all 846 covering leaves, and every exact Bernstein lower bound; the maximum subdivision depth is 15.

The weighted positive-potential energy is

\[
E_y=\int\phi_y h(u)+\frac c2\int\phi_y(u-1)(v-1),\qquad
\phi_y=e^{-\varepsilon\sqrt{1+|x-y|^2}}.
\]

The elliptic identity makes the potential term positive and quadratically bounded for small \(\varepsilon\). The commutator \(w=B(\phi_yq)-\phi_yz\) solves \((I-\partial_x^2)w=2\phi_y'z'+\phi_y''z\), and its weighted norm is \(O(\varepsilon)\) times the signal norm. The one-dimensional cancellation

\[
\int\phi_yu(v')^2=\int\phi_yv(v')^2+\tfrac13\int\phi_y'(v')^3
\]

leaves only a quadratic gradient error. The positive curvature, modified multiplier derivative, and joint margins absorb the localization errors uniformly over translation centers. Positive-time uniform regularity converts the weighted decay to the claimed uniform density decay. The Bessel kernel gives the signal decay.

For a smaller parameter \(\theta\alpha\), scale both \(c\) and \(G\) by \(\theta\). The joint polynomial becomes \((1-\theta)R+\theta J\), and the modified multiplier derivative becomes \(\theta m+\theta(1-\theta)c\alpha r\). Both preserve strict dissipation. The floor compatibility supplies the same eventual rectangle.

The source review covers all six own Python modules, the contract, tests and trusted-base workflow. The workflow runs frozen trusted code on candidate JSON, retains existing accepted coefficient and archive bytes, and freezes the parser and Bernstein dependencies. Ten independent control tests pass. The final infrastructure and strict receipt reviews bind the exact source and contract hashes.
