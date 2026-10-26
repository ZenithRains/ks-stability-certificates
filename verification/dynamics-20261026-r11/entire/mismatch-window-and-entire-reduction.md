# Resolvent-mismatch windows and a witnessed entire-trajectory reduction

Research date: 2026-10-26. This note extends the finite-time logistic entry
route of milestone 12 / PR #13 and uses the fixed-growth local basin of
PR #66. It does not change the general-data coefficient record.

## 1. Model, bounds, and the observed quantity

We use the original normalized time throughout:

\[
 u_t=\Delta u-\alpha\lambda\nabla\!\cdot(u\nabla v)
                 +\lambda u(1-u),\qquad v=Bu,\qquad B=(I-\Delta)^{-1}.
 \tag{1}
\]

Fix a dimension, a growth rate \(\lambda>0\), and \(0\le\alpha\le1\).
The domain is \(\mathbb R^d\) or a fixed flat torus. The forward solution
has BUC initial density, is continuous into BUC at time zero, is classical
for positive times, and satisfies

\[
 0<a\le u(t,x)\le M<\infty,\qquad 0<a\le1\le M.
 \tag{2}
\]

The constants in (2) bound the whole forward trajectory under discussion.
At \(\alpha=1\), these bounds are hypotheses. The Markov property of the
resolvent gives the same bounds for \(v\). Define

\[
 R(t)=\|\log u(t)\|_\infty,\qquad
 \eta(t)=\|u(t)-v(t)\|_\infty=\|\Delta v(t)\|_\infty,
 \qquad L=\max\{-\log a,\log M\}.
 \tag{3}
\]

Thus \(R\le L\) and \(\eta\le H:=M-a\). The quantity \(\eta\) is the
mismatch between density and its elliptic average. It is distinct from
\(\|v-1\|_\infty\): a slowly varying large-amplitude signal can have a
small mismatch.

## 2. A scalar comparison that preserves the logistic restoring term

**Proposition 1 (mismatch input estimate).** For \(0\le s\le t\),

\[
 R(t)\le e^{-\lambda a(t-s)}R(s)
       +\alpha\lambda\int_s^t e^{-\lambda a(t-r)}\eta(r)\,dr.
 \tag{4}
\]

The assertion holds with the same constants on the whole space and on
any flat torus.

**Proof.** Put \(h=\log u\). Direct substitution in (1) gives the exact
scalar equation

\[
 h_t=\Delta h+|\nabla h|^2-\alpha\lambda\nabla v\cdot\nabla h
           +\lambda[1-e^h+\alpha(u-v)].
 \tag{5}
\]

Define

\[
 A(h)=\begin{cases}(e^h-1)/h,&h\ne0,\\1,&h=0.\end{cases}
\]

On the actual solution range \(\log a\le h\le\log M\), one has
\(A(h)=\int_0^1e^{\theta h}\,d\theta\ge a\). Equation (5) can therefore
be written as the linear equation with coefficients evaluated along
the given solution,

\[
 h_t=\Delta h-(\alpha\lambda\nabla v-\nabla h)\cdot\nabla h
                 -\lambda A(h)h+\alpha\lambda(u-v).
 \tag{6}
\]

