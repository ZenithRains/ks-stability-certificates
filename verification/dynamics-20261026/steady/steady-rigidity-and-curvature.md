# Zero-diffusion steady-state rigidity and a curvature requirement at finite growth

Reconstructed and extended on 2026-10-26 from the interrupted 2026-10-16
research round. The proofs below concern stationary solutions.

Write the normalized system in reaction time as

\[
 u_\tau=\varepsilon\Delta u-\alpha\nabla v\cdot\nabla u
            +u[1-(1-\alpha)u-\alpha v],
 \qquad v=(I-\Delta)^{-1}u,
 \qquad \varepsilon=\lambda^{-1}.
 \tag{1}
\]

Thus the zero-diffusion equation means setting the density diffusion
coefficient to zero in reaction time. The elliptic signal operator remains
unchanged. Throughout, \(\beta=1-\alpha\).

## 1. Zero diffusion on a flat torus

**Proposition 1.** Let \(0\le\alpha\le1\), let the domain be any flat torus
in any dimension, and suppose \(u>0\) is a classical stationary solution of
(1) with \(\varepsilon=0\). Then \(u=v=1\).

At a maximum of \(v\), \(\nabla v=0\) and
\(u=v-\Delta v\ge v\). Stationarity and positivity give

\[
 1=\beta u+\alpha v\ge v.
\]

At a minimum of \(v\), the reverse inequality gives \(1\le v\).
Both bounds hold because \(\beta\ge0\). Thus \(v=1\), and the elliptic
equation gives \(u=1\). This argument includes \(\alpha=1\).

## 2. Zero diffusion on the whole line

**Proposition 2.** Let \(0\le\alpha\le1\). Suppose \(u\in C^1(\mathbb R)\),
\(0<a\le u\le M<\infty\), \(v=Bu\), and

\[
 -\alpha v'u'+u(1-\beta u-\alpha v)=0
 \quad\hbox{on }\mathbb R.
 \tag{2}
\]

