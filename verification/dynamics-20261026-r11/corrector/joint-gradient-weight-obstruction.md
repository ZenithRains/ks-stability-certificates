# An obstruction to fixed joint density–signal gradient weights

Date: 2026-10-26. This note continues the log-gradient analysis in
`theory/log-gradient-compensation.md`.

## 1. Equation and conclusion

On the real line, in reaction time, consider

\[
 u_\tau=\varepsilon u_{xx}-\alpha(uv_x)_x+u(1-u),\qquad
 v=(I-\partial_{xx})^{-1}u=:Bu,\qquad \varepsilon=\lambda^{-1}.
\]

The Green kernel of B is \(K(x)=e^{-|x|}/2\). All identities below apply
to smooth positive solutions with the stated integrability. The counterexample
data equal a positive constant outside a compact interval; their signal has
exponentially decaying deviations from the same constant.

This note proves the following statement.

For every fixed \(\alpha\in[9/10,1)\), every positive \(C^2\) function
\(W=W(u,v)\) on a neighborhood of
\([53/100,9/4]\times[53/100,101/100]\) admits smooth data in that box
and growth rates \(\lambda_N=N^4\) for which

\[
\left[\int_{\mathbb R}(\log v-\log u)\,dx
    +\frac12\int_{\mathbb R}W(u,v)|(\log u)_x|^2\,dx\right]_\tau>0
\quad\text{at }\tau=0.
\]

The weight is fixed as the growth rate varies. The threshold on N may
depend on alpha and W. In particular, no assertion of a threshold uniform
as alpha tends to one is made.

This assertion extends the earlier obstruction for weights depending
only on u. It concerns initial production of these particular functionals;
it gives no nonconvergent PDE trajectory and no bound on the lifetime of a
growth interval.

## 2. Complete evolution identity for a joint weight

Write

\[
 z=(\log u)_x,\qquad f=1-(1-\alpha)u-\alpha v,
 \qquad S_\varepsilon=v_\tau+\alpha v_x^2.
\]

The nonlocal signal equation is

\[
\begin{split}
v_\tau={}&\varepsilon(v-u)+v-B(u^2)+\frac\alpha2B(uv)
 -\frac{3\alpha}{4}B(v^2)+\frac\alpha4v^2-\frac\alpha2v_x^2. \tag{1}
\end{split}
\]

Indeed, \(uv_x=\frac12(v^2-v_x^2)_x\),
\(B\partial_{xx}=B-I\), and
\(B(v_x^2)=B(uv)-\frac12B(v^2)-\frac12v^2\).
Thus both the signal velocity and its material velocity
\(S_\varepsilon\) are continuous functions of the density in the
\(L^\infty\) norm on any fixed positive bounded density box. Their
Lipschitz constants on that box are independent of density derivatives
and independent of \(0\le\varepsilon\le1\).

For \(G_W=\frac12\int W(u,v)z^2\), the full identity is

\[
\begin{split}
(G_W)_\tau={}&\varepsilon\int\mathcal D_W\,dx
 -\alpha\int Wzv_x\,dx\\
&+\frac12\int
 \big\{uW_u f+W_vS_\varepsilon
           +W[(3\alpha-2)u-\alpha v]\big\}z^2\,dx, \tag{2}
\end{split}
\]

where all derivatives of W are evaluated at \((u,v)\), and

\[
\begin{split}
\mathcal D_W={}&-Wz_x^2+\frac{u^2W_{uu}}6z^4
 +\frac23(uW_{uv}-W_v)v_xz^3\\
&+\frac12\{W_{vv}v_x^2+W_v(v-u)\}z^2. \tag{3}
\end{split}
\]

The use of the *full* material signal velocity in (2) is part of the
identity. In particular, its contribution \(\varepsilon W_v(v-u)\)
has not been removed from the coefficient in (2).

For a direct derivation,

\[
z_\tau=\varepsilon(z_{xx}+2zz_x)-\alpha v_xz_x
       +[(2\alpha-1)u-\alpha v]z-\alpha v_x.
\]

The transport integrations by parts cancel the terms
\(uW_uv_xz^3\). The remaining diffusion density before integration is

\[
Wzz_{xx}+2Wz^2z_x+\frac12uW_uz^2z_x+\frac12uW_uz^4.
\]

Its difference from (3), with \(v_{xx}=v-u\), is exactly the x derivative
of

\[
Wzz_x+\frac13(2W-\tfrac12uW_u)z^3-\frac12W_vv_xz^2. \tag{4}
\]

This also gives an algebraic check of all mixed derivatives in (3).

