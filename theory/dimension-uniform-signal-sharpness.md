# Sharp dimension-uniform signal comparison

Research date: 15 October 2026. Analytic status: AI derivation and separate AI verification completed; external independent mathematical review pending.

For each integer $d\ge1$, let $B_d=(I-\Delta)^{-1}$ on $\mathbb R^d$, represented by

$$
B_df=\int_0^\infty e^{-t}T_tf\,dt,
\qquad T_t=e^{t\Delta}.
$$

For a smooth bounded positive density $u$ and its signal $v=B_du$, define

$$
\begin{aligned}
\mathcal Q_{\alpha,d}[u,v]={}&(1-\alpha)B_d(u^2)
+\frac\alpha2\{v^2+B_d(v^2)\}
+\frac\alpha2|\nabla v|^2\\
&+\frac{3\alpha}2B_d(|\nabla v|^2)
+\alpha B_d(|D^2v|_F^2),
\end{aligned}
$$

where $|D^2v|_F^2=\sum_{i,j=1}^d(\partial_{ij}v)^2$ is the squared Frobenius norm. Fix $0<\alpha<1$ and put

$$
\kappa_0(\alpha)=\frac{1+\sqrt{1-\alpha^2}}2.
$$

## Theorem

The constant $\kappa_0(\alpha)$ is the largest constant $K$ for which

$$
\mathcal Q_{\alpha,d}[u,B_du](x)\ge K(B_du(x))^2
$$

holds simultaneously in every dimension $d\ge1$, at every point $x$, for all smooth bounded densities with bounded derivatives and positive infimum. Equivalently,

$$
\inf_{d\ge1}\ \inf_{\substack{u\in C_b^\infty(\mathbb R^d)\\ \inf u>0}}
\frac{\mathcal Q_{\alpha,d}[u,B_du](0)}{(B_du(0))^2}
=\kappa_0(\alpha).
$$

Here $C_b^\infty$ denotes smooth functions whose derivatives of every order are bounded. The theorem concerns a constant uniform over dimensions and densities. Each fixed dimension defines its own comparison problem and can admit a larger constant.

## Proof of the lower bound

The resolvent product identity is

$$
B_d(uv)=\frac12\{v^2+B_d(v^2)\}+B_d(|\nabla v|^2),
\qquad u=v-\Delta v.
$$

Indeed, $\Delta(v^2)=2v\Delta v+2|\nabla v|^2$ and $B_d\Delta=B_d-I$. These identities apply to the bounded smooth functions under consideration through the heat representation or bounded cutoffs.

Choose $p>0$ as the unique solution of

$$
(1-\alpha)p(p+1)=\frac\alpha2,
\qquad
p=\frac12\left(\sqrt{\frac{1+\alpha}{1-\alpha}}-1\right),
$$

and set $r=1+p$. Then

$$
(1-\alpha)r(r-1)=\frac\alpha2,
\qquad
(1-\alpha)r+\frac\alpha2=\kappa_0(\alpha).
$$

Expansion using the product identity gives the exact decomposition

$$
\begin{aligned}
\mathcal Q_{\alpha,d}[u,v]={}&\kappa_0v^2
+(1-\alpha)B_d[(u-rv)^2]\\
&+\left(2\kappa_0+\frac\alpha2\right)B_d(|\nabla v|^2)
+\frac\alpha2|\nabla v|^2
+\alpha B_d(|D^2v|_F^2).
\end{aligned}
$$

Positivity of $B_d$ proves the lower bound in every dimension.

## Gaussian sequence

Fix any $p>0$, write $A=1+p$, and define

$$
u_d(x)=A\exp\left(-\frac{p|x|^2}{2d}\right),
\qquad v_d=B_du_d.
$$

The heat evolution is explicit:

$$
T_tu_d(x)=A\left(1+\frac{2pt}{d}\right)^{-d/2}
\exp\left[-\frac{p|x|^2}{2d(1+2pt/d)}\right].
$$

If $|x_d|^2/(2d)\to\tau\in[0,\infty)$, the integrand in the resolvent formula converges to $Ae^{-(1+p)t}e^{-p\tau}$ and is bounded by $Ae^{-t}$. Dominated convergence gives

$$
v_d(x_d)\longrightarrow e^{-p\tau},
\qquad v_d(0)\longrightarrow1.
$$

Applying the same heat formula to $u_d^2$ yields

$$
B_d(u_d^2)(0)
=A^2\int_0^\infty e^{-t}
\left(1+\frac{4pt}{d}\right)^{-d/2}dt
\longrightarrow\frac{A^2}{1+2p}.
$$

All these passages use an integrable upper bound independent of $d$.

## The triple heat mixture

For $s\ge0$, put $a_d(s)=1+2ps/d$. Tonelli's theorem and the explicit Gaussian formula give

$$
\begin{aligned}
B_d(v_d^2)(0)
={}&\int_{[0,\infty)^3}e^{-(t+s+r)}
T_t[(T_su_d)(T_ru_d)](0)\,dt\,ds\,dr,\\
T_t[(T_su_d)(T_ru_d)](0)
={}&A^2\left[a_d(s)a_d(r)
+\frac{2pt}{d}\{a_d(s)+a_d(r)\}\right]^{-d/2}.
\end{aligned}
$$

The bracket equals

