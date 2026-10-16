# Finite piecewise-polynomial realization of every positive regular margin

Research date: 2026-10-16. Independent AI review: [record](../docs/reviews/finite-piece-completeness-20261016.md). Reproduction: [instructions](../verification/continuum-20261016/finite-piece/README.md). Scope: the fixed-rectangle, one-dimensional positive-potential coefficient problem. This note supplies a representation theorem; the comparison estimates supplying a rectangle and the PDE stabilization argument remain separate inputs. The PDE context is normalized logistic Keller–Segel on the real line, every fixed lambda > 0, global bounded classical solutions, and BUC initial density with positive infimum.

Fix

$$
0<\alpha<1,\qquad 0<a<1<V\le M,\qquad
R=[a,M]\times[a,V],\qquad \beta=1-\alpha.
$$

An admissible regular triple has bounded nonnegative densities
$k=h''$, $m=G'-c\alpha r$, and $c\ge0$, with
$h(1)=h'(1)=G(1)=0$. Its mass and joint expression are

$$
N=\int_a^M k+\int_a^V m+c,
$$

$$
D(s,r)=s(s-1)h'(s)-[\alpha(sh'(s)-h(s))+G(r)](s-r)
       +cs(s-1)(r-1).
$$

Write $W=(s-1)^2+(r-1)^2$.

## The theorem

Suppose $N=1$ and $D\ge\delta W$ on all of $R$, where $\delta>0$. For every $\eta>0$ there is another mass-one admissible triple with

$$
D_{\rm fin}\ge(\delta-\eta)W
$$

whose density $k_{\rm fin}$ is constant on finitely many intervals and whose density $m_{\rm fin}$ is polynomial of degree at most one on finitely many intervals. Both densities can have strictly positive lower bounds. Thus the corresponding entropy is piecewise quadratic and the signal multiplier is piecewise quadratic. The two sides of the anchor 1 may have different second derivatives.

If $\alpha,a,M,V$ are rational, all partition points, polynomial coefficients, and $c$ can be rational. The number and widths of the intervals depend on the witness and the prescribed loss; no uniform complexity bound is claimed.

Combined with the proved [coupled-resolvent regularization theorem](continuum-regularization-gap.md), this gives

$$
P_{\rm finite\ piecewise}=P_{\rm reg}=P_{\rm ac}=P_{\rm BV}.
$$

In particular, positive feasibility of the completed continuum problem is equivalent to positive feasibility of a finite piecewise-polynomial problem with unrestricted finite partition size. The theorem concerns the full function class; a fixed checker may impose additional degree, segment-count, or representation restrictions.

## 1. Strict shape margins cost arbitrarily little joint margin

Add a constant $\varepsilon>0$ to each of $k,m$, leaving $c$ fixed. The primitive changes are

$$
\Delta h'=\varepsilon(s-1),\qquad
\Delta h=\tfrac\varepsilon2(s-1)^2,
\qquad\Delta G=\varepsilon(r-1).
$$

The joint changes by at most $C\varepsilon W$, with a finite constant depending only on the rectangle and alpha. For example, the direct kernel bound gives

$$
C=M(1+3\alpha/2)+3/2.
$$

The new mass is $1+\varepsilon[(M-a)+(V-a)]$. Dividing the triple by this mass gives a normalized witness whose margin tends to delta and whose two shape densities have a common positive lower bound $\kappa$. It therefore suffices to prove the approximation assertion for

$$
k\ge\kappa>0,\qquad m\ge\kappa>0.
\tag{1}
$$

All remaining losses can be made arbitrarily small. In Sections 2–5, delta denotes the margin of this strict-shape witness.

## 2. Four compatible tangent slopes exist

Use shifted coordinates $q=s-1,z=r-1$ and write

$$
p(q)=h'(1+q),\quad g(z)=G(1+z),\quad H(q)=h(1+q).
$$

Choose finite Lipschitz bounds $K,B>0$ for $p,g$, respectively. Thus

$$
|p(q)|\le K|q|,\qquad |g(z)|\le B|z|,
\qquad |H(q)|\le Kq^2/2.
\tag{2}
$$

The quadratic-order expression is

$$
L(q,z;p,g,c)=(\beta q+\alpha z)p-(q-z)g+cqz.
\tag{3}
$$

There is an exact identity

$$
D=L+q^2p-\alpha qp(q-z)+\alpha H(q-z)+cq^2z.
\tag{4}
$$

Consequently, for $\rho=\max(|q|,|z|)$,

$$
|D-L|\le C_R\rho W,\qquad C_R=K(1+3\alpha)+c.
\tag{5}
$$

For each sign $\sigma,\tau\in\{-,+\}$, consider the bounded functions

$$
A_\sigma(t)=\frac{p(\sigma e^{-t})}{\sigma e^{-t}},\qquad
B_\tau(t)=\frac{g(\tau e^{-t})}{\tau e^{-t}}.
$$

