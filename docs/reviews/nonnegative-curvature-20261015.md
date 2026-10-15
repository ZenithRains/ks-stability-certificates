# Independent AI review: nonnegative entropy curvature

Reviewer: Codex AI subagent using shared sources and tools. External PDE review: pending. This note describes a subsequent acceptance-rule extension; the frozen piecewise contract retains its positive curvature margin.

Keep the one-dimensional positive-potential joint inequality with strict reaction margin \(\delta>0\) and strict modified multiplier derivative \(G'-c\alpha r\ge g_0>0\). Require convex \(h\in C^{1,1}\), anchored by \(h(1)=h'(1)=0\), with finitely many polynomial curvature pieces. Uniform positive curvature away from equilibrium can be replaced by \(h''\ge0\).

First, the joint inequality at \(r=1\) is

\[
(s-1)[(1-\alpha)s h'(s)+\alpha h(s)]\ge\delta(s-1)^2.
\]

Its one-sided quadratic limits imply \((1-\alpha)h''(1\pm)\ge\delta\). Finite polynomial pieces make the curvature positive on both sufficiently small one-sided neighborhoods of equilibrium. Convexity then makes \(h\) positive at all other points of the compact density interval. Consequently \(c_h(s-1)^2\le h(s)\le C_h(s-1)^2\) for finite positive constants, including when curvature vanishes on other subintervals.

For the translated weight \(\phi\), local diffusion has the exact form

\[
\int\phi h'(u)\Delta u=-\int\phi h''(u)|\nabla u|^2+\int(\Delta\phi)h(u).
\]

The local chemotaxis flux reduces to \(\alpha\lambda\int h(u)\nabla\phi\cdot\nabla v\). Thus every local boundary error is quadratic and contains no density derivative. The first term above has the required nonpositive sign under nonnegative curvature.

For \(q=u-1\), \(z=Bq\), put \(w=B(\phi q)-\phi z\) and \(\Psi=\phi z+w/2\). The potential derivative is \(c\int\Psi q_t\). Its diffusion term can be integrated twice:

\[
\Delta\Psi=\phi(z-q)+\nabla\phi\cdot\nabla z+\tfrac12z\Delta\phi+\tfrac12w.
\]

It follows that

\[
\int\Psi\Delta q=\int\phi q(z-q)+\int q\nabla\phi\cdot\nabla z+\tfrac12\int qz\Delta\phi+\tfrac12\int qw.
\]

All terms involve only \(q,z,\nabla z,w\). The weighted elliptic identity and \(\Delta\phi\le\varepsilon^2\phi\) give

\[
\|z\|_\phi\le(1-\varepsilon^2/2)^{-1}\|q\|_\phi,
\qquad
\int\phi q(z-q)\le O(\varepsilon^2)\|q\|_\phi^2.
\]

The standard commutator bound makes the other diffusion terms at most \(O(\varepsilon)(\|q\|_\phi^2+\|z\|_\phi^2+\|\nabla z\|_\phi^2)\). The transport and reaction commutators contain only \(w,\nabla w,q,z,\nabla z\) and satisfy the same estimate, with fixed parameter-dependent constants.

The one-dimensional cubic cancellation gives the main transport term \(c\alpha\lambda\int\phi v(v')^2\), with an \(O(\varepsilon)\|v'\|_\phi^2\) error. The existing strict reaction and modified derivative margins absorb all errors for small positive \(\varepsilon\). No density-gradient error remains to require a uniform positive coefficient of \(|\nabla q|^2\). Quadratic comparability of the energy and positive-time regularity give the same exponential convergence conclusion. The argument includes \(c=0\).

For smaller positive \(\alpha\), retain \(h\) and scale \(c,G\) together. The original exact joint and modified derivative interpolation identities still apply.
