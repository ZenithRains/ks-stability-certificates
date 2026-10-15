# Exact barrier for static density-floor capacity feedback

This result concerns the one-dimensional normalized logistic Keller–Segel system

$$
u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),
\qquad v=Bu,\qquad B=(I-\partial_x^2)^{-1},
$$

with $0<\alpha<1$ and $\lambda>0$. The PDE research class consists of global bounded classical solutions with $u_0\in BUC(\mathbb R)$ and $\inf u_0>0$.

The result below bounds a specific comparison mechanism: an established density floor gives a universal pointwise lower bound on the signal quadratic; scalar signal comparison gives a signal ceiling; scalar density comparison then seeks a higher floor. The pointwise bound in this mechanism uses the density floor and signal value. The threshold is a limit of this static feedback mechanism. Uniform stabilization of the PDE and criteria using additional spatial or dynamical information have their own hypotheses.

## Signal quadratic and sharp real square

For bounded smooth $u\ge0$ and $v=Bu$, set

$$
\mathcal Q_\alpha=(1-\alpha)B(u^2)+\frac\alpha2[v^2+B(v^2)]
+\frac\alpha2(v')^2+\frac{3\alpha}{2}B[(v')^2]+\alpha B[(v'')^2].
$$

The signal equation is

$$
v_t=v_{xx}+\lambda(v-\mathcal Q_\alpha).
$$

Choose the positive real parameters $S,P$ satisfying

$$
S^2+S-2P=2-\alpha/2,\qquad
P^2+(1+S)P=\alpha/2,
$$

and put $\kappa_1=1-P^2$. The [one-dimensional square identity](../docs/contract-1d.md#global-one-dimensional-square), with both lower-order remainders zero, becomes

$$
\mathcal Q_\alpha(x)=\kappa_1v(x)^2+(S+\alpha/2)v'(x)^2
+\frac12\sum_{\pm}\int_0^\infty e^{-s}
  |v_\pm''+Sv_\pm'+Pv_\pm|^2ds,
$$

where $v_\pm(s)=v(x\pm s)$ and the derivatives are outward derivatives.

The parameters exist uniquely on the positive branch for every $0<\alpha<1$, and $S^2>4P$. To verify the branch on this full interval, eliminate $\alpha$ and write

$$
S(P)=\frac{-1-P+\sqrt{9+6P-3P^2}}2,
\qquad A(P)=2P[P+S(P)+1].
$$

On $0\le P\le7/30$, $-1/2<S'(P)<0$ for $P>0$, and $S(0)=1$. Substitution into
$S^2+S+P^2+SP-P-2=0$ gives

$$
S(7/30)>49/50,
\qquad A(7/30)>\frac{1162}{1125}>1.
$$

Moreover $A'(P)=2[2P+S+1+PS']>0$. Thus $A(P)=\alpha$ has a unique solution in $(0,7/30)$, and

$$
0<S<1,\qquad
S^2-4P>\left(\frac{49}{50}\right)^2-\frac{14}{15}
=\frac{203}{7500}>0.
$$

Consequently the roots

$$
p=\frac{S-\sqrt{S^2-4P}}2,\qquad
q=\frac{S+\sqrt{S^2-4P}}2
$$

satisfy $0<p<q<1$, $p+q=S$, and $pq=P$.

## An admissible floor trial

Define the even profile

$$
f_*(x)=\frac{q e^{-p|x|}-p e^{-q|x|}}{q-p}.
$$

It satisfies $f_*(0)=1$, $f_*'(0)=0$, and $Lf_*=0$ on both outward half-lines, with $L=D^2+SD+P$. Its density is

$$
g_*(s)=f_*(s)-f_*''(s)
=\frac{q(1-p^2)e^{-ps}-p(1-q^2)e^{-qs}}{q-p}>0
\qquad(s\ge0).
$$

Indeed $q(1-p^2)-p(1-q^2)=(q-p)(1+P)>0$, and $p<q<1$. The profile is bounded, belongs to $C^2(\mathbb R)$, and decays at infinity. Its density is bounded and uniformly continuous. The square identity gives $\mathcal Q_\alpha[g_*,f_*](0)=\kappa_1$, so $\kappa_1$ is the sharp coefficient for the raw pointwise bound.

For any $0<a<1$ and $V>a$, set

$$
v_a=a+(V-a)f_*,\qquad
u_a=a+(V-a)g_*.
$$

Then $u_a\ge a$, $v_a=Bu_a$, $v_a(0)=V$, and $v_a'(0)=0$. Since $Lv_a=Pa$ on each outward half-line, the exact identity yields

$$
\boxed{\ \mathcal Q_\alpha[u_a,v_a](0)
=\kappa_1V^2+(1-\kappa_1)a^2.\ }
$$

This trial also supplies smooth admissible approximations with the same floor and signal value. Let $f_\varepsilon=T_\varepsilon f_*$ and $g_\varepsilon=T_\varepsilon g_*$, where $T_\varepsilon$ is the heat semigroup, and define