Choose $t_0$ so that all these arguments are in their domains for $t\ge t_0$. Take their four simultaneous Cesaro averages on $[t_0,t_0+T]$. Along a sequence $T\to\infty$, the average vector converges to

$$
(k_-,k_+,b_-,b_+).
$$

The strict shape bounds imply

$$
\kappa\le k_\sigma\le K,
\qquad c\alpha+\kappa\le b_\tau\le B.
\tag{6}
$$

For the second lower bound, integrate $G'(r)\ge c\alpha r+\kappa$:
$g(z)/z\ge c\alpha(1+z/2)+\kappa$, whose averaged error tends to zero.

For every fixed real $x,y$ with $|x|,|y|\le1$, substitute
$q=e^{-t}x,z=e^{-t}y$ into the joint inequality and divide by $e^{-2t}$. If $x\ne0$, its density ratio is $A_\sigma(t-\log|x|)$; the analogous signal ratio is $B_\tau(t-\log|y|)$. A fixed translation changes the Cesaro average of a bounded function by at most

$$
\frac{2\|f\|_\infty|\log|x||}{T}.
$$

The averaged remainder in (5) tends to zero. Taking the same convergent subsequence therefore gives

$$
\beta k_\sigma x^2+
(\alpha k_\sigma-b_\tau+c)xy+b_\tau y^2
\ge\delta(x^2+y^2)
\tag{7}
$$

in every sign quadrant. Axis cases follow directly, and homogeneity extends (7) to every real pair $x,y$. All four inequalities use one common set of slopes, since the averaging windows were shared.

This argument requires bounded curvatures, but requires no pointwise curvature limit at the anchor.

## 3. A slow logarithmic cutoff patches the tangent into the witness

Choose an outer radius $e>0$, smaller than all four distances from the anchor to the interval endpoints, and a small $\ell>0$. For $t>0$, put

$$
\theta(t)=\min\{1,\max\{0,\ell\log(e/t)\}\},
\qquad\theta(0)=1.
\tag{8}
$$

It is zero for $t\ge e$, one for $t\le e\exp(-1/\ell)$, and satisfies

$$
|t\theta'(t)|\le\ell\quad\hbox{a.e.},
\qquad |\theta(t)-\theta(u)|\le\ell|\log(t/u)|.
\tag{9}
$$

Define, with the sign of the argument selecting the slope,

$$
\widetilde p(q)=(1-\theta(|q|))p(q)+\theta(|q|)k_\sigma q,
$$

$$
\widetilde g(z)=(1-\theta(|z|))g(z)+\theta(|z|)b_\tau z,
\qquad \widetilde H(q)=\int_0^q\widetilde p(t)\,dt.
\tag{10}
$$

The coefficients have the original anchors and are exactly linear in a neighborhood of the anchor. Their endpoint values agree exactly with the original ones.

### 3.1 The shape constraints survive

Differentiating (10) almost everywhere and using (2), (6), and (9),

$$
\widetilde p'\ge\kappa-2K\ell,
$$

$$
\widetilde g'(z)-c\alpha(1+z)
\ge\kappa-c\alpha e-2B\ell.
\tag{11}
$$

Hence both modified densities are at least $\kappa/2$ if
$2K\ell\le\kappa/2$, $2B\ell\le\kappa/4$, and
$c\alpha e\le\kappa/4$. The last requirement is automatic when $c=0$.

### 3.2 The two different cutoffs have a quadratic relative error

Let $\rho=\max(|q|,|z|)>0$, $\theta_\rho=\theta(\rho)$. Since (3) is affine in the coefficients, compare the patched expression with a single common convex combination:

$$
\begin{aligned}
L(\widetilde p,\widetilde g,c)
={}&(1-\theta_\rho)L(p,g,c)
 +\theta_\rho L(k_\sigma q,b_\tau z,c)+E,\\
E={}&(\theta(|q|)-\theta_\rho)(k_\sigma q-p(q))(\beta q+\alpha z)\\
&-(\theta(|z|)-\theta_\rho)(b_\tau z-g(z))(q-z).
\end{aligned}
\tag{12}
$$

For $0<t\le\rho$, $t\log(\rho/t)\le\rho/e_{\rm Euler}\le\rho$. Thus (2) and (9) give the uniform bound

$$
|E|\le4(K+B)\ell W.
\tag{13}
$$

At a zero coordinate the corresponding term vanishes, by continuity. This estimate allows arbitrarily different coordinate scales; its logarithm is multiplied by the smaller coordinate.

The patched density slope still satisfies $|\widetilde p(q)|\le K|q|$, so the remainder bound (5) applies with the same constant. Combining (5), (7), (12), and (13), throughout $\rho\le\rho_0$,

$$
\widetilde D\ge
\big[\delta-2C_R\rho_0-4(K+B)\ell\big]W.
\tag{14}
$$

### 3.3 The outer region has uniformly small relative error

