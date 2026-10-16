# One-dimensional stabilization through alpha=9127/10000

For every $\lambda>0$ and $0<\alpha\le9127/10000=0.9127$, a global bounded classical solution of the normalized logistic Keller–Segel system on $\mathbb R$, with $u_0\in BUC(\mathbb R)$ and $\inf u_0>0$, satisfies

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}
\le Ce^{-\omega t},\qquad t\ge1,
$$

with positive constants depending on the parameters and datum. The physical damping condition is $\mu\ge10000\chi/9127$.

The [fixed coefficient record](../certificates-piecewise-1d/one-d-09127/coefficients.json) uses the existing [piecewise one-dimensional contract](../docs/contract-piecewise-1d.md), with the same initial-data class, positive-potential energy, whole-space localization and smaller-parameter identities.

## Exact comparison rectangle

The endpoint parameters are

$$
\alpha_0=\frac{9127}{10000},\qquad
 a=\frac{1340758019}{2500000000},\qquad
 V=\frac{10443527217}{10000000000},\qquad
 M=\frac{29239178883}{5000000000}.
$$

The signal square uses updated rational $S,P$. Six positive normalized Gamma atoms, with rate $6$ and degrees $28,29,41,42,53,64$, define its exact adjoint test and squared norm. Seven strict scalar stages establish the final density floor $a$ and signal ceiling $V$; the strict upper-density comparison establishes $M$.

The frozen checker reconstructs the square remainders, adjoint polynomial, two-half-line Cauchy norm and each stage from the fixed descriptor. The comparison proof and its smaller-$\alpha$ compatibility are those of the [positive-floor comparison](../docs/contract-piecewise-1d.md#positive-floor-signal-comparison).

## Fixed entropy and global normalization

The witness has nineteen density-curvature intervals and fourteen modified-signal-derivative intervals, each with polynomial degree at most four. Integration from $h(1)=h'(1)=G(1)=0$ fixes every continuity constant. Thus $h\in C^{1,1}$ is uniformly convex and $G$ is Lipschitz and continuous.

For $H(s)=s h'(s)-h(s)$ and $R(s)=s(s-1)h'(s)$, the coefficient record establishes positive constants $h_0,m_0,\delta$ with

$$
h''\ge h_0,\qquad G'(r)-c\alpha_0r\ge m_0,
$$

and

$$
R(s)-[\alpha_0H(s)+G(r)](s-r)+cs(s-1)(r-1)
\ge\delta[(s-1)^2+(r-1)^2]
$$

on the entire rectangle $[a,M]\times[a,V]$.

Define the homogeneous global mass

$$
\mathcal N=\int_a^M h''(s)\,ds
+\int_a^V[G'(r)-c\alpha_0r]\,dr+c.
$$

The [exact normalization record](../certificates-piecewise-1d/one-d-09127/global-normalization.json) gives

$$
\frac{\delta}{\mathcal N}=\frac{41813}{5000000000}
=0.0000083626.
$$

In the Legendre representation, both integrals equal the sum of each interval length times its zeroth coefficient divided by the common denominator. The search uses global mass one; exact common scaling imposes the frozen normalization $h''(1-)+h''(1+)=2$ while preserving $\delta/\mathcal N$.

## Complete verification and stabilization

The [frozen arithmetic receipt](../verification/continuum-20261016/alpha-09127-frozen-receipt.json) regenerates 303 checks: nineteen curvature checks, fourteen modified-derivative checks, and 270 joint checks covering all $19\cdot14$ segment products. The four equilibrium products each have two triangular charts, retaining every directional quadratic limit at zero radius. The complete covers have 678 leaves and maximum depth 13. The archived subdivision matches the regenerated checks.

The existing [piecewise positive-potential proof](../docs/contract-piecewise-1d.md#piecewise-regularity-and-positive-nonlocal-energy) converts these strict margins into weighted entropy decay, followed by uniform density and Bessel-resolvent signal decay. For $\theta=\alpha/\alpha_0$, scale both $c$ and $G$ by $\theta$; the verified joint and gradient identities establish the entire interval $0<\alpha\le\alpha_0$.

The [independent arithmetic review](../verification/continuum-20261016/reviews/alpha-09127-independent-review.json) reconstructs the integrated polynomials, floor chain, rational complete covers and frozen source bindings. The [targeted arithmetic controls](../verification/continuum-20261016/reviews/alpha-09127-controls.json) also reconstruct the global mass by exact antiderivatives and reject nine false parameter, floor, curvature, margin and cover claims. Arithmetic status is `algebra-certified`; external independent mathematical review has status `pending`.

## Reproduction

From the repository root:

```sh
python -m checker_piecewise_1d certificates-piecewise-1d/one-d-09127 --output fresh-alpha-09127.json
python verification/continuation-20261015/one-d-09125-review.py certificates-piecewise-1d/one-d-09127 --repo . --receipt fresh-alpha-09127.json --output fresh-alpha-09127-review.json
python verification/continuum-20261016/reviews/review_endpoint_controls.py certificates-piecewise-1d/one-d-09127 --repo . --receipt fresh-alpha-09127.json --output fresh-alpha-09127-controls.json
```
