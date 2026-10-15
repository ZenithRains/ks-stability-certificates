# AI analytic review of the one-dimensional resolvent square

Reviewer: Codex AI subagent. The reviewer shares the source model and
collaborates with the proposing AI agent. The derivations below were computed
separately. External mathematical review remains pending.

Review target: `docs/contract-1d.md`, 2026-10-15.

## Conclusion

The full-point resolvent identity, its two rational examples, and the sharp
constant are correct. The coefficient improvement supplies a stronger signal
comparison and consequent eventual density–signal bounds in dimension one.
The joint entropy argument supplies the stabilization step on the resulting rectangle.

## Full-point derivation

On $\mathbb R$, write
$Bf(x)=\frac12\int_{\mathbb R}e^{-|y-x|}f(y)\,dy$ and
$u=v-v''$. The product rule gives

$$
 B(vv'')=\tfrac12\{B(v^2)-v^2\}-B(v'^2),
$$

and consequently

$$
 B(u^2)=v^2+2B(v'^2)+B(v''^2).
$$

Substitution into the signal quadratic yields, at every point,

$$
 \mathcal Q_\alpha=(1-\alpha/2)v^2+(\alpha/2)v'^2
 +B[v''^2+A v'^2+C v^2],
 \quad A=2-\alpha/2,\quad C=\alpha/2.
$$

For a bounded $C^2$ half-line function $f$ with bounded derivatives, put
$I_j=\int_0^\infty e^{-s}(f^{(j)})^2\,ds$. Integration by parts gives

$$
 \int e^{-s}f''f'=-\tfrac12 f'(0)^2+\tfrac12 I_1,
$$

$$
 \int e^{-s}f'f=-\tfrac12f(0)^2+\tfrac12I_0,
$$

$$
 \int e^{-s}f''f=-f(0)f'(0)-I_1-\tfrac12f(0)^2+\tfrac12I_0.
$$

Expansion therefore yields the exact boundary formula

$$
\begin{aligned}
 \int_0^\infty e^{-s}(f''+Sf'+Pf)^2\,ds
 ={}&I_2+(S^2+S-2P)I_1+P(P+S+1)I_0\\
 &-S f'(0)^2-2P f(0)f'(0)-P(1+S)f(0)^2.
\end{aligned}
$$

Apply this to $f_+(s)=v(x+s)$ and $f_-(s)=v(x-s)$. Their derivatives
at zero have opposite signs; their values coincide. Averaging cancels the
mixed boundary terms and retains $S v'(x)^2$. Hence, for arbitrary
$S,P\ge0$,

$$
\begin{aligned}
 \mathcal Q_\alpha(x)={}&K v(x)^2+(S+\alpha/2)v'(x)^2
 +B[(T_{x,S,P}v)^2](x)\\
 &+r B(v'^2)(x)+t B(v^2)(x),
\end{aligned}
$$

where

$$
 T_{x,S,P}v(y)=v''(y)+S\operatorname{sgn}(y-x)v'(y)+Pv(y),
$$

$$
 K=1-\alpha/2+P(1+S),\quad
 r=2-\alpha/2-(S^2+S-2P),\quad
 t=\alpha/2-P(P+S+1).
$$

The value assigned to $\operatorname{sgn}(0)$ does not affect the integral.
All boundary terms at infinity vanish through the exponential weight. This
identity applies at every $x$; the signal comparison thus uses the ordinary
whole-line scalar parabolic comparison principle directly.

## Exact parameters and sharpness

Let $p(p+1),q(q+1)$, with $0<p<q<1$, be the two roots of
$s^2-(2-\alpha/2)s+\alpha/2=0$. Then $S=p+q$, $P=pq$ give
$r=t=0$ and

$$
 K=1-P^2=:\kappa_1(\alpha).
$$

Both roots are positive and below two for $0<\alpha\le1$, so the stated
range of $p,q$ holds. The profile

$$
 v_*(x)=\frac{q e^{-p|x|}-p e^{-q|x|}}{q-p}
$$

is even and decreasing on the positive half-line, satisfies
$v_*(0)=1$, $v_*'(0)=0$, and $v_*''(0)=-P$, and solves
$T_{0,S,P}v_*=0$ on the two open half-lines. Its density is

$$
 u_*=
 \frac{q(1-p^2)e^{-p|x|}-p(1-q^2)e^{-q|x|}}{q-p}>0.
$$

At zero the numerator is $(q-p)(1+P)>0$, and its positive first term
decays more slowly. Thus $u_*$ is positive everywhere. The profile is
$C^2$, while $u_*$ is bounded, uniformly continuous, and Lipschitz. At
zero the identity gives $\mathcal Q_\alpha(0)=\kappa_1$.

For the positive-infimum smooth class, convolve with a nonnegative even smooth
approximate identity and add $\varepsilon>0$ to both $u$ and $v$.
The elliptic relation is preserved and $\inf u\ge\varepsilon$. The
functions $u,v,v',v''$ converge uniformly to their profile values as the
smoothing scale and $\varepsilon$ tend to zero. Each term in
$\mathcal Q_\alpha$ is continuous under this convergence. Consequently
$\mathcal Q_\alpha(0)/v(0)^2\to\kappa_1$, proving the asserted sharpness
for this signal inequality within the model's initial-data class.

## Threshold and rational records

The threshold $\kappa_1(\alpha_*)=\alpha_*$ is characterized by

$$
 P_*\in(0,1/4),\qquad7P_*^3-9P_*^2-3P_*+1=0,
 \qquad \alpha_*=1-P_*^2.
$$

The cubic is strictly decreasing on $(0,1/4)$, since its derivative is
$3(7P+1)(P-1)<0$. Equivalently, $\alpha_*$ is the root of

$$
 49\alpha^3-24\alpha^2-72\alpha+48=0
$$

in $(0.95,0.96)$, with the exact rational enclosure

$$
 \frac{9531508422984}{10^{13}}<\alpha_*<
 \frac{9531508422985}{10^{13}}.
$$

The cubic in $\alpha$ also has a root near $0.80823$, belonging to the
negative $P$ branch after elimination.

To see the threshold is unique on the physical branch, eliminate $\alpha$
to write

$$
 S(P)=\frac{-1-P+\sqrt{9+6P-3P^2}}2,
 \qquad \alpha(P)=2P[P+S(P)+1].
$$

On the relevant positive interval, $S'(P)>-1/2$. Both $\alpha(P)$ and
$\alpha(P)+P^2$ are strictly increasing. Their latter value crosses one
exactly once, giving $\kappa_1(\alpha)>\alpha$ throughout
$0<\alpha<\alpha_*$.

Independent integer arithmetic verifies the following two rational identities.

| $\alpha$ | $S$ | $P$ | $K$ | $r$ | $t$ | $K-\alpha$ |
| --- | --- | --- | --- | --- | --- | --- |
| $19/20$ | $49/50$ | $27/125$ | $23817/25000$ | $83/5000$ | $83/125000$ | $67/25000$ |
| $9531/10000$ | $12317/12500$ | $21643/100000$ | $1191426831/1250000000$ | $4897/312500000$ | $165903/10^{10}$ | $51831/1250000000$ |

The exact values and scalar capacities are saved in
`verification/one-dimensional-20261015/signal-rational-checks.json`. The $\alpha=19/20$ lower and upper density
capacities are respectively $1340/23817$ and $450880/23817$, in agreement
with the proposing agent's calculation.

For every $\lambda>0$, global bounded classical solutions with
$u_0\in BUC(\mathbb R)$ and $\inf u_0>0$ obey the resulting signal
and density comparisons. The endpoint with $K>\alpha$ supplies strictly
positive lower capacities, and slightly enlarged rectangles are reached in
finite time. The joint entropy criterion provides the additional stabilization step on each resulting rectangle.
