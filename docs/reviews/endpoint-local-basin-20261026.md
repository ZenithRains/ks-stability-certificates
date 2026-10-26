# Independent AI review: local basin uniform through alpha one

Review date: 2026-10-26. This is an independent AI analytic review; external
independent PDE review is a separate stage.

**Verdict: pass.** The theorem in `theory/endpoint-local-basin.md` holds for
fixed dimension and positive growth rate, uniformly for alpha in [0,1], on
R^d and on every flat torus. It supplies global continuation and
exponential stabilization for the stated small L-infinity initial-data
class. The constants retain their growth-rate dependence.

The reviewer read `AGENTS.md`, `docs/model.md`, milestone 13's scope, and
the reconstructed manuscript, and independently derived the kernel and
nonlinear estimates. The verifier and its receipt were independently
replayed as well.

## Independent kernel derivation

Put \(q=u-1\) and \(B=(I-\Delta)^{-1}\). Direct expansion gives

\[
q_t=A_\alpha q-\lambda q^2-
\alpha\lambda\nabla\cdot(q\nabla Bq),\qquad
A_\alpha=\Delta-\lambda(1-\alpha)-\alpha\lambda B.
\]

The decay symbol is
\(r_\alpha(s)=s+\lambda(1-\alpha)+\alpha\lambda/(1+s)\).
Its derivative with respect to \(\alpha\) is
\(-\lambda s/(1+s)\le0\), hence \(r_\alpha\ge r_1\).
Minimization of \(r_1\) gives the asserted positive \(\gamma\).
Also \(r_\alpha(s)\ge s\), so
\(r_\alpha(|\xi|^2)\ge(\gamma+|\xi|^2)/2\).

For \(m_t(\xi)=e^{-t r_\alpha(|\xi|^2)}\), let \(k_t\) be its inverse
Fourier transform. For an integer \(N>d/2\), weighted
Cauchy--Schwarz followed by Plancherel yields

\[
\|k_t\|_1\le C_{d,N}
\left(\sum_{|\kappa|\le N}
\|\partial_\xi^\kappa m_t\|_2^2\right)^{1/2}.
\]

All derivatives of \(r_\alpha(|\xi|^2)\) have polynomial bounds uniform
in \(\alpha\in[0,1]\). The product rule therefore gives, for \(t\ge1\),

\[
|\partial_\xi^\kappa m_t(\xi)|
\le C(1+t)^N(1+|\xi|)^{2N}
e^{-\gamma t/2-t|\xi|^2/2}.
\]

The Gaussian integral of the square of this bound is finite uniformly for
\(t\ge1\) after retaining the displayed time polynomial. Thus
\(\|k_t\|_1\le C(1+t)^N e^{-\gamma t/2}\le C_0e^{-\gamma t/4}\).
Applying the same argument to \(i\xi_jm_t\) controls the gradient for
\(t\ge1\).

For \(0<t\le1\), commute the heat semigroup with the bounded operator
\(e^{-\alpha\lambda tB}\); its operator norm is at most
\(e^{\lambda t}\). The heat gradient kernel has integral norm at most
\(c_dt^{-1/2}\), \(c_d=\sqrt{d/2}\). This proves genuine operator bounds

\[
\|S_\alpha(t)\|_{\infty\to\infty}\le C_0e^{-\omega t},\qquad
\|S_\alpha(t)\nabla\cdot\|_{\infty\to\infty}
\le C_1(1+t^{-1/2})e^{-\omega t},\quad \omega=\gamma/4.
\]

The second domain norm uses Euclidean norm for the vector field. This is a
kernel argument; it does not identify an \(L^\infty\) operator norm with a
Fourier spectral bound. Periodizing the scalar kernel and its gradient
cannot increase their integral norms. This proves the claimed independence
from the periods and the shape of a flat lattice quotient.

## Independent nonlinear closure

The heat representation of \(B\) gives
\(\|\nabla Bq\|_\infty\le b_d\|q\|_\infty\), with
\(b_d=c_d\sqrt\pi\). With \(\nu=\omega/2\), the weighted supremum
\(Y_T=\sup_{0\le t\le T}e^{\nu t}\|q(t)\|_\infty\) obeys

\[
Y_T\le C_0\|q_0\|_\infty+K Y_T^2,\qquad
K=\lambda\left[\frac{C_0}{\nu}
+b_dC_1\left(\frac1\nu+\frac{\sqrt\pi}{\sqrt\nu}\right)\right].
\]

The exponent in a Duhamel integrand, with \(r=t-s\), is exactly
\(e^{\nu t-\omega r-2\nu s}=e^{-\nu r-\nu s}\le e^{-\nu r}\).
The integrals are consequently \(1/\nu\) and
\(\sqrt\pi/\sqrt\nu\), as stated.

For
\(\delta\le\min\{(4C_0)^{-1},(8C_0K)^{-1}\}\), the first-crossing
argument excludes \(Y_T=2C_0\|q_0\|_\infty\). The bound keeps
\(\|q(t)\|_\infty\le1/2\). The same integrable heat-gradient kernel
supplies a local mild construction and a continuation criterion based on
the density supremum. Thus the conclusion includes global continuation,
positivity, and exponential convergence for the local-data class, even at
\(\alpha=1\). Applying \(B\) and \(\nabla B\) transfers the estimate
to \(v-1\) in \(W^{1,\infty}\).

## Explicit one-dimensional constants

Using the convention
\(k(x)=(2\pi)^{-1}\int e^{ix\xi}m(\xi)\,d\xi\), the weighted bound is

\[
\|k\|_1\le2^{-1/2}(\|m\|_2^2+\|m'\|_2^2)^{1/2}.
\]

Since
\(|\partial_\xi[r_\alpha(\xi^2)]|\le2(1+\lambda)|\xi|\), the two
Gaussian integrals give

\[
\|k_t\|_1\le\frac{\pi^{1/4}}{\sqrt2}e^{-\gamma t/2}
\big[t^{-1/2}+2(1+\lambda)^2t^{1/2}\big]^{1/2}.
\]

Write \(h=(1+\lambda)^{-1}\). For \(t\ge h\), the square bracket is
at most \(3(1+\lambda)^2t^{1/2}\). Because
\(\pi^{1/4}\sqrt{3/2}<2\) and
\(t^{1/4}e^{-\gamma t/4}\le\gamma^{-1/4}\), a valid constant is

\[
C_0=4+2(1+\lambda)\max\{1,\gamma^{-1/4}\}.
\]

For \(t\le h\), the requisite small-time factor is bounded by
\(e^{(\lambda+\gamma/4)t}\le e^{5/4}<4\), using \(\gamma\le\lambda\).
For the gradient at \(t\ge h\), use
\(\partial_xS(t)=\partial_xS(h)S(t-h)\). Together with the small-time
estimate this permits \(C_1=4c_1\sqrt{1+\lambda}C_0\).

At \(\lambda=100\), the choices
\(\gamma=19\), \(\nu=19/8\), \(C_0=206\), \(C_1=9064\) are valid.
The last constant uses \(c_1<1\) and \(\sqrt{101}<11\).
Using \(b_1<2\), \(1/\nu<1/2\), and
\(\sqrt\pi/\sqrt\nu<2\) gives \(K\le4542300\).
For \(\delta=10^{-10}\),

\[
8C_0K\delta=0.74857104<1,\qquad
4C_0\delta=8.24\cdot10^{-8}<1.
\]

The density prefactor is \(2C_0=412\). The accompanying independent
standard-library check verifies these rational inequalities and a rational
Taylor upper bound for \(e^{5/4}<4\).

