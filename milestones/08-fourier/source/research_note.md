# Keller–Segel–Logistic Fourier research note

Date: 2026-10-14. Status: direct algebraic results and numerical exploration; not a proof of global stabilization for all alpha < 1.

## Equation and conventions

On a periodic line, with normalized spatial average,

\[
U_t=U_{xx}-\alpha\lambda\partial_x(U\partial_x V)+\lambda U(1-U),\qquad V=(1-\partial_x^2)^{-1}U,
\]

where \(0<\alpha<1\), \(\lambda>0\), and \(q=U-1\). Fourier coefficients are normalized so that \(\widehat{\cos(kx)}(\pm k)=1/2\).

## 1. An obstruction to every fixed positive quadratic Fourier Lyapunov functional

Take

\[
\alpha=\frac9{10},\quad\lambda=100,\quad
U_0(x)=\frac7{10}+\frac{133}{200}\cos(2x).
\]

Then \(7/200\le U_0\le273/200\). Direct substitution in the full PDE gives exactly

\[
U_t(0,x)=-\frac{889}{800}+\frac{532}{125}\cos(2x)+\frac{194579}{20000}\cos(4x).
\]

Let

\[
E_W(q)=\frac12\sum_{j\in\mathbb Z}W(j)|\widehat q(j)|^2,
\qquad W(-j)=W(j)>0.
\]

For any such quadratic functional differentiable along the smooth solution,

\[
E_W'(0)=\frac{2667}{8000}W(0)+\frac{17689}{12500}W(2)>0.
\]

The initially absent fourth Fourier mode makes no first-derivative contribution. Thus the same strictly positive smooth datum defeats every fixed positive diagonal Fourier weight, including all standard Sobolev weights and all quadratic combinations involving the Bessel potential. This is an obstruction to global pointwise-in-time monotonicity on the full positive state class, not to eventual monotonicity, finite-time contraction, or asymptotic stability.

### Parameter family

For \(U=c+A\cos(kx)\), set \(s=k^2\), \(\rho_s=s/(1+s)\), and assume \(0<A<c<1\). At that instant,

\[
c'=\lambda(c-c^2-A^2/2),\qquad
A'=A[-s+\lambda(1-(2-\alpha\rho_s)c)].
\]

Both the squared mean defect and the squared nonzero amplitude increase if

\[
A^2>2c(1-c),\qquad
\frac23<c<\frac{1-s/\lambda}{2-\alpha\rho_s}.
\]

A choice exists whenever

\[
2\alpha\frac{s}{1+s}>1+\frac{3s}{\lambda}.
\]

If the period can be chosen freely, optimizing over \(s>0\) gives the sufficient parameter region

\[
\alpha>\frac12,\qquad
\lambda>\frac{3}{(\sqrt{2\alpha}-1)^2}.
\]

This is a sufficient range for this particular counterexample family, not a complete characterization of quadratic Lyapunov functionals.

## 2. The newly generated harmonic supplies negative feedback

The symmetric quadratic symbol in the full-density Fourier equation is

\[
\mathfrak m(\xi;\eta,\zeta)
=-1+\frac\alpha2\,\xi\cdot\left(\frac\eta{1+|\eta|^2}+\frac\zeta{1+|\zeta|^2}\right),\qquad \xi=\eta+\zeta.
\]

For a frequency \(k\), let \(s=|k|^2\),

\[
G_s=\alpha\frac{s}{1+s}-\frac12,\qquad
H_s=1-\alpha s\left(\frac1{1+4s}-\frac1{2(1+s)}\right)>0.
\]

The interaction \(k+k\to2k\) has coefficient \(2G_s\), whereas \(2k+(-k)\to k\) has coefficient \(-H_s\). Every frequency satisfying the simultaneous quadratic-growth condition above has \(G_s>0\). Thus the generated second harmonic has a sign which feeds back negatively on the original harmonic.

For cosine amplitudes, writing \(U=c+A\cos(kx)+B\cos(2kx)+\cdots\), the displayed interactions are

\[
A'=\ell_1(c)A-\lambda H_s AB+\mathcal R_1,
\qquad
B'=\ell_2(c)B+\lambda G_s A^2+\mathcal R_2,
\]