## 3. A smooth state at which both weight derivatives vanish

Fix \(\alpha\in[9/10,1)\), and put \(r=2-1/\alpha\). We construct
a smooth even density \(\bar u\), nonincreasing for positive x and equal
to two on an interval about zero, with

\[
\bar u(0)=2,\quad \bar v(0)=r,\quad \bar v_x(0)=0,\quad
f(0)=0,\quad (\bar v_\tau)_{\varepsilon=0}(0)=0. \tag{5}
\]

The density and signal bounds will be

\[
4/7< b\le\bar u\le2,\qquad b\le\bar v\le r<1, \tag{6}
\]

with \(\bar u=b\) outside a compact interval.

### A piecewise constant calculation

First let \(0<L\le1/4\),

\[
u_L(x)=\begin{cases}2,&|x|<L,\\ b_L,&|x|>L,\end{cases}
\qquad b_L=2-e^L/\alpha.
\]

Then \(v_L(0)=r\). On the inner interval
\(v_L(x)=2-\alpha^{-1}\cosh x\); outside it
\(v_L(x)=b_L+\alpha^{-1}e^L\sinh L\,e^{-|x|}\).
Evaluating the derivative-free part of (1) at zero gives

\[
R_\alpha(L)=L-2+\frac{3-\frac12\sinh L}{\alpha}
                         -\frac{e^L}{\alpha^2}. \tag{7}
\]

Formula (7) is an identity for the bounded profile through (1); no
classical evolution from a discontinuous datum is asserted. It follows
by direct integration against \(e^{-|x|}/2\). The verification script
checks it in a Laurent-polynomial ring over the rational numbers.

At the two ends of the interval the signs differ:

\[
\lim_{L\downarrow0}R_\alpha(L)=r(1-r)>0. \tag{8}
\]

Using \(e^{1/4}>5/4\) and \(\sinh(1/4)>1/4\),

\[
\begin{split}
\alpha^2R_\alpha(1/4)
&< -\frac74\alpha^2+\frac{23}8\alpha-\frac54\\
&\le -\frac2{25}<0\qquad(9/10\le\alpha\le1). \tag{9}
\end{split}
\]

The quadratic in (9) is decreasing on this alpha interval and equals
\(-2/25\) at \(\alpha=9/10\). Also,

\[
e^{1/4}\le1+\frac14+\frac{(1/4)^2/2}{1-1/12}
=\frac{113}{88}<\frac97,
\]

so \(b_L>4/7\).

### Preserve the plateau while smoothing

Choose an even smooth cutoff \(\eta\), nonincreasing for positive x,
supported on \([-1,1]\), equal to one near zero, and between zero and
one. For \(L>0\) put

\[
\rho_L(x)=\eta(x/L),\quad \kappa_L=B\rho_L(0),\quad
b_L^{\eta}=2-\frac1{\alpha(1-\kappa_L)},\quad
\bar u_L=b_L^{\eta}+(2-b_L^{\eta})\rho_L. \tag{10}
\]

These formulas preserve \(\bar u_L(0)=2\) and \(B\bar u_L(0)=r\)
exactly. Since \(\kappa_L\le1-e^{-L}\), their density floor is still
strictly larger than \(4/7\). Convolution with K preserves even
monotonicity, which proves the signal bounds in (6).

Take a sequence of such cutoffs increasing to the interval indicator.
For \(L=1/4\), bounded convergence in every integral of (1) shows that
the signal velocity tends to the strictly negative value (7). Choose
one cutoff sufficiently far in this sequence and then keep it fixed.
For this fixed cutoff, as \(L\downarrow0\),
\(b_L^{\eta}\to r\); the bounded, compactly supported excess above this
floor has support length tending to zero. Thus the nonlocal integrals
in (1) converge to their constant-state values and the signal velocity
at zero tends to \(r(1-r)>0\).

The velocity is continuous in \(L>0\), by bounded convergence on compact
L intervals. The intermediate value theorem therefore supplies an
\(L_*\in(0,1/4)\) with zero signal velocity. The corresponding
\(\bar u=\bar u_{L_*}\) satisfies (5)–(6). Since alpha is fixed below
one, (8) is strictly positive. This is the only use of that exclusion
of the endpoint.

At this state and point the coefficient in braces in (2), at zero
diffusion, reduces to

\[
W(2,r)\{(3\alpha-2)2-\alpha r\}
=(4\alpha-3)W(2,r)\ge\frac35W(2,r)>0. \tag{11}
\]

Both \(W_u\) and \(W_v\) have disappeared because of (5).

## 4. High-frequency perturbations in the fixed density–signal box