Then \(u=v=1\). The hypothesis does not require a bound on \(u'\).

**Proof for \(0<\alpha<1\).** The kernel
\(Bf=\tfrac12e^{-|\cdot|}*f\) gives \(a\le v\le M\), a bounded derivative
\(v'\), and a bounded second derivative \(v''=v-u\). Hence the auxiliary
ordinary differential equation

\[
 X_s=\alpha v'(X),\qquad X(0)=x_0
 \tag{3}
\]

has a unique complete trajectory for every \(x_0\). Here \(s\) is an
auxiliary parameter along a spatial gradient flow, not PDE time. Along it
define \(U=u(X)\), \(V=v(X)\), and \(p=v'(X)\). Direct substitution gives

\[
 V_s=\alpha p^2,\qquad
 U_s=U(1-\alpha V-\beta U),\qquad
 p_s=\alpha(V-U)p.
 \tag{4}
\]

The increasing bounded function \(V\) has limits \(V_-\le V_+\) at the two
ends of the real \(s\)-axis. Moreover \(p^2\) is integrable on that axis,
since its integral is \((V_+-V_-)/\alpha\). Its derivative is bounded by
(4), so \(p(s)\to0\) as \(s\to\pm\infty\). To see the last assertion
directly, a nonzero sequence of values of a uniformly continuous,
nonnegative integrable function would yield disjoint intervals with a
fixed positive integral.

Put \(c(s)=1-\alpha V(s)\) and \(c_\pm=1-\alpha V_\pm\). We first have
\(c_+\ge\beta a>0\). Otherwise, for all sufficiently large \(s\),
\((\log U)_s=c(s)-\beta U\) would be bounded above by a negative constant,
contradicting \(U\ge a\). Since \(c\) is decreasing,
\(c(s)\ge c_+>0\) for all \(s\).

The reciprocal \(Y=1/U\) satisfies \(Y_s=-c(s)Y+\beta\). The unique bounded
entire solution of this scalar equation has the representation

\[
 Y(s)=\beta\int_0^\infty
       \exp\!\left[-\int_{s-r}^{s}c(\sigma)\,d\sigma\right]dr.
 \tag{5}
\]

Indeed variation of constants from \(-T\) to \(s\), followed by
\(T\to\infty\), removes its initial term because \(Y\le1/a\) and
\(c\ge c_+>0\). The integrand in (5) is bounded by \(e^{-c_+r}\).
Consequently dominated convergence, first at each end of the \(s\)-axis,
gives

\[
 U(s)\longrightarrow\frac{1-\alpha V_\pm}{\beta}
 \quad(s\to\pm\infty).
 \tag{6}
\]

Suppose \(p(0)\ne0\). The last equation in (4) preserves its nonzero sign,
and

\[
 (\log|p|)_s=\alpha(V-U)
 \longrightarrow\frac{\alpha}{\beta}(V_\pm-1).
 \tag{7}
\]

Because \(p\to0\) at \(+\infty\), the limiting coefficient at that end
cannot be positive; hence \(V_+\le1\). Because \(p\to0\) at \(-\infty\),
the limiting coefficient at that end cannot be negative; hence
\(V_-\ge1\). The order \(V_-\le V_+\) forces both limits to be one.
Then \(V_s=\alpha p^2\) forces \(p\equiv0\), a contradiction.

Thus no point \(x_0\) has \(v'(x_0)\ne0\). The elliptic equation and (2)
now give \(u=v=1\).

**Endpoint \(\alpha=1\).** The same complete flow obeys
\((\log U)_s=1-V\), and \(V\) is increasing and bounded. Since
\(\log U\) is bounded on the whole \(s\)-axis, neither limiting value of
\(1-V\) can be nonzero: a fixed sign and magnitude on an infinite tail
would force \(\log U\) to be unbounded. Thus \(V_-=V_+=1\), and again
\(p\equiv0\). For \(\alpha=0\), (2) directly gives \(u=1\).

## 3. A finite-growth stationary signal budget

**Proposition 3.** Let \(0\le\alpha\le1\), \(\lambda>0\), and let \(u>0\)
be a classical stationary solution of the original equation on a flat
torus of any dimension. Define its relative Laplacian size by

\[
 K=\left\|\frac{\Delta u}{u}\right\|_\infty.
\]

Then

\[
 \|v-1\|_\infty\le\frac K\lambda.
 \tag{8}
\]

At a maximum of \(v\), the drift term vanishes, \(u\ge v\), and the
stationary equation divided by \(u\) gives

\[
 0=\lambda^{-1}\frac{\Delta u}{u}+1-\beta u-\alpha v
   \le\lambda^{-1}K+1-v.
\]

Thus \(\max v\le1+K/\lambda\). At a minimum, \(u\le v\), and the
opposite estimate yields \(\min v\ge1-K/\lambda\).

For \(0<\alpha<1\), density extrema give a further useful estimate:

\[
 \|u-1\|_\infty\le\frac\alpha\beta\|v-1\|_\infty
                  \le\frac{\alpha K}{\beta\lambda}.
 \tag{9}
\]

In fact at a maximum of \(u\), \(\nabla u=0\) and \(\Delta u\le0\), so
\(\beta\max u+\alpha v\le1\). At a minimum the reverse inequality holds.
Inserting \(1-\delta\le v\le1+\delta\),
\(\delta=\|v-1\|_\infty\), proves (9).

On \(\mathbb R\), (8)--(9) also hold for stationary solutions with
\(0<a\le u\le M\) and finite \(K=\|u''/u\|_\infty\). Indeed \(u''\) is
bounded, so boundedness of \(u\) implies boundedness of \(u'\). One may
apply the preceding extrema arguments to approximate extremum sequences:
the first derivatives tend to zero, while the appropriate second
derivatives have the extremum sign up to an error tending to zero.
Bounded \(u'/u\) controls the small drift error at approximate signal
extrema. Such sequences follow, for example, by maximizing a bounded
function minus a small translated \(\sqrt{1+x^2}\) penalty.

### Curvature at a signal extremum and coincident extrema

The preceding calculation also gives the pointwise relations

\[
 \frac{\Delta u(x_+)}{u(x_+)}\ge\lambda[v(x_+)-1]
 \quad\text{if }x_+\text{ maximizes }v,
 \tag{8a}
\]

\[
 \frac{\Delta u(x_-)}{u(x_-)}\le\lambda[v(x_-)-1]
 \quad\text{if }x_-\text{ minimizes }v.
 \tag{8b}
\]

Indeed the exact stationary relation at either point is
\(\Delta u/u=\lambda(\beta u+\alpha v-1)\). At a signal maximum
\(u\ge v\), and at a signal minimum \(u\le v\), giving (8a)--(8b).
Thus a signal peak above one requires a positive density Laplacian at
that point; a signal trough below one requires a negative density
Laplacian. In one dimension these are the corresponding signs of
\(u''\).

**Corollary 3a (coincident extrema).** For every \(\lambda>0\) and
\(0\le\alpha\le1\), a positive classical stationary solution on a flat
torus with a common maximum point of \(u\) and \(v\), and a common
minimum point of \(u\) and \(v\), equals one.

At the common maximum, \(\Delta u\le0\), so (8a) gives \(\max v\le1\).
At the common minimum, \(\Delta u\ge0\), so (8b) gives \(\min v\ge1\).
The elliptic relation completes the proof. This is a condition on a
stationary spatial profile; no assertion that such extremal alignment
is preserved along the PDE evolution is used.

## 4. A linear-in-growth curvature requirement for nonconstant periodic states

**Theorem 4.** Let \(0<\alpha<1\), \(\lambda>0\), and let \(u>0\) be a
nonconstant classical stationary solution on any flat torus, in any
dimension. Then

\[
 K\ge\frac{\lambda(1-\alpha)}\alpha g(\alpha,\lambda)
   \ge\frac{\lambda(1-\alpha)^2}{\alpha},
 \tag{10}
\]

where the dimension- and period-independent number \(g\) is

\[
 g(\alpha,\lambda)
 =\min_{s\ge0}\left\{\frac s\lambda+1-\alpha+
                                      \frac\alpha{1+s}\right\}
 =\begin{cases}
 1,&\alpha\lambda\le1,\\
 1-\alpha+2\sqrt{\alpha/\lambda}-1/\lambda,
                                      &\alpha\lambda>1.
 \end{cases}
 \tag{11}
\]

**Proof.** Write \(q=u-1\), use normalized spatial averages, and multiply
the stationary perturbation equation by \(q\). Integration by parts gives
the exact identity

\[
\begin{split}
0={}&-\lambda^{-1}\langle|\nabla q|^2\rangle
     -\beta\langle q^2\rangle-\alpha\langle qBq\rangle\\
 &-(1-\alpha/2)\langle q^3\rangle
     -(\alpha/2)\langle q^2Bq\rangle.
\end{split}
\tag{12}
\]

For each Fourier frequency the quadratic part has coefficient
\(s/\lambda+\beta+\alpha/(1+s)\); it is therefore at least
\(g\langle q^2\rangle\). The Markov property of \(B\) gives
\(\|Bq\|_\infty\le\|q\|_\infty\). Since the two cubic coefficients in
(12) are nonnegative and sum to one,

\[
 0\le[-g+\|q\|_\infty]\langle q^2\rangle.
\]

Nonconstancy gives \(\|u-1\|_\infty\ge g\). Combining this with (9)
proves the first inequality in (10); \(g\ge\beta\) proves the second.

For fixed \(\alpha<1\), a family of nonconstant periodic steady states
with \(\lambda\to\infty\) must therefore have a relative Laplacian of
at least order \(\lambda\). In particular, if a prescribed stationary
family has \(K\le K_*\), all its members with
\(\lambda>\alpha K_* /(1-\alpha)^2\) equal one. The estimate allows
spatial layers whose relative Laplacian grows proportionally to
\(\lambda\) or faster.

The argument for (10) uses a periodic energy integral. The whole-line
claims in this note are Proposition 2 and the estimates (8)--(9).

## 5. What this establishes for the dynamic research question

The zero-diffusion stationary limit admits no smooth bounded uniformly
positive spatial obstruction in one dimension, and no positive periodic
stationary obstruction in any dimension. At finite growth, a hypothetical
periodic obstruction must pay the curvature cost (10). Thus a regular
stationary profile cannot explain persistent bad states as the growth
rate becomes large.

The remaining possibilities include increasing spatial curvature and
time-dependent entire trajectories. Stationary rigidity by itself does
not imply convergence of the original PDE. A time-dependent Liouville
theorem, or a net-dissipation estimate that charges repeated returns,
would address that remaining step.

## 6. Literature bridge and scope of attribution

Salako and Shen, *Parabolic--elliptic chemotaxis model with space--time
dependent logistic sources on R^N. II*, arXiv:1801.05310v2, Theorem 1.2(i),
restates the persistence theorem from Part I: under \(b_{\inf}>\chi\mu\),
each bounded uniformly continuous initial density with positive infimum
has positive lower and upper bounds valid for its whole forward
trajectory. The constants may depend on that initial density. The stronger
initial-data-independent persistence in Theorem 1.2(ii) has an additional
hypothesis. For the present homogeneous normalization, the first condition
is \(\alpha<1\).

This supplies the fixed-bound class needed in an entire-trajectory
approach. The cited paper proves global uniqueness and stability in a
smaller coefficient range; it is not a proof of the present all-data
target. The stationary statements above are proved directly here; no
literature-priority claim is made.

Primary source: <https://arxiv.org/html/1801.05310v2>, Theorem 1.2 and
equation (1.9); author publication page:
<https://webhome.auburn.edu/~wenxish/chemotaxis.htm>.

## Verification status

The proofs use exact identities and scalar sign arguments. The companion
`verify_steady_algebra.py` replays the polynomial identities underlying
the perturbation equation and the curvature comparison. It does not
replace the independent analytic review of the spatial-flow limits,
approximate extrema, or stationary energy argument.
