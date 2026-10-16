# A mean--variance generator obstruction for reverse-KL entropy

Research date: 2026-10-16. Analytic construction with independent AI review.

## Setting and statement

Use normalized averages on a one-dimensional periodic cell. Let

$$
 u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),
 \qquad v=(I-\partial_x^2)^{-1}u,
 \qquad 0<\alpha<1,\quad\lambda>0.
$$

Write

$$
 m=\langle u\rangle,\quad M_j=\langle u^j\rangle,
 \quad V=M_2-m^2,\quad
 E=\langle u-1-\log u\rangle.
$$

**Theorem.** For every fixed $0<\alpha<1$, there are a period, a finite $\lambda>0$, and positive smooth periodic initial data such that the classical solution satisfies

$$
 m'(0)=V'(0)=0,\qquad E'(0)>0.
\tag{1}
$$

Consequently, for every differentiable function $F(m,V)$ defined near the attained moments,

$$
 \frac{d}{dt}\{E+F(m,V)\}\bigg|_{t=0}>0.
\tag{2}
$$

The same initial state works for all such functions $F$, including functions whose coefficients depend on $\alpha,\lambda$, or the period. This rules out a universal instantaneous Lyapunov repair of this particular entropy by the first two spatial moments, when all growth rates and all periods are allowed. It places no obstruction on a time-dependent correction, a correction involving further spatial information, or finite-time/averaged dissipation. The initial data are also admissible periodic bounded data on the whole line; the entropy and moment quantities here remain cell averages.

## Exact generator identities

For a positive smooth periodic state put

$$
 D=\langle u_x^2\rangle,\qquad
 I=\langle (u_x/u)^2\rangle,\qquad
 C=\langle\log u\,(u-v)\rangle,
$$

$$
 H=M_2-(1-\alpha/2)M_3-(\alpha/2)\langle u^2v\rangle,
 \qquad Q=\langle(u-1)^2\rangle.
$$

Periodic integration by parts gives

$$
 m'=\lambda(m-M_2),\qquad
 \tfrac12M_2'=-D+\lambda H,
 \qquad E'=-I+\lambda(\alpha C-Q).
\tag{3}
$$

In the last identity, $C=\langle(\log u)_xv_x\rangle$. Hence a state satisfying

$$
 M_2=m,\quad H>0,\quad R:=\alpha C-Q>0,
 \quad H<DR/I
\tag{4}
$$

has (1) for the choice $\lambda=D/H$. Both $D$ and $I$ are positive for the nonconstant states below.

## An exact three-level limiting profile

Fix $\alpha$, and set

$$
 b_*={2\over2-\alpha},\qquad
 p_0={2-\alpha\over4},\qquad
 p_1={2\alpha\over2+\alpha},\qquad
 p_2={(2-\alpha)^2\over4(2+\alpha)}.
\tag{5}
$$

All three weights are positive and sum to one. On a unit circle, take a step profile with the values $0,1/2,b$, on three consecutive intervals of lengths $p_0,p_1,p_2$. The interval lengths stay fixed as $b$ varies. Denote its moments by

$$
 A(b)=p_1/2+p_2b,\quad
 B(b)=p_1/4+p_2b^2,\quad
 T(b)=p_1/8+p_2b^3.
$$

Scale this profile by $s(b)=A(b)/B(b)$. Its first and second moments then coincide:

$$
 m(b)=s(b)A(b)=s(b)^2B(b)={A(b)^2\over B(b)}.
\tag{6}
$$

In the high-frequency limit the signal becomes its mean, so the limiting reaction contribution to $M_2'/2$ is

$$
 H_\infty(b)
 =m(b)-(1-\alpha/2)s(b)^3T(b)-(\alpha/2)m(b)^2.
\tag{7}
$$

Direct algebra at $b=b_*$ gives

$$
 A=B=m=\tfrac12,\qquad s=1,\qquad
 T={4-\alpha\over4(2-\alpha)},\qquad H_\infty(b_*)=0,
$$

$$
 H_\infty'(b_*)
 =-{\alpha(2-\alpha)^2\over16(2+\alpha)}<0.
\tag{8}
$$

The zero plateau has length $p_0>0$. After replacing zero by a small positive number, this plateau supplies arbitrarily large positive $C$, because the signal stays uniformly positive there while $\log u$ tends to $-\infty$.