Let sigma be an even smooth cutoff supported strictly inside the
constant part of \(\bar u\), equal to one on a nonempty interval about
zero. For an amplitude \(d>0\) to be fixed, set

\[
u_N=\bar u+d\sigma\cos(Nx),\qquad \varepsilon_N=N^{-4}.
\tag{12}
\]

First shrink the support of sigma. Continuity makes the expression in
braces in (2), evaluated at the background with zero diffusion, strictly
positive on that support. Next choose one fixed sufficiently small
\(0<d\le1/100\). Formula (1), the bounds
\(\|B\|_{\infty\to\infty}\le1\),
\(\|\partial_xB\|_{\infty\to\infty}\le1\), and continuity of W and
its first derivatives show that the coefficient stays above a fixed
\(c_0>0\) on the support, for every sufficiently large N. This step
uses \(\|u_N-\bar u\|_\infty\le d\), and hence an O(d) bound for
the change in the nonlocal signal velocity. In particular, it does not
assume that the quadratic term \(B(u_N^2)\) tends to \(B(\bar u^2)\)
as N tends to infinity.

The full material velocity adds only
\(\varepsilon_N(v_N-u_N)\) to the zero-diffusion one, which is uniformly
small. The density and signal satisfy the fixed bounds

\[
53/100\le u_N\le9/4,\qquad 53/100\le v_N\le101/100. \tag{13}
\]

On the interval where sigma equals one,
\(z_N=-dN\sin(Nx)/(2+d\cos(Nx))\), and therefore
\(\int z_N^2\ge c_1N^2\) for all sufficiently large N. Outside the
support of sigma, the density gradient is the fixed background gradient,
and the coefficient in (2) has a uniform bound. Hence the last integral
in (2) is bounded below by \(c_2N^2-C_2\).

All diffusion integrals in (3), multiplied by \(\varepsilon_N\), are
bounded in absolute value independently of N. Indeed, on a fixed compact
support, \(z_N=O(N)\), \((z_N)_x=O(N^2)\), while v, \(v_x\), and
\(v_{xx}=v-u\) are uniformly bounded. The derivatives of W up to order
two are bounded on the fixed box.

The transport cross term is also uniformly bounded. Put

\[
P(u,v)=\int_b^u\frac{W(s,v)}s\,ds.
\]

Then \(Wz=P_x-P_vv_x\), so

\[
\int Wzv_x=-\int P(v-u)-\int P_vv_x^2. \tag{14}
\]

Both P and \(P_v\) vanish wherever \(u=b\); all quantities in the
right-hand side are bounded on a fixed compact set. Equations (2)–(14)
prove \((G_W)_\tau(0)\ge c_2N^2-C\).

For completeness, let

\[
J=\int(\log v-\log u),\quad I=\int z^2,\quad
I_v=\int(v_x/v)^2,
\]

\[
A=\int\frac{B(u^2)-v^2}{v},\qquad
C=\int u v_x\partial_xB(1/v).
\]

Their complete identity is

\[
J_\tau=-\varepsilon(I-I_v)+\alpha\int zv_x+\alpha C-A. \tag{15}
\]

For the family (12), every term on the right of (15) is uniformly
bounded. In the first taxis term, integrate by parts using
\(\log(u/b)\) and \(v_{xx}=v-u\). The other terms have uniform
integrable bounds because \(u-b\) has common compact support,
\(v-b\) and \(v_x\) have common exponential tails, and b has a positive
lower bound. The diffusion term is bounded by
\(\varepsilon_N I_N=O(N^{-2})\) and the bounded signal gradient term.
Thus \((J+G_W)_\tau(0)>0\) for every sufficiently large N.

J is finite and nonnegative: Jensen gives \(\log Bu\ge B\log u\),
and \(\int[B\log(u/b)-\log(u/b)]=0\). Consequently the obstructed
functional is itself nonnegative, rather than an arbitrary signed test.
Smooth local existence suffices for its asserted derivative; no
zero-diffusion evolution is used in this counterexample.

## 5. Verification and scope

`verify_joint_weight.py --joint-only` uses rational arithmetic and finite formal
polynomial operations to check (7), the strict endpoint sign bounds,
the complete diffusion integration-by-parts identity (3)–(4). The positive background and
high-frequency transfer are proved analytically above.

No literature priority claim is made. These results extend the project's
specific earlier candidate-family obstruction. External independent PDE
review is separate from the algebraic replay and the project's agent
review.

The companion note `material-coordinate-damping.md` develops a weight determined by the full past deformation and identifies its exact local damping.
