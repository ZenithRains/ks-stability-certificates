# Sharpness of the instantaneous logarithmic-oscillation coefficient

Date: 2026-10-26. Companion to `growth-independent-periodic-stability.md`.

## Claim and its scope

On the circle of length L, use reaction time and the equation

\[
u_\tau=\varepsilon u_{xx}-\alpha(uv_x)_x+u(1-u),\qquad
v=(I-\partial_{xx})^{-1}u,
\]

where \(\varepsilon\ge0\) and \(0<\alpha<1\). Write

\[
\omega(\tau)=\log\frac{\max_x u(\tau,x)}{\min_xu(\tau,x)},\quad
\kappa_L=1-\operatorname{sech}(L/4),\quad
c_L=1-\alpha(1+\kappa_L).
\]

The companion theorem proves

\[
D^+\omega\le-c_L(\max u-\min u).                         \tag{1}
\]

Here \(D^+\) is the upper right Dini derivative. The coefficient
\(c_L\) is optimal among constants for a bound of form (1), valid for
all smooth positive data at the initial time. This remains true for
each fixed \(\varepsilon\ge0\), even when the density range is fixed
in advance as \([m,M]\), with \(0<m<M\).

In particular, if \(c_L<0\), there are smooth positive data for which
the true PDE initially increases \(\omega\). This is a sharp boundary
for this instantaneous contraction estimate. It is not a boundary for
eventual stabilization.

## A kernel extremizer with reversed density values at the witnesses

Let \(x_0=0\) and \(x_1=L/2\), modulo L. The periodic Green kernel is

\[
K_L(x)=\frac{\cosh(L/2-|x|)}{2\sinh(L/2)},
\qquad |x|\le L/2.
\]

Set \(H(y)=K_L(x_1-y)-K_L(x_0-y)\). Its integral is zero, and the
exact half-period kernel calculation gives

\[
\int H_+(y)\,dy=\kappa_L.                               \tag{2}
\]

For every \(\rho>0\), there is a smooth periodic function \(f\),
with \(0\le f\le1\), such that

\[
f=1\text{ near }x_0,\qquad f=0\text{ near }x_1,
\qquad \int Hf\ge\kappa_L-\rho.                         \tag{3}
\]

To construct it, approximate the indicator of \(\{H>0\}\) in L1
by smooth functions taking values in [0,1]. Then, on disjoint small
neighborhoods of the two witness points, replace the approximation by
one and zero respectively, using smooth cutoffs with plateaus. The
replacement keeps the range [0,1]. Since H is bounded, the changes in
its integral are bounded by its supremum times the L1 change. The
approximation and the two neighborhood lengths can make their combined
cost smaller than any prescribed \(\rho\). Thus (3) holds with exact
flat plateaus at the witnesses.

Put \(u_0=m+(M-m)f\). Its maximum and minimum are exactly M and m,
attained at \(x_0\) and \(x_1\). At both points its first and second
spatial derivatives vanish. Moreover,

\[
v_0(x_1)-v_0(x_0)
=(M-m)\int Hf\ge(M-m)(\kappa_L-\rho).                    \tag{4}
\]

The density maximum therefore lies at a comparatively low signal
value, and the density minimum at a comparatively high signal value.
The modifications creating these point values have arbitrarily small
effect on the signal difference.

## Evaluate the full PDE at the flat witnesses

For the smooth local classical evolution from this datum, flatness
makes both density diffusion and the transport derivative vanish at
the two witness points at time zero. The expanded PDE gives

\[
\left.\partial_\tau\log u(\tau,x_i)\right|_{\tau=0}
=1-(1-\alpha)u_0(x_i)-\alpha v_0(x_i).
\]

For all small positive times,

\[
\omega(\tau)\ge\log u(\tau,x_0)-\log u(\tau,x_1),
\]

with equality at zero. Consequently the lower right Dini derivative
satisfies

\[
D_+\omega(0)
\ge(M-m)\{-c_L-\alpha\rho\}.                            \tag{5}
\]

For any proposed coefficient \(\widetilde c>c_L\), choose
\(0<\rho<(\widetilde c-c_L)/\alpha\). Equation (5) contradicts a
universal estimate \(D^+\omega\le-\widetilde c(M-m)\).
This proves optimality. If \(c_L<0\), choosing
\(\rho<-c_L/\alpha\) makes the right side of (5) strictly positive,
so \(\omega(\tau)>\omega(0)\) for all sufficiently small positive
times. At \(c_L=0\), (5) rules out every strictly positive universal
coefficient of the form (1).

The construction is independent of epsilon because the witness
plateaus remove its initial contribution exactly. All parameter and
domain claims here concern an initial derivative. The positive
convergence theorem in the companion note uses \(c_L>0\); this
sharpness statement makes no assertion about the long-time dynamics
when \(c_L\le0\).

## Verification

The kernel coefficient is checked in the companion proof and its
independent review. The only additional ingredients are smooth L1
approximation with fixed plateaus and evaluation of the full PDE at
those plateaus. These are analytic statements; no sampled numerical
state is used as a substitute for the construction.