Let \(r(t)\) be the right side of (4), for the fixed start time \(s\).
Then \(r(s)=R(s)\), \(r\ge0\), and
\(r'=-\lambda ar+\alpha\lambda\eta\). For the linear operator in (6),
\(r\) is a supersolution and \(-r\) a subsolution because \(A(h)\ge a\)
and \(|u-v|\le\eta\). Two-sided comparison gives \(-r\le h\le r\).

For whole-space comparison, \(\nabla v\) is bounded because \(\nabla B\)
has an integrable kernel. On positive-time strips \(\nabla h\) is bounded
by parabolic smoothing and the lower bound \(u\ge a\). Thus the bounded
parabolic comparison principle applies on those strips. Equivalently,
a vanishing smooth spatial penalty with bounded gradient and Hessian
justifies first-contact comparison without attained spatial extrema.
Starting at a positive time and then using continuity proves the result
at \(s=0\) for BUC initial data. The quadratic gradient term has been
included in the drift in (6); it has not been discarded. The scalar
integrating factor in (4) is explicit. \(\square\)

### Keeping the exact two logistic branches

Retaining the two restoring functions gives a waiting time with
logarithmic dependence on the inverse density lower bound. For \(r\ge0\), put

\[
 F_+(r)=-\lambda(e^r-1),\qquad
 F_-(r)=-\lambda(1-e^{-r}).
\]

Both functions are decreasing. The positive and negative logarithmic
errors obey the respective scalar comparisons with the same nonnegative
input \(\alpha\lambda\eta\). Their unforced solutions, initialized at
\(\log M\) and \(-\log a\), are

\[
 p_+(\ell)=-\log\bigl[1-(1-M^{-1})e^{-\lambda\ell}\bigr],\qquad
 p_-(\ell)=\log\bigl[1+(a^{-1}-1)e^{-\lambda\ell}\bigr].
 \tag{6a}
\]

Adding the accumulated input to an unforced solution is a supersolution:
if \(P(\ell)=\alpha\lambda\int_s^{s+\ell}\eta(r)\,dr\), then

\[
 (p_\pm+P)'=F_\pm(p_\pm)+P'
                  \ge F_\pm(p_\pm+P)+P'.
\]

Thus \(p_++P\) is an upper barrier for \(h\), and
\(-p_--P\) is a lower barrier, using (5) with its quadratic gradient
term included in the bounded positive-time drift. Scalar comparison,
as in the proof above, yields the nonlinear input estimate

\[
 R(s+\ell)\le\max\{p_+(\ell),p_-(\ell)\}
               +\alpha\lambda\int_s^{s+\ell}\eta(r)\,dr.
 \tag{6b}
\]

The upper branch also obeys
\(p_+(\ell)\le-\log(1-e^{-\lambda\ell})\) for \(\ell>0\), independently
of the finite initial upper bound. Equation (6b) retains the finite-time
logistic relaxation without replacing it by the rate \(\lambda a\).

## 3. Window entry and mandatory mismatch occupancy

Let \(\delta=\delta(d,\lambda)\in(0,1)\) be the local-basin radius from
PR #66, chosen uniformly for \(\alpha\in[0,1]\). If necessary replace its
radius by a smaller one to ensure \(\delta<1\). That result supplies
constants \(C_{\rm loc},\nu>0\), independent of \(\alpha\), such that
entry into \(\|u-1\|_\infty\le\delta\) implies exponential stabilization.

If \(L=0\), (2) already gives \(u=v=1\). Suppose \(L>0\), and set

\[
 \sigma=\log(1+\delta),\qquad
 T=\frac1\lambda\log\left(2+\frac1{a(\sqrt{1+\delta}-1)}\right),\qquad
 b=\frac{\sigma}{2\lambda}.
 \tag{7}
\]

**Theorem 2 (window entry).** If, for some \(s\ge0\),

\[
 \int_s^{s+T}\eta(r)\,dr\le b,
 \tag{8}
\]

then \(\|u(s+T)-1\|_\infty<\delta\), and the solution stabilizes
exponentially. The waiting time and mismatch-integral threshold in (7)
depend only on \(a,d,\lambda\); they are independent of \(M\) and uniform
in \(\alpha\in[0,1]\).

**Proof.** Put \(D=e^{\sigma/2}-1=\sqrt{1+\delta}-1\) and
\(E=1-e^{-\sigma/2}=D/(1+D)\). The identity
\(e^{\lambda T}=2+1/(aD)=1+(a^{-1}-1)/D+1/E\) ensures

\[
 (a^{-1}-1)e^{-\lambda T}<D,\qquad e^{-\lambda T}<E.
\]

Consequently both \(p_-(T)\) and \(p_+(T)\) in (6a) are strictly smaller
than \(\sigma/2\), where the upper branch uses its amplitude-independent
bound after (6b). The integral term in (6b) is at most
\(\alpha\lambda b\le\sigma/2\). Hence \(R(s+T)<\sigma\). This implies

\[
 (1+\delta)^{-1}<u(s+T,x)<1+\delta,
\]

and therefore \(\|u(s+T)-1\|_\infty<\delta\). Apply the local-basin
theorem. \(\square\)

The logarithmic dependence on \(1/a\) has the necessary order as
\(a\downarrow0\), with \(\delta\) fixed. For the spatially constant
initial density \(u_0=a<1-\delta\), the mismatch is identically zero,
and the exact logistic solution first enters the radius-\(\delta\) ball
at

\[
 \frac1\lambda\log\left[\frac{(a^{-1}-1)(1-\delta)}\delta\right].
\]

Thus a waiting-time guarantee valid for this class must grow at least
like \(\lambda^{-1}\log(1/a)\); (7) has that order.

The separate weighted estimate (4) remains available as a certificate.
For example, at the alternative waiting time
\(T_{\rm lin}=\log(1+2L/\sigma)/(\lambda a)\), the condition
\(\int_s^{s+T_{\rm lin}}e^{-\lambda a(s+T_{\rm lin}-r)}\eta(r)\,dr\le b\)
also gives entry. The nonlinear waiting time (7) and the unweighted
criterion (8) are used in all conclusions below.

**Corollary 3 (cost in every window).** A forward solution satisfying
(2) that does not stabilize uniformly to one must obey, for every
\(s\ge0\),

\[
 \int_s^{s+T}\eta(r)\,dr>b.
 \tag{9}
\]

Consequently \(H>0\), \(HT>b\), and, with
\(\eta_0=b/(2T)\),

\[
 \left|\{r\in[s,s+T]:\eta(r)>\eta_0\}\right|
                  >\frac{b}{2H}.
 \tag{10}
\]

Here the bars denote one-dimensional Lebesgue measure in time. In
particular the lower fraction of time is \(b/(2HT)>0\). Indeed the
integral on the left of (9) is at most
\(\eta_0T+H|\{\eta>\eta_0\}|\), which gives (10).
For \(\alpha>0\), (8)--(10) can be sharpened by replacing \(b\) with
\(b/\alpha\); we use (7) to retain constants uniform through the endpoint.
For \(\alpha=0\), (4) directly proves stabilization.

These are necessary costs of nonconvergence. They neither identify
\(\eta>\eta_0\) with growth of a particular entropy nor bound the length
of an individual growth episode. Equation (10) allows many separate
episodes, and the spatial location attaining the mismatch may vary with
time. Showing that the PDE cannot sustain this budget is the remaining
step in this route.

## 4. An entire-time consequence in the backward direction

**Corollary 4 (backward low-mismatch Liouville criterion).** Let a
classical solution of (1) be defined for every real time and satisfy (2)
on that entire axis. If there are times \(s_j\to-\infty\) such that
(8) holds on \([s_j,s_j+T]\), then \(u=v=1\) everywhere.

**Proof.** Theorem 2 puts every \(u(s_j+T)\) into the same local basin.
For a fixed time \(t\), take \(j\) sufficiently large that \(s_j+T<t\).
The forward local estimate gives

\[
 \|u(t)-1\|_\infty
 \le C_{\rm loc}\delta e^{-\nu(t-s_j-T)}\longrightarrow0.
\]

Thus \(u(t)=1\), for every \(t\), and \(v=Bu=1\). \(\square\)

Accordingly, every nonconstant entire solution satisfying (2) has some
\(S\in\mathbb R\) such that (9) and (10) hold on every window
\([s,s+T]\) with \(s<S\). In particular,

\[
 \liminf_{A\to\infty}\frac1A\int_{-A}^0\eta(r)\,dr
                     \ge\frac bT.
 \tag{11}
\]

To prove (11), fix \(S_0<\min\{S,0\}\), tile \([-A,S_0]\) by complete
length-\(T\) windows, discard the nonnegative integral on the remaining
piece of uniformly bounded length, and use (9). A zero backward time-average of mismatch therefore
implies the entire solution is constant.

This is a backward-time conclusion. A nonconstant entire solution
could in principle enter the local basin once at a finite time and
then approach one forward; that possibility is not excluded by a
single forward entry.

## 5. Failure of entry produces a spatially witnessed entire solution

**Theorem 5 (whole-space translation reduction).** Fix \(d,\lambda\),
\(\alpha\in[0,1]\), and bounds \(a,M\) as in (2). If a forward global
classical solution satisfying (2) does not converge uniformly to one,
then there exist times \(t_j\to\infty\), positions \(x_j\in\mathbb R^d\),
and a subsequence for which

\[
 U_j(t,x)=u(t_j+t,x_j+x),\qquad V_j(t,x)=v(t_j+t,x_j+x)
\]

converge locally smoothly to a classical solution \((U,V)\) of (1) on
\(\mathbb R\times\mathbb R^d\), satisfying the same bounds and

\[
 V=BU,\qquad |U(0,0)-V(0,0)|\ge\frac{\eta_0}{2}>0.
 \tag{12}
\]

Thus the limit is spatially nonconstant at time zero. The same assertion
holds on a fixed flat torus, where spatial translations can alternatively
be replaced by a convergent sequence of points on the compact torus.

**Proof.** By (9), each window \([jT,(j+1)T]\) contains a time \(t_j\)
with \(\eta(t_j)>\eta_0\). Choose \(x_j\) such that
\(|u(t_j,x_j)-v(t_j,x_j)|\ge\eta_0/2\).

Uniform positive-time regularity supplies bounds, on every fixed
compact space-time cylinder, for every derivative of \(U_j,V_j\), once
\(j\) is sufficiently large. These bounds depend only on the fixed
parameters, the derivative order, and \(a,M\), not on the translates.
One route to the required bootstrap is as follows. Boundedness of
\(u\) and the integrable kernel of \(\nabla B\) bound the drift and the
flux in the heat mild formulation. The heat kernel estimates first
give uniform positive-time parabolic Hölder bounds of some exponent
\(0<\theta<1\). Local elliptic Schauder estimates applied to
\((I-\Delta)v=u\), together with \(\|v\|_\infty\le M\), give uniform
\(C^{2+\theta}\) spatial bounds for \(v\). The expanded equation for
\(u\) then gives uniform parabolic \(C^{2+\theta,1+\theta/2}\) bounds.
Repeating these two steps gives the higher bounds. Translation invariance
makes the local constants uniform in the cylinder centre. This argument
is at fixed \(\lambda\); it makes no claim of compactness as
\(\lambda\to\infty\).

Arzelà--Ascoli and a diagonal subsequence yield a smooth local limit
on all compact cylinders, hence on the entire time axis. The density
bounds survive. It remains to check the global elliptic resolvent,
which does not follow from local convergence alone. Its kernel \(K\)
is integrable, nonnegative, and has mass one. On a compact set of \(x\),
truncate the convolution to \(|y|\le R\). The truncated integrals
converge locally uniformly; the omitted tails are bounded by
\(2M\int_{|y|>R}K(y)\,dy\), which tends to zero uniformly in \(j\).
Thus \(V_j=BU_j\) passes to \(V=BU\). The local PDE passes to the limit
by smooth convergence. The chosen origin witness passes to (12).
Finally \(U(0,\cdot)\) cannot be spatially constant, because a spatial
constant is fixed by \(B\). \(\square\)

This extraction preserves the displayed origin witness. It does not
assert that local convergence preserves a whole-space supremum at
every time, or that all of the original global-norm window inequalities
pass to a single translated limit. Those stronger statements require
additional spatial control.

**Corollary 6 (sufficient Liouville closure).** If, at the specified
parameters and bounds, every classical entire solution with
\(a\le U\le M\) equals one, then every forward global solution with
those same bounds stabilizes uniformly and then exponentially.

Theorem 5 proves the contrapositive. In fact the first entry time into
the radius-\(\delta\) basin is uniformly bounded over this class of
forward trajectories, although this compactness argument supplies no
explicit bound. Otherwise take a sequence of forward global trajectories avoiding
the basin on intervals [0, n] with n tending to infinity. On any
length-T window ending before n, the contrapositive of Theorem 2 gives
the mismatch cost (9), even if that particular trajectory eventually
stabilizes after n. Choose such windows with their times tending to
infinity and repeat the witnessed extraction. The common bounds on
each whole forward trajectory give compactness on every fixed future
and past cylinder after recentering. The resulting nonconstant entire
solution contradicts the assumed Liouville property. The local-basin theorem then gives uniform constants after
that entry time. This is a sufficient reduction, not a proof of the
Liouville hypothesis.

## 6. Relation to the earlier entry results

Milestone 12 / PR #13 proved logistic finite-time entry for initial
small density gradient, uniformly in the finite initial amplitude,
for \(\alpha<1\). The present scalar calculation uses the same restoring
mechanism, with the directly observed \(u-Bu\) as its time-dependent
forcing. Its additions are the explicit nonlinear window criterion (with an upper-amplitude-independent
waiting time), a separate weighted criterion,
the mandatory occupation-time bound, the backward Liouville test, and
the nonzero-mismatch witness in the whole-space entire-trajectory
reduction. The constants here use a fixed positive lower and upper
bound and the newer local basin uniform through \(\alpha=1\).

PR #67 instead gives entry from small \(\|v-1\|_\infty\) at one time.
That condition and small time-averaged mismatch measure different
features of a trajectory. Neither of these sufficient conditions has
yet been proved to occur for every trajectory when the general-data
coefficient exceeds the existing record.
