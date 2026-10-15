# Known small-growth starting point

Use the model
\[
u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u),
\qquad v=(I-\Delta)^{-1}u,\qquad \alpha=\chi/\mu.
\]
The existing sufficient entropy balance is
\[
\alpha^2\lambda<16,\qquad\text{equivalently }\mu>\chi\sqrt\lambda/4.
\]
Together with the standing condition \(\mu>\chi\), it covers every
\(0<\lambda\le16\). The restriction on the growth rate is part of this
starting point; the subsequent all-growth coefficient improvements address
the remaining regime.

## Attribution and domain

Chen, Ruau and Shen, *Chemotaxis models with signal-dependent sensitivity and
a logistic-type source, II: Persistence and stabilization*,
[arXiv:2604.02599v1](https://arxiv.org/html/2604.02599v1), Theorem 2.4(i),
formula (2.13), and Section 7.1, prove a bounded smooth Neumann-domain result.
Set their sensitivity exponent beta=0, m=gamma=1, logistic exponent alpha=1,
signal coefficients mu=nu=1, growth a=lambda, and damping b=mu in the present
notation. Their threshold becomes chi < 4*mu/sqrt(lambda).
The parameter names in the paper and in this repository have different roles.
This is a cited starting point, with no priority claim by this project.

For the whole-space general-data comparison, the classical reference
Salako--Shen (2017), Theorem 1.8, uses mu>2*chi:
[doi:10.1016/j.jde.2017.02.011](https://doi.org/10.1016/j.jde.2017.02.011).
Its [2023 corrigendum](https://www.sciencedirect.com/science/article/pii/S0022039623006083)
must be read with the original. A bounded-domain theorem alone does not
supply a theorem on R^d. The whole-space calculation below states the
additional analytic hypothesis explicitly.

## Entropy mechanism

On a periodic cell or bounded Neumann domain, put
\[
E=\int(u-1-\log u),\quad I=\int|\nabla\log u|^2,
\quad Q=\int(u-1)^2,\quad z=v-1.
\]
For a positive smooth solution,
\[
E'=-I-\lambda Q+\alpha\lambda\int\nabla\log u\cdot\nabla z.
\]
The elliptic equation gives \(\|\nabla z\|_2\le\frac12\|u-1\|_2\).
For example, testing by z and completing a square gives
\(\|\nabla z\|_2^2\le \|u-1\|_2\|z\|_2-\|z\|_2^2\le Q/4\).
Consequently
\[
E'\le-\left(1-\frac{\alpha\sqrt\lambda}{4}\right)(I+\lambda Q).
\]
The coefficient is strictly positive under the displayed condition.

## Conditional whole-space localization

Assume, in addition to global classical boundedness, that after some time
\(0<m\le u(x,t)\le M\) uniformly. The following calculation extends the
coercive balance to nonintegrable perturbations; it is recorded separately
from the domain of the cited theorem. Persistence and positive-time
regularity remain analytic prerequisites.

Let \(\phi_{\epsilon,y}=e^{-\epsilon\sqrt{1+|x-y|^2}}\), so
\(|\nabla\phi|\le\epsilon\phi\) and \(\Delta\phi\le\epsilon^2\phi\).
All integrals below include this weight. Write
\(G=\|\nabla z\|_{L^2(\phi)}\), \(Z=\|z\|_{L^2(\phi)}\),
\(P=\|u-1\|_{L^2(\phi)}\). The elliptic test yields
\[
G^2+Z^2\le PZ+\epsilon ZG,
\qquad G\le P/(2-\epsilon)\quad(0<\epsilon<2).
\]
The second inequality follows by maximizing the quadratic in Z:
\(G^2\le(P+\epsilon G)^2/4\).
The exact weighted entropy identity is
\[
E_y'=-I_y-\lambda Q_y+\alpha\lambda\int\phi\nabla\log u\cdot\nabla z
+\int\Delta\phi\,h(u)+\alpha\lambda\int(u-1)\nabla\phi\cdot\nabla z.
\]
Thus, with \(c_\epsilon=(2-\epsilon)^{-1}\),
\[
E_y'\le-\left(1-\frac{\alpha\sqrt\lambda\,c_\epsilon}{2}\right)
(I_y+\lambda Q_y)+\epsilon^2E_y+\alpha\lambda\epsilon c_\epsilon Q_y.
\]
On [m,M], \(cQ_y\le E_y\le CQ_y\), uniformly in the translation y.
When \(\alpha^2\lambda<16\), choose epsilon sufficiently small and absorb
both errors to obtain \(E_y'\le-\omega E_y\), with constants independent
of y. Uniform positive-time spatial Holder bounds then convert this
translated weighted decay into uniform decay of u-1; Bessel convolution
gives decay of v-1 in W1,infinity. This conditional argument supplies the
localization bridge under the stated eventual lower bound, with no finite
mass assumption.

## Verification boundary

`verify.py` checks the scalar algebra and the sharp multiplier factorization.
It does not verify existence, persistence, weighted integrations, or the
Holder-to-supremum passage. The literature attribution was checked against
the versioned primary source on 2026-10-15.
