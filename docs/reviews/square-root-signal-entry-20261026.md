# Independent AI review: square-root signal entry

Review date: 2026-10-26. This is an independent AI analytic review; external
independent PDE review is a separate stage.

**Verdict: pass.** The estimate in `theory/square-root-signal-entry.md`
holds on R^d and every flat torus, for fixed lambda>0 and all alpha in
[0,1], under 0<u<=M on [t0,t0+1]. It requires no positive lower density
bound and no density-gradient bound. Coupled with the separately reviewed
endpoint local basin, it proves the stated conditional stabilization
criterion. At alpha=1, the recurrence corollary explicitly assumes a
common global density upper bound.

The reviewer read `AGENTS.md`, `docs/model.md`, milestone 13's scope, and
the final reconstructed manuscript, and independently derived every
constant below. This statement does not prove signal recurrence for all
large initial data.

## Independent derivation

Let \(z=v-1\), \(\eta=\|z(t_0)\|_\infty\le1\), and
\(0<u\le M\) on \([t_0,t_0+1]\). Positivity and the Markov resolvent
give \(0<v\le M\), hence \(\|v-u\|_\infty\le M\).
Applying \(B\) to the complete PDE yields

\[
v_t=v-u-\alpha\lambda B\nabla\cdot(u\nabla v)
+\lambda B[u(1-u)].
\]

Both \(B\nabla\cdot\) and \(\nabla B\) have operator norm at most
\(b_d\). Therefore

\[
\|v_t\|_\infty\le K_v
=M+\lambda b_d^2M^2+\lambda(M+M^2),\qquad
\|z(t_0+r)\|_\infty\le\eta+K_vr.
\]

The divergence acts on the convolution kernel, so no density-gradient
bound is used. The identity is valid distributionally first, which also
justifies this time-Lipschitz conclusion when differentiating a convolution
directly would require an unnecessary bound on \(u_t\).

For any bounded \(z\) with \(\|\Delta z\|_\infty\le M\), the spatial
heat identity gives

\[
\|\nabla z\|_\infty
\le c_dh^{-1/2}\|z\|_\infty+2c_dh^{1/2}M
\le2\sqrt d\sqrt{M\|z\|_\infty}.
\]

Here \(h=\|z\|_\infty/(2M)\) is a spatial heat parameter, with no
restriction from the length of the PDE time interval. In this application
\(\Delta z=v-u\), as required.

Since \(q(t_0)=(I-\Delta)z(t_0)\), the heat kernel satisfies
\(\|e^{s\Delta}q(t_0)\|_\infty\le\eta(1+d/s)\).
The mild density equation now gives

\[
\begin{split}
\|q(t_0+s)\|_\infty\le{}&\eta(1+d/s)+\lambda(M+M^2)s\\
&+4\lambda c_dM\sqrt{dM}\sqrt{s}\sqrt{\eta+K_vs}.
\end{split}
\]

The coefficient 4 is the product of the interpolation coefficient 2 and
\(\int_0^s(s-r)^{-1/2}dr=2\sqrt{s}\). Set \(s=\sqrt\eta\le1\);
then \(\eta\le s\) and \(\eta+K_vs\le(1+K_v)s\). This proves

\[
\|q(t_0+\sqrt\eta)\|_\infty\le D\sqrt\eta,\qquad
D=1+d+\lambda(M+M^2)+4\lambda c_dM\sqrt{dM(1+K_v)}.
\]

With \(\eta\le\min\{1,(\delta/D)^2\}\), the local theorem applies at
the resulting time. A bounded global trajectory whose signal deviation
has zero liminf therefore stabilizes exponentially. The proof covers
\(\alpha=1\) under the stated bounded-trajectory assumption.