$$
1+\frac{2p}{d}(s+r+2t)
+\frac{4p^2}{d^2}\{sr+t(s+r)\}.
$$

For each fixed $(t,s,r)$, its power $-d/2$ therefore converges to $e^{-p(s+r+2t)}$. The bracket is at least one, so the full integrand is bounded by $A^2e^{-(t+s+r)}$. Dominated convergence proves

$$
\begin{aligned}
B_d(v_d^2)(0)
&\longrightarrow
A^2\int_{[0,\infty)^3}
e^{-(1+2p)t-(1+p)(s+r)}\,dt\,ds\,dr\\
&=\frac{A^2}{(1+2p)(1+p)^2}
=\frac1{1+2p}.
\end{aligned}
$$

## Uniform derivative bounds

The density gradient satisfies

$$
\nabla u_d=-\frac p d xu_d,
\qquad
\sup_x|\nabla u_d|^2=\frac{A^2p}{ed}.
$$

For the Hessian, write $z=p|x|^2/d$. Direct differentiation gives

$$
D^2u_d=u_d\left(\frac{p^2}{d^2}xx^T-\frac p d I\right),
$$

and hence

$$
|D^2u_d|_F^2
=\frac{A^2p^2}{d}e^{-z}
\left[1+\frac{z^2-2z}{d}\right]
\le\frac{A^2p^2}{d}\left(1+\frac4{e^2d}\right).
$$

The last inequality uses $z\ge0$, $e^{-z}\le1$ and $z^2e^{-z}\le4/e^2$. The resolvent commutes with derivatives and is a probability convolution. Jensen's inequality in Euclidean and Frobenius norms therefore yields

$$
\begin{aligned}
B_d(|\nabla v_d|^2)(0)&\le\frac{A^2p}{ed},\\
B_d(|D^2v_d|_F^2)(0)&\le
\frac{A^2p^2}{d}\left(1+\frac4{e^2d}\right).
\end{aligned}
$$

Radial symmetry also gives $\nabla v_d(0)=0$. Every derivative contribution to $\mathcal Q_{\alpha,d}(0)$ thus tends to zero as $d\to\infty$.

## Limiting quotient and its minimum

Combining the preceding limits gives

$$
\begin{aligned}
\lim_{d\to\infty}
\frac{\mathcal Q_{\alpha,d}[u_d,v_d](0)}{v_d(0)^2}
&=(1-\alpha)\frac{(1+p)^2}{1+2p}
+\frac\alpha2\left(1+\frac1{1+2p}\right)\\
&=1-\frac\alpha2+
\frac{(1-\alpha)p^2+\alpha/2}{1+2p}
=:F_\alpha(p).
\end{aligned}
$$

Its derivative is

$$
F_\alpha'(p)=
\frac{2\{(1-\alpha)p(p+1)-\alpha/2\}}{(1+2p)^2}.
$$

Consequently the unique minimizer over $p\ge0$ is the value chosen in the lower-bound proof. At that value,

$$
F_\alpha(p)=1-\frac\alpha2+(1-\alpha)p
=\frac{1+\sqrt{1-\alpha^2}}2
=\kappa_0(\alpha).
$$

## Positive infimum

To realize the limiting quotient with strictly positive lower bounds in every dimension, set

$$
\varepsilon_d=\frac1d,\qquad
\widetilde u_d=u_d+\varepsilon_d,\qquad
\widetilde v_d=v_d+\varepsilon_d.
$$

Then $\widetilde v_d=B_d\widetilde u_d$, the densities belong to $C_b^\infty(\mathbb R^d)$, and $\inf\widetilde u_d=\varepsilon_d>0$. Constant addition leaves the derivatives unchanged. Direct expansion gives, for any $\varepsilon>0$,

$$
\mathcal Q_{\alpha,d}[u+\varepsilon,v+\varepsilon]
=\mathcal Q_{\alpha,d}[u,v]
+\varepsilon\{(2-\alpha)v+\alpha B_dv\}+\varepsilon^2.
$$

Since $0\le v_d,B_dv_d\le A$, the change in the numerator at the center is at most $2A\varepsilon_d+\varepsilon_d^2$, which tends to zero. Also $\widetilde v_d(0)\to1$. Thus the strictly positive-infimum sequence satisfies

$$
\frac{\mathcal Q_{\alpha,d}[\widetilde u_d,\widetilde v_d](0)}
{\widetilde v_d(0)^2}
\longrightarrow\kappa_0(\alpha).
$$

For every $K>\kappa_0(\alpha)$, this quotient is smaller than $K$ in some finite dimension. Together with the exact lower-bound decomposition, this proves the theorem.

## Consequence for the scalar comparison mechanism

The eventual density lower capacity obtained from a full-point signal bound is

$$
\frac{1-\alpha/K}{1-\alpha},
$$

which is positive exactly when $K>\alpha$. For the optimal dimension-uniform constant,

$$
\kappa_0(\alpha)>\alpha
\quad\Longleftrightarrow\quad 0<\alpha<\frac45,
\qquad
\kappa_0(4/5)=4/5.
$$

Hence $4/5$ is the exact upper boundary for obtaining a positive density lower capacity through this dimension-uniform, density-independent pointwise signal comparison. Fixed-dimensional calibrations and comparisons using additional information about PDE trajectories form separate mechanisms. The present theorem determines the uniform all-dimensional signal constant and its corresponding scalar-comparison boundary.
