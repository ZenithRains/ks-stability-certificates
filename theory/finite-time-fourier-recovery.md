# Finite-time recovery of a Fourier energy-growth state

Date: 2026-10-16. This result concerns a positive smooth solution on the
one-dimensional circle of length $\pi$, with normalized spatial averages.
It establishes a finite-time contraction for the explicit initial state from
[milestone 08](../milestones/08-fourier/README.md).

## Theorem

Let $\alpha=9/10$, $\lambda=100$, and

$$
u_t=u_{xx}-90(uv_x)_x+100u(1-u),\qquad v=(I-\partial_{xx})^{-1}u,
\qquad u(0,x)=\frac7{10}+\frac{133}{200}\cos(2x).
$$

Define

$$
E(t)=\frac12\langle(u(t)-1)^2\rangle,\qquad
A(t)=2\langle u(t)\cos(2x)\rangle.
$$

The full PDE solution satisfies

$$
\begin{aligned}
A'(t)&<0 &&\text{for }\frac1{100}\le t\le\frac1{20},\\
E'(t)&<0 &&\text{for }\frac3{200}\le t\le\frac1{20},\\
E(1/20)&<\frac12E(0),&\qquad E(0)&=\frac{24889}{160000}.
\end{aligned}
$$

At $t=1/50$, the stronger bounds $E'<-1$ and $A'<-5$ hold,
and the spatial mean is increasing. At the initial time,
$E'(0)=349699/200000>0$. Hence the connected episode of positive energy
growth starting at zero ends before $t=3/200$.

The archived initial state makes every fixed positive diagonal Fourier
quadratic energy increase at $t=0$. The present conclusion tracks the
unweighted energy $E$ and its fundamental mode on the stated intervals.

## Full PDE validation

Write $\tau=100t$, $\varepsilon=1/100$, $B=(I-\partial_{xx})^{-1}$, and
$F(u)=\varepsilon u_{xx}-\alpha(u(Bu)_x)_x+u-u^2$.
A continuous approximate path $p$ uses spatial frequencies $2n$ with
$|n|\le36$ and degree-twelve time polynomials on 100 steps of length
$1/20$ in $\tau$. Integer arithmetic constructs all coefficients and
bounds the complete residual $r=p_\tau-F(p)$, including frequencies
through $|n|=72$.

The scalar comparison gives $0<u\le10$. For $w=u-p$ and $z=Bw$,
integration by parts gives

$$
\begin{aligned}
\frac12\frac{d}{d\tau}\|w\|_2^2={}&-\varepsilon\|w_x\|_2^2
+\left\langle\left[1-\left(1-\frac\alpha2\right)u
 -(1-\alpha)p-\frac\alpha2Bu\right]w^2\right\rangle\\
&-\alpha\langle pwz\rangle-\alpha\langle p_xwz_x\rangle
-\langle wr\rangle.
\end{aligned}
$$

Positivity and the resolvent multiplier bounds imply

$$
\frac{d}{d\tau}\|w\|_2\le
\left(1+\|p\|_\infty+\frac\alpha2\|p_x\|_\infty\right)\|w\|_2
+\|r\|_2.
$$

This estimate controls every Fourier mode of the true solution. Exact
per-step comparison bounds the error throughout each time interval.
For the energy derivative, the diffusion term has the one-sided estimate

$$
-\varepsilon\langle u_x^2-p_x^2\rangle
\le2\varepsilon\|p_{xx}\|_\infty\|u-p\|_2.
$$

The remaining cubic and resolvent terms admit explicit $L^2$ error bounds.
Combining these bounds with exact time-polynomial inequalities proves the
derivative signs. At $t=1/20$, the certificate gives

$$
E(p)=0.0524967073546\ldots,\qquad
|E(u)-E(p)|<0.000003831,
\qquad \frac12E(0)=0.077778125.
$$

The [complete derivation](../verification/dynamics-20261016/fourier/research_note.md)
specifies every residual and perturbation bound. The
[independent AI review](../docs/reviews/finite-time-fourier-20261016.md)
rederives the PDE estimates and independently checks the initial Fourier
jets. External independent PDE review remains pending.

## Dynamical interpretation

The fundamental harmonic creates a second harmonic with a phase that feeds
back against its growth. Initially,

$$
A''(0)=-\frac{1319734927}{2125000}<0.
$$

The full evolution certificate makes that feedback quantitative: the
fundamental turns downward, the total squared deviation turns downward,
and the net deviation falls below half its initial value within the stated
time window. This is a verified finite-time mechanism for a specified
trajectory. A uniform estimate over an admissible class of trajectories is
the next step toward a general stability criterion.

Run the [exact replay](../verification/dynamics-20261016/fourier/README.md)
to reproduce all assertions.
