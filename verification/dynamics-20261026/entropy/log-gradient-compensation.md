# Log-gradient compensation: exact cancellation and a fixed-box obstruction

Date: 2026-10-26. The cancellation was proposed in the interrupted 2026-10-16
research round. This note independently reconstructs it and proves a new
obstruction to its use as a global monotone functional.

## Model and scope

On a one-dimensional circle use normalized spatial averages and reaction time
\(\tau=\lambda t\). The complete equation is

\[
u_\tau=\varepsilon u_{xx}-\alpha(uv_x)_x+u(1-u),
\qquad v=Bu,\quad B=(I-\partial_{xx})^{-1},\quad
\varepsilon=1/\lambda.
\]

All identities below hold for smooth positive classical solutions. Set

\[
z=(\log u)_x,\qquad
J=\langle\log v-\log u\rangle,\quad
I=\langle z^2\rangle,\quad I_v=\langle(v_x/v)^2\rangle,
\]

\[
A=\left\langle\frac{B(u^2)-v^2}{v}\right\rangle,
\qquad C=\langle u v_x\partial_xB(1/v)\rangle.
\]

Jensen's inequality gives \(J\ge0\) and \(A\ge0\). In particular,
\(F=J+I/2\) is nonnegative.

## 1. An exact cancellation in the full PDE

The expanded equation for \(\log u\) is

\[
(\log u)_\tau
=\varepsilon(z_x+z^2)-\alpha v_xz+1-(1-\alpha)u-\alpha v.
\]

Differentiation in x gives

\[
z_\tau=\varepsilon(z_{xx}+2zz_x)-\alpha v_xz_x
       +[(2\alpha-1)u-\alpha v]z-\alpha v_x.
\]

Periodicity cancels \(\langle z^2z_x\rangle\), while
\(v_{xx}=v-u\). Thus

\[
\frac12 I_\tau
=-\varepsilon\langle z_x^2\rangle
 +\left\langle\left[\left(\frac{3\alpha}{2}-1\right)u
                   -\frac\alpha2v\right]z^2\right\rangle
 -\alpha\langle zv_x\rangle.                 \tag{1}
\]

Applying B to the full density equation and integrating the logarithmic
derivatives yields

\[
J_\tau=-\varepsilon(I-I_v)
       +\alpha\langle zv_x\rangle+\alpha C-A. \tag{2}
\]

For example, the reaction contribution to \(\langle\log v\rangle_\tau\)
is \(1-\langle B(u^2)/v\rangle=1-\langle u\rangle-A\);
the taxis contribution is exactly \(\alpha C\). Combining (1)--(2),

\[
F_\tau=-\varepsilon\{I-I_v+\langle z_x^2\rangle\}
-\left\langle\left[\left(1-\frac{3\alpha}{2}\right)u
                    +\frac\alpha2v\right]z^2\right\rangle
+\alpha C-A.                                \tag{3}
\]

This is an identity; no Fourier truncation is used. The principal cross
term \(\alpha\langle zv_x\rangle\) cancels exactly.

## 2. The remaining nonlocal correlation

Put \(w=B(1/v)\) and \(D=v^2-v_x^2\). The elliptic relation implies
\(D_x=2uv_x\). Consequently

\[
C=\frac12\langle D_xw_x\rangle
 =\frac12\langle(v^2-v_x^2)(1/v-B(1/v))\rangle. \tag{4}
\]

For every even density decreasing on half of the circle, \(C\le0\).
Indeed, the heat semigroup, and hence its positive resolvent average B,
preserves even monotonicity. Thus \(v_x\le0\) on the half-circle, while
\((1/v)_x\ge0\) and \(\partial_xB(1/v)\ge0\) there. The integrand in C
is nonpositive, and evenness handles the other half.

For general positive periodic densities, a sign theorem for C is left open
by this note. Formula (4) alone does not assign its sign: the values of
\(v^2-v_x^2\) need not be a single-valued function of v.

## 3. A smooth fixed-box family on which F grows

