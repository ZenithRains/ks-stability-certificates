# A whole-space local basin uniform through alpha one

Initial derivation: 2026-10-16. Reconstructed and independently checked:
2026-10-26. This note extends the local entry mechanism of
[milestone 13](../milestones/13-oscillatory/README.md).

## Theorem and scope

Consider

$$
u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u),
\qquad v=Bu,\quad B=(I-\Delta)^{-1}.
$$

Fix $d\ge1$ and $\lambda>0$. There are $\delta(d,\lambda)>0$ and
$C(d,\lambda)\ge1$, independent of $\alpha\in[0,1]$, such that every real
$u_0\in BUC(\mathbb R^d)$ with $\|u_0-1\|_\infty\le\delta$ generates a
global positive classical solution, classical for positive time, satisfying

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}
\le C\|u_0-1\|_\infty e^{-\nu t},\qquad
\nu=\frac\gamma8,
$$

where

$$
\gamma=
\begin{cases}
\lambda,&0<\lambda\le1,\\
2\sqrt\lambda-1,&\lambda>1.
\end{cases}
$$

The same constants apply to every flat torus by periodizing the
whole-space kernels. The constants retain their dependence on growth
rate and dimension. The theorem concerns a neighborhood of equilibrium,
including the endpoint $\alpha=1$.

## The actual convolution kernel

Write $q=u-1$. The linearized generator is

$$
A_\alpha=\Delta-\lambda(1-\alpha)-\alpha\lambda B,
\qquad r_\alpha(s)=s+\lambda(1-\alpha)+\frac{\alpha\lambda}{1+s}.
$$

Its Fourier symbol is $-r_\alpha(|\xi|^2)$. For $0\le\alpha\le1$,

$$
r_\alpha(s)\ge r_1(s)\ge\gamma,
\qquad r_\alpha(s)\ge s.
$$

Indeed $r_\alpha$ decreases with $\alpha$, and minimizing
$s+\lambda/(1+s)$ over $s\ge0$ gives the displayed $\gamma$.

These inequalities estimate the convolution kernel itself. Let
$m_t(\xi)=e^{-t r_\alpha(|\xi|^2)}$, let $k_t$ be its inverse Fourier
transform, and choose an integer $N>d/2$. Weighted Cauchy--Schwarz and
Plancherel give

$$
\|k_t\|_1\le C_{d,N}
\left(\sum_{|\kappa|\le N}\|\partial_\xi^\kappa m_t\|_2^2\right)^{1/2}.
$$

Every derivative of the rational part of $r_\alpha(|\xi|^2)$ has polynomial
growth uniformly in $\alpha\in[0,1]$. Repeated differentiation, together
with $r_\alpha(|\xi|^2)\ge(\gamma+|\xi|^2)/2$, yields for $t\ge1$

$$
|\partial_\xi^\kappa m_t(\xi)|
\le C_{d,\lambda,N}(1+t)^N(1+|\xi|)^{2N}
e^{-\gamma t/2-t|\xi|^2/2},\qquad |\kappa|\le N.
$$

Consequently $\|k_t\|_1\le C(1+t)^N e^{-\gamma t/2}$.
Apply the same argument to $i\xi_jm_t$ for the gradient. For $0<t\le1$,
use the commuting factorization

$$
S_\alpha(t)=e^{t\Delta}e^{-\lambda(1-\alpha)t}e^{-\alpha\lambda tB},
\qquad \|e^{-\alpha\lambda tB}\|_{\infty\to\infty}\le e^{\lambda t},
$$

and the heat-kernel gradient bound. Thus, with $\omega=\gamma/4$, finite
$C_0\ge1$ and $C_1>0$ depending only on $d,\lambda$ satisfy

$$
\|S_\alpha(t)\|_{\infty\to\infty}\le C_0e^{-\omega t},\qquad
\|S_\alpha(t)\nabla\cdot\|_{\infty\to\infty}
\le C_1(1+t^{-1/2})e^{-\omega t}.                 \tag{1}
$$

The input vector norm is pointwise Euclidean norm. Summing the kernel
and its gradient over any period lattice preserves these $L^1$ upper
bounds. This proves the period-uniform statement as well. Equation (1)
is established from kernels, rather than inferred solely from spectrum.

## Closing the full nonlinear equation