## Smooth positive states and an actual elliptic signal

The preceding discontinuous profile only organizes the construction. The theorem uses smooth strictly positive data as follows.

Choose $\eta>0$ so small that the closed interval
$J=[b_*-\eta,b_*+\eta]$ lies in $(0,\infty)$, that $H_\infty'<0$ on $J$, and that $H_\infty$ has positive and negative signs at its respective endpoints. Convolve the three-level step profile with a nonnegative smooth periodic mollifier of sufficiently small support $h$. Write the result as $f_{h,b}$. It depends affinely on $b$, is nonnegative, is smooth, and is identically zero on a fixed interval $Z$ of positive length contained in the original zero plateau. Add a floor $\varepsilon>0$, then rescale:

$$
 f_{\varepsilon,h,b}=\varepsilon+f_{h,b},\quad
 A_{\varepsilon,h,b}=\langle f_{\varepsilon,h,b}\rangle,
 \quad B_{\varepsilon,h,b}=\langle f_{\varepsilon,h,b}^2\rangle,
$$

$$
 U_{\varepsilon,h,b}
 ={A_{\varepsilon,h,b}\over B_{\varepsilon,h,b}}f_{\varepsilon,h,b}.
\tag{9}
$$

Then $\langle U^2\rangle=\langle U\rangle=m$ exactly, for every choice of parameters. Put $u(x)=U(kx)$, with spatial period $1/k$, and let its actual elliptic signal in the unit-cell coordinate be

$$
 w=(I-k^2\partial_y^2)^{-1}U.
$$

For a smooth unit-periodic function, Fourier series show that $w\to m$ uniformly as $k\to\infty$. The convergence is uniform for $b\in J$, $0\le\varepsilon\le\varepsilon_0$, with $h>0$ fixed. The same is true after differentiation in $b$, since (9) is a smooth finite-parameter family with denominators uniformly separated from zero.

The functional

$$
 H_{\varepsilon,h,k}(b)
 =m-(1-\alpha/2)\langle U^3\rangle
       -(\alpha/2)\langle U^2w\rangle
\tag{10}
$$

therefore converges in $C^1(J)$ to (7), by first letting $h\to0$, then $k\to\infty$, then $\varepsilon\to0$. The $h\to0$ statement concerns the moments in (7), not spatial derivatives. Choose a sufficiently small fixed $h$, a sufficiently large fixed $k$, and then a small fixed upper bound $\varepsilon_0$, so that for every $0<\varepsilon\le\varepsilon_0$, (10) has opposite endpoint signs and is strictly decreasing on $J$. It has a unique zero $b_\varepsilon$ in the interior of $J$.

The same choices ensure that $m$ is bounded away from zero and that $w\ge c_0>0$, uniformly in $b\in J$ and $0\le\varepsilon\le\varepsilon_0$. On $Z$, $U=s\varepsilon$, where $s=A/B$ is bounded above and below by positive constants. Thus

$$
 C=\langle U\log U\rangle-\langle w\log U\rangle
 \longrightarrow+\infty
 \quad (\varepsilon\downarrow0)
\tag{11}
$$

uniformly for $b\in J$. To verify the lower bound without exchanging a singular limit and an integral: $U\log U\ge-1/e$ everywhere, $w$ is uniformly bounded, $\log U$ is uniformly bounded above, and the contribution of $Z$ to $-\langle w\log U\rangle$ is at least
$c_0|Z|\log(1/\varepsilon)-O(1)$. All remaining contributions have a uniform lower bound.

Choose one fixed sufficiently small $\varepsilon>0$. Then
$R=\alpha C-Q>0$ for every $b\in J$. At this fixed $\varepsilon,h,k$, $D,I,R$ are finite continuous functions of $b$, with $D,I,R>0$. As $b$ approaches $b_\varepsilon$ from below, $H\downarrow0$. Hence (4) holds at some $b<b_\varepsilon$, with every parameter finite. Formula (3), with $\lambda=D/H$, proves the theorem.

The positive gap $E'(0)>0$ also implies $E'(t)>0$ on a nonzero initial time interval by smooth-solution continuity. This construction does not give a uniform lower bound for that interval as the floor, period, or growth rate varies.

