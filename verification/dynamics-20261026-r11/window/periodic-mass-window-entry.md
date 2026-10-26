# A total-mass window certificate for periodic stabilization

Date: 2026-10-26. New research increment following PRs #66--#73.

## Statement and scope

Let \(\mathbb T_L^d=\prod_{j=1}^d\mathbb R/(L_j\mathbb Z)\), with
normalized spatial average \(\langle\cdot\rangle\). Fix \(d\ge1\),
\(\lambda>0\), and a global density ceiling \(M\ge1\). For
\(\alpha\in[0,1]\), consider a global positive classical solution of

\[
u_\tau=\varepsilon\Delta u-\alpha\nabla\cdot(u\nabla v)+u(1-u),
\qquad v=(I-\Delta)^{-1}u,\qquad \varepsilon=1/\lambda,
\tag{1}
\]

with \(0<u\le M\). Here \(\tau=\lambda t\) is reaction time.
The ceiling is a hypothesis, including at \(\alpha=1\).

There is a positive, explicitly specified threshold \(q_*\), depending
on \(d,\lambda,M\) and the periods, but independent of
\(\alpha\in[0,1]\), with the following property. Define

\[
m(\tau)=\langle u(\tau)\rangle,
\qquad h(\tau)=1-m(\tau),
\qquad Q(\tau)=\langle(u(\tau)-1)^2\rangle.
\tag{2}
\]

If, for some \(s\ge0\) and \(T>0\),

\[
\mathcal W_T(s):=
\frac{h(s+T)-e^{-T}h(s)}{1-e^{-T}}\le q_*,
\tag{3}
\]

then the solution stabilizes exponentially in the uniform norm. The
signal also converges in \(W^{1,\infty}\). The exponential rate may be
taken to be \(\gamma/(8\lambda)\) in reaction time, where
\(\gamma=\lambda\) for \(\lambda\le1\) and
\(\gamma=2\sqrt\lambda-1\) for \(\lambda>1\).

For every fixed \(T>0\), stabilization is equivalent to the existence
of a window satisfying (3). It is also equivalent to

\[
\limsup_{\tau\to\infty}m(\tau)=1.
\tag{4}
\]

Thus two total-mass observations give a sufficient entry certificate.
Every trajectory which does not stabilize satisfies the quantitative
alternative

\[
Q(\tau)>q_*\quad\text{for every }\tau\ge0,
\qquad \limsup_{\tau\to\infty}m(\tau)\le1-q_*.
\tag{5}
\]

The theorem is a conditional trajectory certificate on a fixed compact
periodic domain. It does not establish that every trajectory satisfies
(3), and it does not change the general-data coefficient record.

## 1. The exact scalar balance

The divergence terms in (1) have zero spatial average. Consequently

\[
m'=m-\langle u^2\rangle=1-m-Q,
\qquad h'+h=Q.
\tag{6}
\]

Multiplication by the integrating factor gives the exact identity

\[
h(s+T)-e^{-T}h(s)
=\int_0^T e^{-(T-r)}Q(s+r)\,dr.
\tag{7}
\]

In particular \(\mathcal W_T(s)\ge0\). The quantity in (3) is exactly
a positively weighted time average of the squared density error; it is
not an estimate of that error. If it is at most \(q_*\), continuity
provides an \(r\in[0,T]\) with \(Q(s+r)\le q_*\).

## 2. From one small mean squared error to entry

Use the local-basin radius \(\delta(d,\lambda)>0\) from
`theory/endpoint-local-basin.md`. Let \(D(d,\lambda,M)\) be the
constant in `theory/square-root-signal-entry.md`, and put

\[
\eta_* =\min\{1,(\delta/D)^2\}.
\tag{8}
\]

Those two previously proved results imply the following fact: if
\(\|v(\tau_0)-1\|_\infty\le\eta_*\), then the trajectory enters the
local basin and stabilizes exponentially. The signal-entry waiting time
is at most \(\lambda\sqrt{\eta_*}\) in reaction time. The global
ceiling \(M\) supplies the required bound during this waiting interval.

We now give explicit sufficient mean-square thresholds for (8).

### A sharper threshold in dimensions at most three

For dual frequencies
\(k_n=(2\pi n_1/L_1,\ldots,2\pi n_d/L_d)\), set

\[
S_L=\sum_{n\in\mathbb Z^d}(1+|k_n|^2)^{-2}.
\tag{9}
\]

This sum is finite for \(d\le3\). Fourier expansion and Parseval,
with normalized averages, give

\[
\|v-1\|_\infty\le\sqrt{S_L}\,\sqrt Q.
\tag{10}
\]

Hence one may take

