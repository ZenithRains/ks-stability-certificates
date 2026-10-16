# Independent review of the moment-balanced reverse-KL obstruction

Review date: 2026-10-16. Reviewer: a separate AI research agent from the author. Analytic proof review and exact arithmetic are recorded here; external PDE review remains a separate project status.

Reviewed manuscript: `mean-variance-generator-obstruction.md`, SHA256
`7bbf0d43fa123cc648272639f29c4016816efed521b6d2b10e9506159f4b27e6`.

**Conclusion:** the all-alpha existence construction, its bounded-floor version at alpha 0.914, and the common positive reaction-time lifetime are valid as stated. Here $V$ denotes spatial variance, not the maximum signal.

## Generator identities and construction

Direct integration of the full PDE verifies

$$
m'=\lambda(m-M_2),\quad
M_2'/2=-D+\lambda H,\quad
E'=-I+\lambda(\alpha C-Q).
$$

The taxis coefficient in $H$ follows from
$\alpha\lambda\langle uu_xv_x\rangle
=-(\alpha\lambda/2)\langle u^2(v-u)\rangle$.
For reverse-KL entropy $E=\langle u-1-\log u\rangle$, its taxis contribution is $\alpha\lambda C$ and its logistic contribution is $-\lambda Q$, confirming every sign.

The three-level construction's weights, moments, root, and transverse derivative were independently simplified symbolically. They give

$$
H_\infty(b_*)=0,\qquad
H_\infty'(b_*)=-\frac{\alpha(2-\alpha)^2}{16(2+\alpha)}<0.
$$

The order of parameter choices closes the argument: fix a compact parameter interval, smooth slightly, choose a large finite spatial frequency, then choose a small positive floor. Smoothing retains a zero plateau before adding the floor. On that plateau the signal has a uniform positive lower bound and $C$ diverges logarithmically as the floor shrinks. Once the floor, smoothing, and frequency are fixed, $D,I,R$ are finite positive continuous functions, while $H$ can approach its transverse zero from above. Thus $H<DR/I$ can be enforced and the finite choice $\lambda=D/H$ gives precisely $m'=V'=0$, $E'>0$.

This single state defeats every differentiable correction $F(m,V)$ to this entropy at that instant. The construction is quantified as: for every $0<\alpha<1$, there exist a period and a growth rate. It does not assert the same conclusion at every prescribed growth rate.

## Bounded-floor witness

The four levels $(0.53,1.05,1.06,6)$ and stated rational weights were independently checked. They have $M_1=M_2=19/20$, the required third moment, and

$$
H_\infty'(6)=-\frac{43355201}{11880840000}.
$$

For the logarithmic production, the independent checker range-reduces
$\log(0.53)=\log(1.06)-\log2$ and
$\log6=\log(3/2)+2\log2$. Twelve terms of the positive atanh series then use arguments at most $1/3$, with an exact rational tail. The resulting interval has width below $10^{-12}$, and its lower endpoint exceeds $49/10000$. Thus the positive production margin does not depend on a vanishing density floor.

Small smoothing, large finite frequency, and adjustment near the transverse root preserve the open ranges $0.529<u<6.01$ and $0.94<v<0.96$. The no-go applies to reverse-KL plus arbitrary first-two-moment corrections. It does not concern the entire convex entropy class.

## Common positive reaction-time lifetime

After fixing smoothing, frequency, and floor, the initial states approaching the root form a compact family in every smooth norm. Their $R$ has a common positive lower bound, while $\lambda=D/H\to\infty$.

The two differentiated reaction-time equations in the final manuscript were checked term by term. For $g=u_x$, their zeroth-order coefficient is
$1+(3\alpha-2)u-2\alpha v$. For $h=u_{xx}$, it is
$1+(4\alpha-2)u-3\alpha v$, with source

$$
(3\alpha-2)g^2-3\alpha v_xg-\alpha u(v-u).
$$

These formulas are correct. Scalar comparison first bounds $u,v$ above and below on a common reaction-time interval. The one-dimensional periodic resolvent bounds $v_x$. Maximum principles then bound $g$ and $h$ successively, uniformly in $\varepsilon=1/\lambda$; this argument does not use a parabolic regularity constant that degenerates as $\varepsilon\to0$.

The resulting uniform bound on $u_\tau$, the local uniform-norm Lipschitz property of $R$, and the bounded Fisher quantity give common constants $T_*,r>0$ with

$$
E_\tau\ge r/2\quad(0\le\tau\le T_*).
$$

Thus the entropy-increasing episode lasts at least $T_*/\lambda$ in original time and has gain at least $rT_*/2$. This is a lower bound for the constructed family. It provides a common positive reaction-time duration, not arbitrarily long reaction-time duration.

Finally, $m''(0)=0$ follows from $m''=\lambda(m'-M_2')$. The stated local expansions of the mean, variance, and entropy therefore follow for the smooth data.

The mean-residual occupation identities and the logit residence bound also follow directly by differentiating the displayed scalar mass equation. Their signed nature allows later compensating returns, as the manuscript states.

## Integrated file mapping

The manuscript hash in this review refers to the byte-preserved source at `verification/dynamics-20261016/trajectory/mean-variance-generator-obstruction.md`. The corresponding theory page changes mathematical delimiters and adds navigation. Independent review programs are retained under `verification/dynamics-20261016/constraints-review/` and `verification/dynamics-20261016/jensen/`.