where

\[
\ell_j(c)=-j^2s+\lambda\left[1-\left(2-\alpha\frac{j^2s}{1+j^2s}\right)c\right].
\]

The remainders contain all other frequency interactions and are not known to be small for large data.

For the explicit datum in Section 1,

\[
H_4=\frac{488}{425},\quad G_4=\frac{11}{50},\quad
B'(0)=\frac{194579}{20000}>0.
\]

Exact differentiation of the full PDE (without a Galerkin approximation) gives

\[
A''(0)=-\frac{1319734927}{2125000}\approx-621.05173035.
\]

The contribution from the newly generated harmonic is

\[
-\lambda H_4 A(0)B'(0)=-\frac{1578619427}{2125000};
\]

the remaining contributions sum to \(30457/250\). This proves an initial curvature effect, not long-time decay.

### Phase correlation in the general complex Fourier variables

Put \(a=\widehat U(k)\), \(b=\widehat U(2k)\), \(h=2\lambda H_s\), \(g=2\lambda G_s\). Then

\[
\dot a=\ell_1a-h\overline a b+R_1,\qquad
\dot b=\ell_2b+g a^2+R_2.
\]

The trilinear phase correlation

\[
C_k=\operatorname{Re}(a^2\overline b)
\]

satisfies the exact identity

\[
\dot C_k=(2\ell_1+\ell_2)C_k+g|a|^4-2h|a|^2|b|^2
+\operatorname{Re}(2a\overline b R_1+a^2\overline{R_2}).
\]

Also,

\[
\frac{d}{dt}|a|^2=2\ell_1|a|^2-2hC_k+2\operatorname{Re}(\overline aR_1).
\]

For \(G_s>0\), the positive quartic source \(g|a|^4\) creates a phase correlation that damps \(|a|^2\). The mixed quartic term and the full remainders prevent a global sign conclusion. These terms are a precise target for a dynamic compensation argument.

## 3. A separate obstruction to one-sided potential decay

For the same alpha and lambda, take

\[
U_0=\frac{99}{100}+\frac1{50}\cos x,
\qquad V_0=\frac{99}{100}+\frac1{100}\cos x\le1.
\]

Nevertheless,

\[
V_t(0,0)=\frac{4251}{10000}>0.
\]

Thus \((V-1)_+\) may be generated from zero even with \(0.97\le U_0\le1.01\). An independent decay estimate with right-hand side proportional only to the initial positive potential part cannot hold on this parameter range.

## 4. Numerical check

The companion simulation uses a cosine Fourier–Galerkin discretization, exact discrete coefficient convolution, and the BDF integrator in SciPy. It retains 16, 32, and 64 harmonics of the base frequency 2. At the listed output times, the largest difference between the 16- and 64-harmonic calculations in the mean, first two amplitudes, and L2 energy was approximately 1.78e-10. This is a resolution comparison, not a rigorous PDE error bound.

The data show an initial rise of quadratic energy followed by decay. Selected 64-harmonic outputs:

| t | mean U | cos(2x) amplitude | cos(4x) amplitude | (1/2) mean (U-1)^2 |
|---|---|---|---|---|
| 0 | 0.700000 | 0.665000 | 0 | 0.15555625 |
| 0.01 | 0.683039 | 0.676604 | 0.095500 | 0.16707813 |
| 0.05 | 0.822745 | 0.350676 | 0.131403 | 0.05249671 |
| 0.20 | 0.999990 | 0.002340 | 0.001292 | 0.000001791 |

## 5. Scope of the results

Sections 1–3 are direct identities and counterexamples, independently checked with exact rational arithmetic. They hold for periodic smooth positive initial data; the one-dimensional examples also embed in higher-dimensional periodic domains. Section 4 is numerical evidence for one trajectory.

These results do not establish arbitrary-growth-rate global stabilization for alpha < 1. They rule out two proposed globally monotone mechanisms and isolate an explicit dynamical phase-correlation mechanism. A useful next proof target is a coercive energy or a finite-time contraction estimate that controls the phase-correlation remainders without assuming small perturbations. Neither a two-mode closure nor signs of individual Fourier symbols supply that estimate.