$$
v_{a,\varepsilon}
=a+(V-a)\frac{f_\varepsilon}{f_\varepsilon(0)},\qquad
u_{a,\varepsilon}
=a+(V-a)\frac{g_\varepsilon}{f_\varepsilon(0)}.
$$

These fields are smooth and bounded, $u_{a,\varepsilon}\ge a$, $v_{a,\varepsilon}=Bu_{a,\varepsilon}$, and $v_{a,\varepsilon}(0)=V$. Uniform convergence of $f_\varepsilon$ and its first two derivatives, together with $g_\varepsilon\to g_*$, gives convergence of $\mathcal Q_\alpha(0)$ to the boxed value. Thus the same trial bound holds for the capacity defined over smooth positive fields.

The function $f_*$ is even and nonincreasing on $[0,\infty)$. Gaussian convolution preserves these properties, so each normalized trial also has its global signal maximum at the tested point.

## All-floor feedback obstruction

Let

$$
\mathfrak C_{\alpha,a}(V)
=\inf\{\mathcal Q_\alpha[u,Bu](0):
u\in C_b^\infty(\mathbb R),\ u\ge a,\ (Bu)(0)=V\}.
$$

The trial proves

$$
\mathfrak C_{\alpha,a}(V)
\le\kappa_1V^2+(1-\kappa_1)a^2.
$$

Expand the density equation as

$$
u_t=u_{xx}-\alpha\lambda v_xu_x
+\lambda u[1-\alpha v-(1-\alpha)u].
$$

A signal ceiling $V$ gives the scalar density carrying floor
$[1-\alpha V]/(1-\alpha)$. Improving an established floor $a$ therefore requires a strict signal ceiling below

$$
W=\frac{1-(1-\alpha)a}{\alpha},\qquad W-a=\frac{1-a}{\alpha}>0.
$$

Apply the trial at the specific signal value $V=W$. The exact gap is

$$
\begin{aligned}
\kappa_1W^2+(1-\kappa_1)a^2-W
={}&(1-\alpha)a(a-W)\\
&+(\kappa_1-\alpha)(W^2-a^2).
\end{aligned}
$$

If $\kappa_1\le\alpha$, the first term is strictly negative and the second is nonpositive. Consequently

$$
\mathfrak C_{\alpha,a}(W)<W
\qquad\text{for every }0<a<1.
$$

The strict gap persists for a smooth trial. Hence a universal pointwise lower bound based on the floor alone cannot make the scalar signal reaction strictly negative at this required barrier. The optimal static floor capacity, including every finite nonnegative adjoint or Gram calibration of it, cannot supply a higher density floor through this feedback when $\kappa_1\le\alpha$.

## Exact threshold

Implicit differentiation of the two sharp identities gives

$$
P'(\alpha)=
\frac{2S+1+P}
 {2[(2S+1)(2P+S+1)+2P]}>0.
$$

Thus $\kappa_1(\alpha)-\alpha=1-P(\alpha)^2-\alpha$ is strictly decreasing. It tends to $1$ as $\alpha\downarrow0$ and is negative at $\alpha=1$. It has one crossing.

At that crossing, put $t=P=\sqrt{1-\alpha}$. The second sharp identity gives

$$
S=\frac{1-t^2}{2t}-t-1.
$$

Substitution into the first sharp identity gives

$$
(t+1)(7t^3-9t^2-3t+1)=0.
$$

Let $t_*$ be the unique root of $7t^3-9t^2-3t+1$ in $(1/5,1/4)$. The endpoint signs are $12/125$ and $-13/64$, and the derivative is

$$
21t^2-18t-3=3(t-1)(7t+1)<0\qquad(0<t<1).
$$

The exact feedback threshold is therefore

$$
\boxed{\ \alpha_*=1-t_*^2\approx0.95315084229844.\ }
$$

For every $\alpha\in[\alpha_*,1)$ and every $a\in(0,1)$, the static floor-capacity feedback has the obstruction proved above. The exact definition is the isolated cubic root; the decimal displays its location.

## Scope and review

This is a one-dimensional statement about the static pointwise $\mathcal Q_\alpha$ capacity and its scalar signal-to-density feedback. It uses an explicit admissible family and exact identities. The accepted $\alpha=73/80$ density-floor certificate lies below this mechanism threshold. Additional trajectory estimates, spatial correlations, signal-curvature information, and joint entropy arguments supply separate forms of information.

The sharp-square identities, trial construction, gap, smooth approximation, and cubic crossing were independently derived and checked within the collaborating AI review. External independent mathematical review has status `pending`. Classical obstacle and Hilbert-space methods used by the constructive floor certificates are attributed in [floor-piecewise-literature.md](../docs/floor-piecewise-literature.md).

## Exact replay

Run from the repository root:

```sh
python verification/continuation-20261015/audit_density_floor_barrier.py
```

The [Fraction audit](../verification/continuation-20261015/density-floor-barrier-audit.json) checks the cleared polynomial identities, rational branch bounds and one hundred exact bisection steps. Its source and both proof/attribution documents are bound by SHA-256.