**Proposition.** There are smooth positive \(2\pi\)-periodic initial
densities \(u_N\), with the fixed bounds

\[
53/100\le u_N\le9/4,\qquad 53/100\le Bu_N\le24/25,
\]

and finite growth rates \(\lambda_N=N^4\), such that for every sufficiently
large integer N and every \(\alpha\in[9/10,1]\), the corresponding full
classical PDE has \(F_\tau(0)>0\). The lower threshold on N is independent
of alpha. Therefore F is not a monotone functional for all growth rates
and positive data in this fixed box.

**Proof.** Choose fixed smooth periodic cutoffs \(0\le\rho,\sigma\le1\)
with

* \(\operatorname{supp}\rho\subset(-1/8,1/8)\) and
  \(\rho=1\) on \([-3/32,3/32]\);
* \(\operatorname{supp}\sigma\subset(-1/16,1/16)\) and
  \(\sigma=1\) on \(J_0=[-1/32,1/32]\).

Set

\[
u_N(x)=\frac{53}{100}+\frac{147}{100}\rho(x)
                     +\frac14\sigma(x)\cos(Nx).                 \tag{5}
\]

The oscillation is supported where the background equals two, so the
stated density bounds hold. On the circle of length \(2\pi\), the Green
kernel of B is

\[
K(x)=\frac{\cosh(\pi-|x|)}{2\sinh\pi},\qquad |x|\le\pi,
\]

and its maximum \(\frac12\coth\pi\) is less than one. The perturbation
above 53/100 is nonnegative, at most 43/25, and supported on a set of
length at most 1/4. Therefore

\[
53/100\le v_N\le53/100+(43/25)(1/4)=24/25.       \tag{6}
\]

On the support of sigma one has \(u_N\ge7/4\). The coefficient of the
gradient term in (3) obeys, uniformly for \(\alpha\in[9/10,1]\),

\[
\left(1-\frac{3\alpha}{2}\right)u_N+\frac\alpha2v_N
\le -\frac7{20}\frac74+\frac9{20}\frac{24}{25}
=-\frac{361}{2000}.                            \tag{7}
\]

The maximum over alpha is attained at 9/10 because its alpha derivative
is \((-3u_N+v_N)/2<0\) in this region. Outside the support of sigma,
the density and its logarithmic gradient are the fixed smooth background
\(53/100+(147/100)\rho\). Thus this part of the gradient integral in (3)
has an absolute bound independent of N and alpha.

On \(J_0\), \(u_N=2+\frac14\cos(Nx)\), and hence

\[
z_N^2\ge\frac{N^2}{81}\sin^2(Nx).
\]

Since \(|J_0|=1/16\), for \(N\ge32\) direct integration gives

\[
\langle\mathbf1_{J_0}z_N^2\rangle
\ge\frac{N^2}{10368\pi}.                       \tag{8}
\]