There is a further exact initial-time consequence. Differentiating the mass equation gives
$m''=\lambda[(1-2m)m'-V']$, so these states also have $m''(0)=0$. Smoothness gives

$$
 E(t)=E(0)+E'(0)t+O(t^2),\qquad
 m(t)=m(0)+O(t^3),\qquad V(t)=V(0)+O(t^2).
$$

Thus entropy growth starts at first order while the mean remains constant through second order. The constants in these local expansions depend on the constructed state and parameters.

## A bounded-floor construction at alpha = 0.914

The small floor in the preceding all-parameter construction is unnecessary at the current static-method ceiling.

**Corollary.** At $\alpha=457/500$, there are a finite period, a finite $\lambda>0$, and positive smooth periodic initial data with

$$
 0.529<u_0<6.01,\qquad 0.94<v_0<0.96,
 \qquad m'(0)=V'(0)=0,
 \qquad E'(0)>0.
\tag{15}
$$

These ranges lie strictly inside the density--signal comparison rectangle used by the 0.914 static-method obstruction: its floor is about 0.526789, its density ceiling exceeds 6.02924, and its signal ceiling exceeds 1.04452. The corollary concerns the reverse-KL entropy and moment corrections; it does not identify these spatial states with the static dual measure or obstruct all convex entropies.

Here is an exact limiting witness. Use four consecutive step intervals with levels

$$
 (x_0,x_1,x_2,x_3)=(53/100,21/20,53/50,6)
$$

and lengths

$$
 (p_0,p_1,p_2,p_3)=
 \left({6436075\over31484226},
       {22501\over107514},
       {641075\over1093602},
       {98759\over1117393002}\right).
\tag{16}
$$

The weights are positive and sum to one. Their moments satisfy exactly

$$
 A=B=m={19\over20},\qquad
 T={m(1-\alpha m/2)\over1-\alpha/2}.
\tag{17}
$$

Consequently $H_\infty=0$. The reaction part of entropy production is

$$
 R_\infty
 =\alpha\sum_{j=0}^3p_j(x_j-m)\log x_j-(1-m)
 >{49\over10000}.
\tag{18}
$$

The displayed strict bound follows from rational upper and lower bounds for the logarithms; the accompanying script checks it using the convergent atanh series with an explicit remainder bound.

Keep the interval lengths fixed, vary the top level $x_3=b$, and again rescale by $A(b)/B(b)$ to enforce $M_2=m$. At $b=6$, exact differentiation gives

$$
 H_\infty'(6)=-{43355201\over11880840000}<0.
\tag{19}
$$

Now smooth this strictly positive step profile using a nonnegative compactly supported periodic mollifier. No extra floor is needed. Choose a small parameter neighborhood of $b=6$, smooth sufficiently little, and choose a sufficiently high finite spatial frequency. The limiting data already have strictly positive margin in (18), so continuity gives $R>0$, opposite signs of $H$ at the parameter endpoints, and strict negative $H'$. The scaled density remains in $(0.529,6.01)$, and the signal remains in $(0.94,0.96)$, because the limiting mean is 0.95. Approach the unique zero of $H$ from the side $H>0$, and choose $\lambda=D/H$ with $H<DR/I$. The proof of (1) then gives (15).

This argument keeps every final parameter finite. It specifies an open density--signal range and a strict entropy-production sign, while it leaves the resulting growth rate and period as existence choices rather than presenting a numerical PDE trajectory.

## A positive lifetime on the reaction time scale

**Corollary.** Either construction above supplies a fixed spatial period, a sequence $\lambda_n\to\infty$, positive smooth initial data $u_{0,n}$, and constants $T_*>0$, $r>0$, independent of $n$, such that

$$
 m_n'(0)=V_n'(0)=0,\qquad
 E_n'(t)\ge\lambda_n r/2
 \quad(0\le t\le T_*/\lambda_n).
\tag{20}
$$

In particular, the initial entropy-increasing episode lasts at least $T_*/\lambda_n$, and its entropy gain is at least $rT_*/2$. This is a lower bound for a constructed family, with parameters chosen as above. It does not bound all bad-state lifetimes from above.

