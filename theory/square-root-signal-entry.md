# Square-root signal entry through alpha one

Initial derivation: 2026-10-16. Reconstructed and independently checked:
2026-10-26.

For the normalized equation on $\mathbb R^d$ or any flat torus, fix
$\lambda>0$ and $\alpha\in[0,1]$. Suppose a positive classical solution
satisfies $0<u\le M$ on $[t_0,t_0+1]$, where $M\ge1$. Put

$$
\eta=\|v(t_0)-1\|_\infty\le1,\qquad c_d=\sqrt{d/2},\quad b_d=c_d\sqrt\pi,
$$

$$
K_v=M+\lambda b_d^2M^2+\lambda(M+M^2),\qquad
D=1+d+\lambda(M+M^2)+4\lambda c_dM\sqrt{dM(1+K_v)}.
$$

Then, for $\eta>0$,

$$
\|u(t_0+\sqrt\eta)-1\|_\infty\le D\sqrt\eta.       \tag{1}
$$

If $\eta=0$, the elliptic relation gives $u(t_0)=1$ directly. The constants
are uniform over $\alpha\in[0,1]$ and all periods. The estimate requires
an upper density bound and no bound on its spatial derivatives.

## Proof

Write $H_s=e^{s\Delta}$, $z=v-1$ and $q=u-1$. The heat kernel obeys

$$
\|\nabla H_s\|_1\le c_ds^{-1/2},\qquad
\|\Delta H_s\|_1\le d/s.
$$

These follow by integration against the Gaussian of covariance $2sI$;
periodization preserves the bounds. The heat representation of $B$
gives operator bounds $\|\nabla B\|,\|B\nabla\cdot\|\le b_d$ on
the respective scalar and vector $L^\infty$ spaces.
Applying $B$ to the full PDE gives

$$
v_t=v-u-\alpha\lambda B\nabla\cdot(u\nabla v)
                 +\lambda B[u(1-u)].
$$

Because $0<u,v\le M$ and $\|\nabla v\|_\infty\le b_dM$,

$$
\|v_t\|_\infty\le K_v,\qquad
\|z(t_0+r)\|_\infty\le\eta+K_vr.                  \tag{2}
$$

The integrable kernel $\nabla B$ handles the divergence without a bound
on $\nabla u$.
For bounded $z$ with $\|\Delta z\|_\infty\le M$, the heat identity
$z=H_hz-\int_0^hH_r\Delta z\,dr$ yields

$$
\|\nabla z\|_\infty
\le c_dh^{-1/2}\|z\|_\infty+2c_dh^{1/2}M
\le2\sqrt d\sqrt{M\|z\|_\infty},                \tag{3}
$$

using $h=\|z\|_\infty/(2M)$. The zero case is immediate. Here
$\Delta z=v-u$ has the required bound $M$.

At $t_0$, $q=(I-\Delta)z$, so
$\|H_sq(t_0)\|_\infty\le\eta(1+d/s)$.
The heat mild formula, (2)--(3), and the reaction bound
$\lambda(M+M^2)$ now give for $0<s\le1$

$$
\begin{aligned}
\|q(t_0+s)\|_\infty\le{}&\eta(1+d/s)+\lambda(M+M^2)s\\
&+4\lambda c_dM\sqrt{dM}\sqrt{s}\sqrt{\eta+K_vs}.
\end{aligned}                                                    \tag{4}
$$

For $s=\sqrt\eta$, one has $\eta\le s$ and
$\eta+K_vs\le(1+K_v)s$. Equation (4) proves (1).

## Entry and recurrence

Let $\delta(d,\lambda)$ be the alpha-uniform radius of the
[endpoint local basin](endpoint-local-basin.md). If
$\eta\le\min\{1,(\delta/D)^2\}$, the density enters that basin by
$t_0+\sqrt\eta$, and exponential stabilization follows.

Therefore any global bounded positive classical solution, including at
$\alpha=1$, satisfies the implication

$$
\liminf_{t\to\infty}\|v(t)-1\|_\infty=0
\quad\Longrightarrow\quad
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}\to0
\quad\text{exponentially}.
$$

At $\alpha=1$, a common global density upper bound is an explicit hypothesis.
The converse follows from stabilization. The earlier signal-entry estimate
was $O(\eta^{1/3})$ at time $\eta^{2/3}$. The improvement uses bounded
signal velocity to retain a small signal gradient during the waiting time.
Showing signal recurrence for every bounded positive trajectory remains
the global research problem.

See the [independent AI review](../docs/reviews/square-root-signal-entry-20261026.md).
External PDE review is pending.