\[
q_* =\eta_*^2/S_L\qquad(d\le3).
\tag{11}
\]

In dimension one, writing the period as \(L\), the constant is

\[
S_L=\frac{L(L+\sinh L)}{8\sinh^2(L/2)}.
\tag{12}
\]

Indeed the Green kernel on \([-L/2,L/2]\) is
\(K_L(x)=\cosh(L/2-|x|)/(2\sinh(L/2))\), and
\(S_L=L\int_{-L/2}^{L/2}K_L^2\,dx\).
For the standard circle \(L=2\pi\), rational series bounds give
\(8/5<S_L<13/8\). The fully rational choice
\(q_*=(8/13)\eta_*^2\) is therefore sufficient.

### A threshold in every dimension

Put

\[
A=\max\{1,M-1\},\qquad
\ell=\frac{\eta_*}{2A},\qquad
R_L(\ell)=\prod_{j=1}^d\left(1+\frac{L_j}{\sqrt{8\pi\ell}}\right).
\tag{13}
\]

Since \(\|u-1\|_\infty\le A\), the resolvent heat representation
\(B=\int_0^\infty e^{-r}H_r\,dr\), split at \(r=\ell\), gives

\[
\|B(u-1)\|_\infty
\le A(1-e^{-\ell})
   +e^{-\ell}\sqrt{R_L(\ell)}\sqrt Q
\le\frac{\eta_*}{2}+\sqrt{R_L(\ell)}\sqrt Q.
\tag{14}
\]

For completeness, the heat-kernel estimate here follows directly from
Fourier coefficients:

\[
\|H_rq\|_\infty
\le\left(\sum_n e^{-2r|k_n|^2}\right)^{1/2}\|q\|_{L^2(\mathrm{avg})},
\]

and, for \(r\ge\ell\), the sum is at most \(R_L(\ell)\). In each
coordinate this follows from
\(\sum_{n\in\mathbb Z}e^{-a n^2}\le1+\sqrt{\pi/a}\).
Therefore the all-dimensional choice is

\[
q_* =\frac{\eta_*^2}{4R_L(\ell)}.
\tag{15}
\]

Either available threshold is valid. In dimensions at most three their
maximum is also valid. Both are uniform over \(\alpha\in[0,1]\).

## 3. Completion and the mass-deficit alternative

Equation (7) and (3) supply a time with \(Q\le q_*\). Section 2 then
proves stabilization. Conversely, stabilization gives \(Q\to0\), so
for any fixed \(T\) one has \(\mathcal W_T(s)\to0\).

If the trajectory does not stabilize, Section 2 forces
\(Q(\tau)>q_*\) at every time. Substitution into (7) yields, for
all \(s\ge0\) and \(T>0\),

\[
h(s+T)>q_*+e^{-T}(h(s)-q_*).
\tag{16}
\]

Taking \(s=0\) and \(T\to\infty\) proves (5). It also proves the
implication from (4) to stabilization. The reverse implication is
immediate from uniform convergence to one. No compactness of an omega
limit set and no differentiation of asymptotic extrema are needed.

## 4. Why the domain dependence is essential

The one-dimensional constant obeys \(S_L\sim L/4\) as \(L\to\infty\),
so the threshold (11) decreases with the domain length. This is the
expected cost of passing from a global spatial average to a uniform
bound. A fixed smooth nonzero compactly supported perturbation
\(u=1+q\), placed in increasingly long circles, has normalized
\(\langle q^2\rangle\to0\), while its resolvent-smoothed maximum stays
away from zero. On the whole line the same example has large-interval
mean exactly tending to one without being the equilibrium.

Thus a whole-space theorem needs spatially local observations controlled
uniformly over their centers. The scalar balance (6) applies here
because the periodic spatial average removes the flux exactly.

## 5. What the result resolves

The growth of a signal maximum can change sign along an actual solution,
as PR #71 shows. The certificate above collects an entire time window
through a different observable, total density. Logistic reaction makes
the squared error appear with its exact coefficient in (6); diffusion
and taxis cancel from that balance.

The unresolved global step is now precise on a fixed torus: establish
that every bounded positive trajectory has a window with
\(\mathcal W_T(s)\le q_*\), or otherwise exclude the persistent mean
deficit (5). The present theorem proves the entry implication and the
quantitative alternative, including the endpoint \(\alpha=1\) under
the stated global bound.

Arithmetic checks and an independent PDE review are separate. The
accompanying standard-library checker verifies the exact scalar
polynomial identity, zero-mode identities on rational Fourier fixtures,
and rational lower and upper
bounds used by an illustrative Fourier norm certificate. The proof
above supplies the continuum statement.