The exact perturbation equation is

$$
q_t=A_\alpha q-\lambda q^2
       -\alpha\lambda\nabla\cdot(q\nabla Bq).
$$

Set $c_d=\sqrt{d/2}$ and $b_d=c_d\sqrt\pi$. The heat representation of
$B$ gives $\|\nabla Bq\|_\infty\le b_d\|q\|_\infty$.
For $\nu=\omega/2$, define

$$
K=\lambda\left[\frac{C_0}{\nu}
 +b_dC_1\left(\frac1\nu+\frac{\sqrt\pi}{\sqrt\nu}\right)\right].
$$

Duhamel's formula implies, for
$Y_T=\sup_{0\le t\le T}e^{\nu t}\|q(t)\|_\infty$,

$$
Y_T\le C_0\|q_0\|_\infty+KY_T^2.                \tag{2}
$$

Indeed, putting $r=t-s$, the weighted convolution factor equals
$e^{\nu t-\omega r-2\nu s}=e^{-\nu r-\nu s}\le e^{-\nu r}$.
The resulting integrals are $1/\nu$ and $\sqrt\pi/\sqrt\nu$.
Choose

$$
\delta=\min\{(4C_0)^{-1},(8C_0K)^{-1}\}.
$$

At a first crossing $Y_T=2C_0\|q_0\|_\infty$, the right-hand side of (2)
is at most $3C_0\|q_0\|_\infty/2$. Continuity excludes the crossing.
Hence

$$
\|q(t)\|_\infty\le2C_0\|q_0\|_\infty e^{-\nu t}\le\tfrac12.
$$

The local mild construction uses the same integrable $t^{-1/2}$ kernel.
This bound continues the solution globally and keeps it positive.
Applying $B$ and $\nabla B$ proves the signal estimate.

## Explicit one-dimensional instance

For $d=1,\lambda=100$, uniformly over $\alpha\in[0,1]$, one may use

$$
C_0=206,\quad C_1=9064,\quad \nu=19/8,\quad
K\le4542300,\quad \delta=10^{-10}.
$$

Thus $\|u_0-1\|_\infty\le10^{-10}$ implies
$\|u(t)-1\|_\infty\le412\|u_0-1\|_\infty e^{-19t/8}$.

Here are explicit analytic inputs to these constants. In one dimension,
with inverse Fourier convention $(2\pi)^{-1}\int e^{ix\xi}m(\xi)d\xi$,

$$
\|k_t\|_1\le2^{-1/2}(\|m_t\|_2^2+\|m'_t\|_2^2)^{1/2}.
$$

Using $|\partial_\xi r_\alpha(\xi^2)|\le2(1+\lambda)|\xi|$ gives

$$
\|k_t\|_1\le\frac{\pi^{1/4}}{\sqrt2}e^{-\gamma t/2}
[t^{-1/2}+2(1+\lambda)^2t^{1/2}]^{1/2}.
$$

For $h=(1+\lambda)^{-1}$ and $t\ge h$, this is bounded by
$2(1+\lambda)\gamma^{-1/4}e^{-\gamma t/4}$.
For $t\le h$, the bounded-perturbation estimate suffices. A safe choice is
$C_0=4+2(1+\lambda)\max\{1,\gamma^{-1/4}\}$.
The heat estimate up to $h$ and
$\nabla S(t)=\nabla S(h)S(t-h)$ for $t\ge h$ give
$C_1=4c_1\sqrt{1+\lambda}C_0$; replacing it by $9064$ is valid here.
Finally $b_1<2$, $1/\nu<1/2$ and $\sqrt\pi/\sqrt\nu<2$ give the stated
upper bound on $K$.

The [rational replay](../verification/dynamics-20261026/local-basin/verify_explicit_basin.py)
checks the final bootstrap specialization. The
[independent AI review](../docs/reviews/endpoint-local-basin-20261026.md) checks
the kernel and PDE arguments separately. External PDE review is pending.

The earlier local estimate had a rate proportional to $\lambda(1-\alpha)$.
Keeping diffusion and the nonlocal linear term together gives a positive
rate through $\alpha=1$ at fixed $\lambda$. This uses standard kernel and
nonlinear stability arguments; no literature-priority claim is made.
The general-data task remains entry into this neighborhood.