Because the modifications are supported in $|q|,|z|<e$,

$$
\|\widetilde p-p\|_\infty\le2Ke,
\quad\|\widetilde g-g\|_\infty\le2Be,
\quad\|\widetilde H-H\|_\infty\le Ke^2.
$$

The coefficient of $p$ in the full joint expression is
$s(\beta q+\alpha z)$, of absolute value at most $M\rho$. Thus, for $e\le1$ and $\rho\ge\rho_0$,

$$
\frac{|\widetilde D-D|}{W}
\le(2MK+4B+2\alpha K)\frac e{\rho_0}.
\tag{15}
$$

For any prescribed loss $\zeta>0$, first take $\rho_0$ small, then $\ell$ small, and finally $e$ small, so that (11) holds and the losses in (14), (15) are at most $\zeta$. This gives a global regular witness with margin at least $\delta-\zeta$, strict shape margins, and exactly linear $p,g$ near the anchor.

## 4. The patch preserves the global normalization exactly

The mass can be written solely in terms of endpoint primitives and c:

$$
N=p(M-1)-p(a-1)+g(V-1)-g(a-1)
  -\frac{c\alpha}{2}(V^2-a^2)+c.
\tag{16}
$$

The patch changes none of these quantities. Its mass is exactly one. A small support by itself would give only an approximate statement; here endpoint agreement gives the exact identity.

## 5. Finite interpolation after the anchor has been repaired

Choose $d>0$ so small that the patched $p,g$ are linear separately on
$[-d,0]$ and $[0,d]$. Preserve them exactly on those two intervals. Define

$$
T(z)=\widetilde g(z)-\frac{c\alpha}{2}[(1+z)^2-1].
$$

On each of the four remaining density/signal intervals, interpolate
$\widetilde p$ and $T$, respectively, linearly at the points of a finite partition. Let its maximum cell width tend to zero. Their secant slopes retain their positive derivative lower bounds. The interpolants meet the unchanged inner primitives continuously and preserve all outer endpoint values.

For the density, the resulting $k$ is piecewise constant everywhere. For the signal, $m=T'$ is constant outside the two inner intervals and is affine on each inner interval:

$$
m(z)=b_\tau-c\alpha(1+z).
$$

The signal multiplier itself is obtained by adding back the fixed quadratic baseline. Its shape inequality holds almost everywhere, including the finite breakpoints in the usual piecewise sense.

Piecewise linear interpolation of a Lipschitz function converges uniformly. Integrating the density interpolant gives uniform convergence of the anchored entropy as well. Whenever both $|q|,|z|<d$, the joint expression is unchanged exactly. At every remaining point, $W\ge d^2$, so uniform absolute convergence gives uniform convergence after division by $W$. Thus the entire joint margin approaches the patched margin. Endpoint preservation in (16) again preserves mass exactly.

Combining the arbitrarily small floor, patch, and interpolation losses proves the real-coefficient theorem.

## 6. Rational data and the equality of supremal values

Assume the parameters and outer endpoints are rational. Choose the inner cut points $\pm d$ and every interpolation point rational. Approximate the finitely many constant/affine density coefficients and c by rational numbers; keep c equal to zero when its original value is zero. Strict shape margins persist for sufficiently small coefficient errors. The anchored integral formulas show

$$
\left\|\frac{D-D_*}{W}\right\|_\infty
\le C_h\|k-k_*\|_\infty+C_m\|m-m_*\|_\infty+C_c|c-c_*|,
$$

where, for example,

$$
C_h=M(1+3\alpha/2),\quad C_m=3/2,
\quad C_c=M/2+3\alpha(V+1)/4
$$

suffice. This estimate includes the equilibrium limit. The rationalized mass tends to one, is positive, and is rational. Divide all three coefficients by it. This gives exactly normalized rational data and an arbitrarily small further margin loss.

The finite-piece class is contained in the regular class. The approximation theorem therefore proves equality of their positive supremal values. Both suprema are nonnegative: a mass-one piecewise constant m supported on $[a,a+\varepsilon]$, with k=c=0, has negative joint contribution bounded by $\varepsilon$, supported where $W\ge(1-a-\varepsilon)^2$. Its certified lower margin tends to zero. The equality also holds when the common supremum is zero. Combining this with the earlier regularization equality gives the claimed four-way equality.

## Consequence for the theoretical limit

The completed continuum optimum is the limit of finite piecewise-polynomial lower problems when arbitrary finite partitions are allowed. The elementary representation degree can be fixed at one for the two shape densities. Refinement alone can realize every strictly positive continuum margin. An attained zero margin, a uniform knot count, the exact form of a maximizing contact set, and finite termination at the optimal parameter are separate questions.

The accompanying standard-library Fraction calculation verifies the exact full/leading decomposition, the quadrant quadratic form, and the unequal-cutoff mixing identity. The logarithmic averaging, shape preservation, and relative-W error estimates are established in the proof above.