To prove it, fix the smooth profile family after its floor, smoothing scale, and spatial frequency have been chosen. Take $b_n$ approaching the zero of $H$ from the positive side. The data converge in every smooth norm, have a common positive lower bound, and satisfy $R(u_{0,n})\ge r>0$ after reducing $r$ if necessary. Moreover $D$ converges to a positive number, so $\lambda_n=D/H\to\infty$.

Use reaction time $\tau=\lambda_n t$ and write $\varepsilon_n=1/\lambda_n$. On $0\le\tau\le1$, scalar comparison gives common bounds $a\le u_n,v_n\le M$, with $a>0$: one can take $M$ greater than the initial upper bounds and $(1-\alpha)^{-1}$, then use $u_n\ge a_0e^{-M\tau}$. The one-dimensional resolvent satisfies $\|v_x\|_\infty\le M$ and $v_{xx}=v-u$. For $g=u_x$, $h=u_{xx}$, direct differentiation gives

$$
 \begin{aligned}
 g_\tau&=\varepsilon_n g_{xx}-\alpha v_xg_x
  +[1+(3\alpha-2)u-2\alpha v]g-\alpha u v_x,\\
 h_\tau&=\varepsilon_n h_{xx}-\alpha v_xh_x
  +[1+(4\alpha-2)u-3\alpha v]h
  +(3\alpha-2)g^2-3\alpha v_xg-\alpha u(v-u).
 \end{aligned}
\tag{21}
$$

The periodic maximum principle and Gronwall's inequality first bound $g$, then $h$, uniformly in $n$ on this interval. The equation for $u$ therefore bounds $\|u_\tau\|_\infty$ uniformly for $\varepsilon_n\le1$. The Fisher quantity $I$ has a uniform bound $I_*$, and the functional
$R(u)=\alpha\langle\log u\,(u-Bu)\rangle-\langle(u-1)^2\rangle$
is Lipschitz in the uniform norm on $a\le u\le M$. Thus
$|R(u_n(\tau))-R(u_{0,n})|\le L\tau$
with a common finite $L$. Increase $L$ to be positive if necessary. For all sufficiently large $n$, $\varepsilon_n I_*\le r/4$. Set
$T_* =\min\{1,r/(4L)\}$. Then

$$
 {dE_n\over d\tau}=-\varepsilon_n I+R(u_n(\tau))\ge r/2
 \quad(0\le\tau\le T_*),
$$

which is (20). Discarding finitely many terms of the sequence completes the claim.

## Exact residence time for a genuine mass imbalance

For completeness, the mass identity also gives a positive dynamical result. Along any positive periodic classical solution,

$$
 (\log m)'=-\lambda\mathcal R,
 \qquad \mathcal R={V\over m}-(1-m).
\tag{12}
$$

If $m_-\le m(t)\le m_+$ on an interval and $\mathcal R(t)\ge\delta>0$ throughout it, its length is at most

$$
 {1\over\lambda\delta}\log{m_+\over m_-}.
\tag{13}
$$

When $0<m_-\le m\le m_+<1$, the normalized excess
$V/[m(1-m)]\ge1+\delta$ instead gives

$$
 \text{length}\le {1\over\lambda\delta}
 \log{m_+(1-m_-)\over m_-(1-m_+)}.
\tag{14}
$$

This follows by differentiating $\log(m/(1-m))$. The identities also bound signed time integrals of the residual. They allow recurring intervals compensated by residuals of the other sign. The state in (1) has $\mathcal R(0)=\mathcal R'(0)=0$, because $m'=V'=0$, while its entropy increases. Thus this rigorous residence mechanism detects a genuine subset of bad trajectories and leaves moment-balanced bad states for a further spatial or temporal mechanism.

## Status

The displayed generator and moment equations are exact identities. The construction uses smooth approximation and continuity with all final parameters finite; (20) gives a positive family-dependent lower lifetime on the reaction time scale. The results do not assert a sharp lifetime, nonconvergence, a new stabilization threshold, or impossibility of averaged entropy dissipation.

## Reproduction and review

The [verification package](../verification/dynamics-20261016/README.md) records the exact checks. The reviewed original is retained as [`mean-variance-generator-obstruction.md`](../verification/dynamics-20261016/trajectory/mean-variance-generator-obstruction.md). This theory page renders the same mathematics and adds navigation. See the [AI mathematical review](../docs/reviews/moment-dynamics-20261016.md). External independent PDE review remains pending.