The Green kernel also satisfies \(|K'|\le K\). With
\(a=53/100\) and \(M=9/4\), this gives

\[
|C|\le M^2/a,\qquad 0\le A\le M^2/a.           \tag{9}
\]

The cutoffs are fixed and \(u_N\ge a\); consequently there are finite
constants, independent of alpha and N, such that

\[
I_N\le C_1(1+N^2),\qquad
\langle (z_N)_x^2\rangle\le C_2(1+N^4).
\]

For \(\varepsilon_N=N^{-4}\), the potentially negative diffusion
contribution in (3) is bounded below by a fixed constant, because
\(-\varepsilon_N\{I_N-I_{v_N}+\langle(z_N)_x^2\rangle\}
\ge-\varepsilon_N\{I_N+\langle(z_N)_x^2\rangle\}\).
Using (7)--(9) in (3) yields

\[
F_\tau(0)\ge\frac{361}{20736000\pi}N^2-C_*.
\]

Here \(C_*\) depends only on the chosen cutoffs. This proves the proposition.
Every datum in (5) is smooth and strictly positive; local classical
existence suffices for the asserted initial derivative. No global theorem
at alpha=1 is invoked. The physical-time derivative has the same sign,
since \(F_t=\lambda_NF_\tau\).

## 4. A structural obstruction for every fixed density-only gradient weight

Let \(w\) be a fixed positive \(C^2\) function of the density, and define

\[
G_w=\frac12\langle w(u)z^2\rangle.
\]

The complete weighted identity is

\[
\begin{split}
(G_w)_\tau={}&-\varepsilon\langle w(u)z_x^2\rangle
 +\frac\varepsilon6\langle u^2w''(u)z^4\rangle
 -\alpha\langle w(u)zv_x\rangle\\
&+\frac12\left\langle
 \left\{uw'(u)[1-(1-\alpha)u-\alpha v]
 +w(u)[(3\alpha-2)u-\alpha v]\right\}z^2
\right\rangle.                                             \tag{10}
\end{split}
\]

To derive the diffusion part, the terms in \(z^2z_x\) have combined
coefficient \(2w-uw'/2\). Integration by parts turns them into
\(-uw'z^4/2+u^2w''z^4/6\); the first term cancels the remaining
\(uw'z^4/2\). The transport terms containing \(w'z^3v_x\) cancel in
the same way as in (1).

At a pair satisfying the local reaction balance
\((1-\alpha)h+\alpha r=1\), the coefficient in braces is exactly

\[
w(h)[(2\alpha-1)h-1].                            \tag{11}
\]

The derivative of the chosen weight has disappeared. In particular, at
\(h=2\), \(r=2-1/\alpha\), and \(\alpha\in[9/10,1]\), it is at least
\(3w(2)/5>0\).

**Proposition.** Fix a positive \(C^2\) weight w on a neighborhood of
\([53/100,9/4]\), independent of the growth rate. For every
\(\alpha\in[9/10,1]\), there are smooth positive \(2\pi\)-periodic
initial densities \(u_{\alpha,N}\) and \(\lambda_N=N^4\), for which

\[
53/100\le u_{\alpha,N}\le9/4,\qquad
53/100\le Bu_{\alpha,N}\le101/100,
\]

and \((J+G_w)_\tau(0)>0\) for every sufficiently large N. The threshold
on N can be chosen uniformly in alpha for this fixed weight.

**Proof.** First construct an actual smooth background having the balanced
pair \((2,2-1/\alpha)\) at the origin. Let \(\rho\) be a smooth even
cutoff, nonincreasing on \([0,\pi]\), equal to one in a neighborhood of
zero and supported on an interval of length less than \(1/8\). Put
\(\kappa_0=B\rho(0)<1/8\), and define

\[
r_\alpha=2-1/\alpha,\quad
\kappa_\alpha=\frac{r_\alpha-53/100}{147/100},\quad
\theta_\alpha=\frac{\kappa_\alpha-\kappa_0}{1-\kappa_0}.
\]

Here
\(323/1323\le\kappa_\alpha\le47/147\), so \(0<\theta_\alpha<1\).
The background

\[
\bar u_\alpha=53/100+(147/100)
 [\theta_\alpha+(1-\theta_\alpha)\rho]
\]

equals two near zero, satisfies \(\bar v_\alpha(0)=r_\alpha\), and has
\(\bar v_\alpha\le r_\alpha\le1\). The last assertion follows from
preservation of even monotonicity by B.

The expression in braces in (10) is uniformly positive in a sufficiently
small neighborhood of these balanced pairs, by (11), compactness of the
alpha interval, and continuity of w and w'. Choose a fixed small amplitude
\(0<d\le1/100\) and a cutoff sigma supported in a sufficiently small
part of the flat background region, equal to one on a nonempty fixed
interval. Set

\[
u_{\alpha,N}=\bar u_\alpha+d\sigma\cos(Nx).
\]

Shrinking d and the support of sigma makes the expression in braces at
least \(3w(2)/10\) throughout the micro-oscillation support, uniformly in
alpha and N. In fact, \(\|B(d\sigma\cos Nx)\|_\infty\le d\), and
\(\bar v_\alpha(x)-\bar v_\alpha(0)\) is uniformly small near zero.
The density and signal boxes in the proposition follow at once.
The signal perturbation also converges uniformly to zero: periodic
integration by parts in the Green-kernel convolution gives

\[
\|B(d\sigma\cos Nx)\|_\infty
\le\frac dN\{\|K'\|_1\|\sigma\|_\infty
                 +\|K\|_1\|\sigma'\|_\infty\}
\le\frac dN(1+\|\sigma'\|_\infty).
\]

The weak first derivative of K belongs to L1; its corner at zero causes
no extra term in this first integration by parts.

On the interval where sigma equals one, the positive gradient production
in (10) is at least \(cN^2\), with c>0 independent of alpha and N.
Outside its support the background is fixed and uniformly smooth in
alpha. For \(\varepsilon_N=N^{-4}\), both diffusion integrals in (10)
have absolute bounds independent of N. The remaining cross term is also
bounded: choose a primitive \(P'=w/u\) on the fixed density box, and use

\[
\langle w(u)zv_x\rangle
=\langle\partial_xP(u)v_x\rangle
=-\langle P(u)(v-u)\rangle.
\]

Finally, \(J_\tau\) in (2) is uniformly bounded. Its diffusion term is
bounded because \(I=O(N^2)\), and its first taxis term is
\(\langle zv_x\rangle=\langle\log u\,(u-v)\rangle\); A and C obey
the fixed-box bounds used in (9). Therefore
\((J+G_w)_\tau(0)\ge cN^2-C>0\) for all sufficiently large N.

The same mechanism applies to every fixed \(\alpha\in(2/3,1)\), for any
fixed positive \(C^2\) weight defined on a neighborhood of the resulting
alpha-dependent density box: choose
\(1/(2\alpha-1)<h<1/(1-\alpha)\) and
\(r=[1-(1-\alpha)h]/\alpha>0\), then realize this balanced pair by
the same background construction. For alpha=1 use any h>1 and r=1.

The weight is fixed as lambda varies in this proposition. A weight that
depends on the signal, spatial correlations, or the growth rate requires
a separate analysis.

## 5. What the construction identifies

The exact Jensen/log-gradient cancellation is valid. Its remaining local
coefficient changes sign at high density relative to the signal. Rapid
oscillations placed inside a narrow high-density region make that positive
production of order \(N^2\), while the nonlocal terms remain bounded.
Choosing a finite sufficiently large growth rate makes diffusion smaller
than this production. Thus proving \(C\le0\) for general profiles would
not make this particular F globally decreasing.

The fixed-weight obstruction identifies an additional limitation: changing
only the density weight cannot alter the sign in (11). A fixed-lambda
estimate using diffusion, a weight depending on both density and signal,
or a finite-time net-dissipation estimate remains a separate possibility.

## 6. Literature relationship

Gradient and Fisher-information corrections are established tools.
Cieslak, Fujie and Hosono,
[*Nonlinear Fisher information, corresponding functional inequalities and
applications*](https://arxiv.org/abs/2509.01475), 2025, develop nonlinear
Fisher-information evolution and applications to a one-dimensional fully
parabolic quasilinear chemotaxis system. Their application has nonlinear
diffusion and sensitivity and studies global existence. The model and
stabilization question in this note differ.

Kang, Kim and Seo,
[*Bounded weak solutions for Keller--Segel equations with generalized
diffusion and logistic source via an unbalanced Optimal Transport splitting
scheme*](https://arxiv.org/abs/2401.08188), version 5 (2026), treat bounded
weak solutions for a bounded-domain parabolic--elliptic logistic model
using transport/reaction splitting. This supplies relevant background for
the separation of transport and reaction; it does not supply the sign or
global monotonicity of F asserted here.

The present note makes no priority claim for the use of Fisher information.
Its project increment is the explicit cancellation (3), the nonlocal
representation (4), and the fixed-box obstruction to this specific
candidate functional. External independent PDE review remains pending.
