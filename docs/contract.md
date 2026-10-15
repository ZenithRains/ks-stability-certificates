# Mathematical contract: ks-joint-entropy-v1

This document fixes the meaning of a coefficient certificate. Changing this
contract is a mathematical change requiring a separate reviewed PR.

## PDE statement and tracks

The normalized model is

$$
u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u),
\qquad v=(I-\Delta)^{-1}u=:Bu.
$$

Space is $\mathbb R^d$. We assume a global bounded classical solution, initial
data $u_0\in BUC(\mathbb R^d)$, and $\inf u_0>0$. No global integrability of
$u_0-1$ is assumed. Parameters satisfy $\lambda>0$, $0<\alpha<1$.

The conclusion to be justified analytically is: for some $C,\omega>0$,

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}
\le Ce^{-\omega t}\quad(t\ge1).
$$

Constants may depend on dimension, parameters, and the datum. A certificate at
$\alpha_0$ is intended to cover all $0<\alpha\le\alpha_0$ by the exact scaling
argument below. Global boundedness/existence is assumed, not checked here.

| Track | Dimensions | Trace constant $\eta$ | Other assumptions |
| --- | --- | --- | --- |
| `all` | every integer $d\ge1$ | $0$ | as above |
| `4` | integers $1\le d\le4$ | $1/4$ | as above |

Here $|D^2v|^2\ge\eta(\Delta v)^2$. A restricted-data theorem (short period,
slow variation, small perturbation, etc.) requires a distinct contract/track.

## Fixed witness interpretation

Each `coefficients.json` uses rational strings for `alpha`, `a`, `V`, `M`,
`delta`, `h_convexity`, and `G_derivative`. The denominator is a positive
integer. Arrays `lo`, `hi`, and `G` contain integer numerators in increasing
Legendre degree. `dimension_bound` is exactly `all` or `4`.

Require $0<\alpha_0<1$, $0<a<1$, $V>1$, $M>1$, and positive margins. If $L_j$ denotes
the Legendre polynomial with $L_j(1)=1$, define

$$
h_-(1+q)=\frac{q^2}{D}\sum_j l_jL_j\left(-\frac{2q}{1-a}-1\right),
\quad
h_+(1+q)=\frac{q^2}{D}\sum_j r_jL_j\left(\frac{2q}{M-1}-1\right),
$$

$$
G(1+z)=\frac zD\sum_j g_jL_j\left(\frac{2(1+z-a)}{V-a}-1\right).
$$

The branches apply on $q\in[a-1,0]$ and $q\in[0,M-1]$. Check exactly
$h(1)=h'(1)=0$, $h''_-(1)=h''_+(1)=1$, and $G(1)=0$.

Put $H(s)=sh'(s)-h(s)$ and $R(s)=s(s-1)h'(s)$. Required inequalities are

$$
h''\ge c_h>0,\qquad G'\ge c_G>0,
$$

$$
R(s)-[\alpha_0 H(s)+G(r)](s-r)
\ge\delta[(s-1)^2+(r-1)^2]
\quad\text{on }[a,M]\times[a,V].
$$

**Uniform convexity** is part of the contract. See the correction to the
general proposition in [errata.md](errata.md).

## Comparison rectangle and square identity

Write $b=1-\alpha_0+\alpha_0\eta$,
$S=(1+\alpha_0\eta)^2-\alpha_0^2$,
$\kappa=(1-\alpha_0\eta+\sqrt S)/2$,
and $r=(1+\sqrt S/b)/2$. Require the scalar and square identities used in
Lemma 2.1 of the source and the strict comparisons

$$
\kappa>1/V,\qquad
\kappa>\frac{\alpha_0}{1-(1-\alpha_0)a},\qquad
M>\frac{1-\alpha_0a}{1-\alpha_0}.
$$

The square-root comparisons use exact rational squares, with the signs of the
quantities being squared checked first. Their role is to justify an eventual
rectangle, via the analytic signal equation and scalar comparisons.

## Continuous-domain acceptance

The checker constructs every polynomial from the fixed interpretation above.
It checks both convexity branches, signal monotonicity, and eight transformed
joint-dissipation polynomials. Splitting each quadrant into
$(x,y)=(\rho,\rho\tau)$ and $(\rho\tau,\rho)$ resolves the equilibrium zero;
division by $\rho^2$ must be algebraically exact.

For each resulting polynomial on $[0,1]^2$, exact tensor Bernstein
coefficients give a lower bound. Recursive midpoint splitting creates both
children of every unresolved rectangle, so the generated leaves cover the
whole square. Acceptance requires all leaves certified. A depth/resource limit
produces failure, never acceptance. Historical `subdivision.json` files are
receipts, not trusted premises.

For $\theta=\alpha/\alpha_0\in(0,1]$, use $G_\alpha=\theta G$ and

$$
R-[\alpha H+G_\alpha](s-r)
=(1-\theta)R+\theta\{R-[\alpha_0H+G](s-r)\}.
$$

Convexity and normalization give $R\ge0$. The corresponding signal square is
affine in $\alpha$ and the endpoint comparison applies throughout this interval.
This covers smaller parameters analytically; no parameter sampling is used.

## Analytic bridge and review status

The proof chain is: signal square identity → eventual comparison rectangle →
joint entropy inequality → weighted entropy decay uniform over translations →
uniform convergence and exponential rate. The source is
[`theory/refined_stabilization.tex`](../theory/refined_stabilization.tex), read
together with [errata.md](errata.md).

The checker verifies finite arithmetic identities and inequalities. The signal
PDE identity, comparisons on the whole space, weighted integration by parts,
absorption, regularity, and passage from weighted entropy to uniform decay
remain mathematical proof obligations. `algebra-certified` and `pde-reviewed`
are separate statuses. A passing check cannot change the latter automatically.
