# Continuous entropy optimization on a fixed comparison rectangle

Research date: 2026-10-15. Status: mathematical research notes with [independent AI review](../verification/continuum-20261015/reviews/continuum-independent-review.json); external review remains a separate step. No fixed coefficient endpoint is introduced here.

The PDE context is the normalized logistic Keller–Segel system on R^d,

\[
u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u),\qquad v=(I-\Delta)^{-1}u,
\]

for every fixed lambda>0, global bounded classical solutions, BUC initial data of positive infimum. This note studies the one-dimensional positive-potential **coefficient optimization problem**, with fixed rational or real parameters

\[
0<\alpha<1,\qquad 0<a<1<V\le M,
\qquad R=[a,M]\times[a,V].
\]

A comparison proof supplying R is a separate input. A bound for this fixed rectangle is a bound for this coefficient problem. Covering every comparison rectangle requires another argument. The dimension-dependent trace criterion can be treated by adding its known linear c-kernel; the detailed formulas below use the one-dimensional criterion.

## 1. The globally normalized primal

Put q=s−1, z=r−1, W=q²+z², and let

\[
k=h''\ge0\quad\hbox{on }I=[a,M],\qquad
m=G'-c\alpha r\ge0\quad\hbox{on }J=[a,V],\qquad c\ge0.
\]

For bounded measurable k,m define the anchored primitives

\[
p(s)=h'(s)=\int_1^s k(t)\,dt,\qquad
h(s)=\int_1^s(s-t)k(t)\,dt,
\]

\[
H(s)=sp(s)-h(s)=\int_1^s t k(t)\,dt,
\qquad
G(r)=\frac{c\alpha}{2}(r^2-1)+\int_1^r m(t)\,dt.
\]

All integrals are oriented. In particular h>=0 and h(1)=p(1)=G(1)=0. The joint expression is

\[
D_x(s,r)=s(s-1)p(s)-[\alpha H(s)+G(r)](s-r)+c s(s-1)(r-1).
\tag{1}
\]

The normalization is the global mass

\[
\mathcal N(x)=\int_I k+\int_J m+c=1.
\tag{2}
\]

For classical primitives it is exactly

\[
p(M)-p(a)+G(V)-G(a)-\frac{c\alpha}{2}(V^2-a^2)+c.
\]

Define

\[
P_{\rm reg}=\sup\{\delta:\mathcal N(x)=1,
\ k,m\in L^\infty_+,\ c\ge0,
\ D_x(s,r)\ge\delta W(s,r)\ \forall(s,r)\in R\}.
\tag{P}
\]

The full curvature-function problem has infinitely many variables and infinitely many constraints; it is not the usual finite-variable semi-infinite program. A finite curvature basis gives a semi-infinite program. One can also define the larger absolutely continuous primitive problem P_ac by allowing k,m in L1 rather than L-infinity; then P_reg<=P_ac<=P_BV. Its anchors remain continuous but its curvature can be unbounded. The compact relaxation below bounds both classes; neither an uncapped regular optimizer nor a general identity with the BV optimum is assumed.

The scalar objective can be negative for a fixed regularity cap. The unrestricted supremum is at least zero: put unit m-mass in a smooth layer of width epsilon next to a, with k=c=0. Its only negative joint values have a<=s<r<=a+epsilon, so the minimum of D/W is at least −C epsilon and tends to zero. This observation explains why a zero upper bound is the natural nonexistence certificate for positive dissipation.

The equivalent positive-margin formulation minimizes N subject to D>=W. If either problem has a positive finite optimum, its optimal values are reciprocal. One may normalize delta=1 or N=1. Setting delta=1 does not also permit h0>=1 or g0>=1: these ratios have independent scales.

Strict k>=h0>0 and m>=g0>0 can be recovered from a bounded feasible witness with delta>0 by adding a sufficiently small positive constant to both k,m and renormalizing. The joint perturbation is O(epsilon)W. Thus the signs of positive feasibility and the corresponding suprema do not change under these strictness perturbations. This is a coefficient statement; the appropriate PDE contract and review must still be supplied.

## 2. Exact kernels and a weak dual valid without strong duality

For x!=1 let

\[
b_x(t)=\begin{cases}
\mathbf1_{(1,x)}(t),&x>1,\\
-\mathbf1_{(x,1)}(t),&x<1,
\end{cases}\qquad b_1=0.
\]

Endpoint conventions are immaterial for Lebesgue densities. Then

\[
D_x(s,r)=\int_I A(s,r;t)k(t)\,dt+
\int_J B(s,r;t)m(t)\,dt+c C(s,r),
\tag{3}
\]

where

\[
A=b_s(t)[s(s-1)-\alpha t(s-r)],\qquad
B=-(s-r)b_r(t),
\]

\[
C=s(s-1)(r-1)-\frac\alpha2(r^2-1)(s-r).
\tag{4}
\]

**Weak-dual theorem.** Let mu be a finite nonnegative Borel measure on R, with integral W dmu=1. If

\[
\int_R A(s,r;t)\,d\mu\le\eta\quad\hbox{a.e. }t\in I,
\quad
\int_R B(s,r;t)\,d\mu\le\eta\quad\hbox{a.e. }t\in J,
\quad
\int_R C\,d\mu\le\eta,
\tag{5}
\]

then every regular or L1-density feasible delta satisfies delta<=eta. Integrating D>=delta W and using (2) proves the claim directly. The formal measure dual is to minimize eta under (5). Weak duality needs no optimizer existence, Slater condition, or assertion that a measure relaxation is exact.

For a finite atomic mu=sum y_i delta_(s_i,r_i), A summed over i is piecewise affine in t and B is piecewise constant. All one-sided interval endpoints, the two sides of 1, and the scalar C condition suffice for an exact check. Rational points and weights give rational arithmetic throughout. In particular

\[
\sum_i y_i A\le0,\quad \sum_i y_i B\le0,\quad
\sum_i y_i C\le0,\quad \sum_i y_i W>0
\tag{6}
\]

exclude every positive delta on the whole fixed rectangle. A finite necessary discretization need not interpolate to a C1 entropy for this conclusion: its exact dual is already a universal inequality on k,m,c.

## 3. Why naive measure substitution is not a theorem

Global L1 mass bounds are not weakly compact in L1. Weak-* compactness appears after replacing k dt and m dt by measures, and this changes regularity and point evaluation.

For example, choose t0 in (1,M), fix s=t0, and compare

\[
k_n^-=n\mathbf1_{[t_0-1/n,t_0]},\qquad
k_n^+=n\mathbf1_{[t_0,t_0+1/n]}.
\]

Both measures converge weak-* to the same unit atom at t0. At s=t0 their derivatives p_n(s) tend to 1 and 0, respectively, while h_n(s) tends to zero in both cases. Their joint values differ in the limit by

\[
t_0[(t_0-1)-\alpha(t_0-r)].
\tag{7}
\]

This is usually nonzero. A curvature atom creates a jump of h'; an m-atom creates a jump of G. The value of a discontinuous indicator kernel at its atom cannot be settled by saying that it was irrelevant for Lebesgue densities.

Mass approaching 1 must also remember its side. Right-hand curvature mass A+ gives p(1+)=A+, left-hand mass A− gives p(1−)=−A−; the prescribed value p(1)=0 is an intermediate subgradient, not either trace. Likewise G has traces −B−,B+. The single number mass({1}) does not retain this information.

An equality such as h''(1−)+h''(1+)=2 has no meaning on L-infinity equivalence classes. It is meaningful on a chosen continuous one-sided representative, but is not weak-* closed under mass normalization and is not a substitute for a global bound. Smooth triangular layers of height one and vanishing width preserve a point value while their mass disappears. Conversely, globally normalized layers can develop arbitrarily high curvature near 1.

Ordinary neighboring support-line constraints are necessary for convex interpolation, not sufficient for C1 interpolation at equality. If a segment secant equals its left derivative while its right derivative is strictly larger, continuous monotone derivative interpolation is impossible: equality of the integral forces the derivative to equal the left derivative almost everywhere. The node data instead describe a terminal derivative jump.

These examples establish failures of the naive argument. They do not establish a positive relaxation gap for the particular KS problem.

## 4. A precise compact BV relaxation

Use four disjoint compact intervals, parameterized by distance from 1:

\[
K_{h,-}=[0,1-a],\quad K_{h,+}=[0,M-1],\quad
K_{m,-}=[0,1-a],\quad K_{m,+}=[0,V-1].
\]

They remain disjoint even at zero. Assign nonnegative finite measures kappa±,nu± to them and add a nonnegative scalar c. Their total mass is one. For x>0 define

\[
h(1\pm x)=\int_{[0,x]}(x-t)\,d\kappa_\pm(t).
\tag{8}
\]

The derivative traces are plus or minus the cumulative masses with either [0,x) or [0,x]. G consists of c alpha(r²−1)/2 plus the corresponding signed cumulative nu-mass. Thus h is convex Lipschitz, p is BV, and G minus its smooth c term is monotone BV. At 1 retain h(1)=p(1)=G(1)=0, and also retain all the left and right traces. At the outer endpoints a,M,a,V the **outer trace includes the full endpoint mass**.

The completed joint condition requires (1)>=delta W for every simultaneous choice of the one-sided p and G traces. This includes the outer boundary traces and the inner boundary limits. The anchored values at 1 lie between the corresponding traces and therefore obey the same affine inequality whenever all trace choices do.

A convenient equivalent definition uses these three types of test rows:

1. Integrate D−delta W over every interior rectangle with rational endpoints, using two-dimensional Lebesgue measure.
2. On each of the four outer edges s=a, s=M, r=a, r=V, integrate over every rational interval, using the outer trace for the fixed boundary coordinate.
3. Evaluate at the four outer corners, taking both outer traces.

For real irrational box endpoints, choose a countable dense endpoint set containing a,1,M,V. It is the density, not rationality, that matters.

**Equivalence.** Positivity against all such interval/rectangle tests is positivity almost everywhere on each open face. Away from the countable sets of p/G jumps the expression is continuous. Passing to each one-sided face limit gives all combinations of inner traces. The edge tests provide the outer trace and its one-sided limits in the other coordinate. Corner tests provide the outer/outer values. This proves the completed joint condition. Its converse follows by integration.

**Continuity lemma.** Every integrated test row is a continuous linear functional of the four measures in their weak-* topology. For interior rows, integrating the indicator in (4) over s or r removes its moving jump, so the resulting kernel is continuous as a function of the measure location. For outer-edge rows, the full cumulative mass in the fixed boundary coordinate has a constant or affine kernel on its entire split interval; the variable coordinate is integrated. At outer corners both cumulative kernels have this constant/affine form. No inner-trace point row is used to claim continuity. A value at zero on a split interval is its corresponding one-sided anchor trace.

**Existence theorem for the relaxation.** The BV problem has a finite attained optimal value P_BV, and P_reg<=P_BV. Indeed, the total-mass-one measure space is compact weak-*; each test inequality is closed by the continuity lemma. The objective is the infimum of continuous affine test-row functionals after normalizing the row by its positive integral of W, hence is upper semicontinuous. It has a finite lower value at any bounded regular density, and a finite upper bound from a fixed test row. In fact the corner (a,a) gives

\[
P_{\rm BV}\le\frac{a}{2(1-a)}.
\tag{9}
\]

The mass-one atom of nu− at its outer endpoint gives D>=0 and delta=0, so P_BV>=0. Compactness therefore gives a maximizer.

The proper theorem is existence in this completed BV relaxation. It is not existence of a C1,1 optimizer, and it is not equality of P_BV and P_reg.

## 5. Strong value duality for the completed relaxation

Normalize each test row from Section 4 by its positive integral of W. Its coefficient kernel is continuous on the compact disjoint union Y of the four split intervals and the c-point. A mass-one variable is a probability measure pi on Y. Write each row as integral f_j dpi. Then

\[
P_{\rm BV}=\max_{\pi\in\mathcal P(Y)}\inf_{j\in\mathcal J}\int_Y f_j\,d\pi.
\tag{10}
\]

There need not be a uniform bound on all f_j: tests concentrating near equilibrium can have large normalized coefficients. This does not obstruct the following proof.

**Strong-value theorem.**

\[
P_{\rm BV}=
\inf_{\substack{n<\infty,\ w_i\ge0,\ \sum w_i=1\\j_i\in\mathcal J}}
\ \max_{y\in Y}\sum_{i=1}^n w_i f_{j_i}(y).
\tag{11}
\]

Proof. Weak duality gives the inequality <=. Let d>P_BV. For every pi some normalized test row is strictly below d. These strict-violation sets are open and cover the compact probability space. A finite subcover gives rows j1,...,jn with max_pi min_i integral f_ji dpi<d. Their moment image is a compact convex subset of R^n. Finite-dimensional separating hyperplanes, equivalently the finite zero-sum minimax theorem, give nonnegative weights summing to one such that max_pi sum_i w_i integral f_ji dpi<d. Maximizing over probabilities is maximizing the continuous summed kernel over Y. Let d decrease to P_BV.

The nonnegative combination of face-integral rows is a nonnegative measure on the physical rectangle, with possible edge and corner parts, normalized by integral W dmu=1. Thus (11) is a nonnegative-measure dual with the pointwise kernel inequalities (5), interpreted on the split domains with all required one-sided values. It proves equality of values for the completed relaxation. It makes no claim of dual attainment in this class of finite test combinations.

**Finite atomic upper hierarchy.** Positive Riemann sums approximate every finite combination of the integrated rows uniformly in the curvature location t. To see this, cells not crossing the moving surface s=t or r=t have the usual polynomial quadrature error. Crossing cells form one layer, whose total weighted area or edge length is O(mesh), uniformly in t. The outer-corner rows are retained exactly, with the same outer-trace convention. Normalization by integral W is preserved asymptotically and can be made exact by a positive scalar rescaling.

Consequently, the infimum of the finite physical-point duals (5) equals P_BV. For nested finite sets T_n whose union is dense on every open face of the rectangle, including its four edges, and which contain the four outer corners, let U_n be the infimum eta in (5) with support contained in T_n. Then

\[
U_n\downarrow P_{\rm BV}.
\tag{12}
\]

For finite T_n this is an ordinary finite LP: the all-t constraints reduce to the one-sided endpoints of the piecewise-affine A kernel, the stepwise B kernel, and the C scalar. Rational data yield rational LP certificates. The hierarchy gives valid global upper bounds for P_reg even if a relaxation gap remains.

An upper bound from a single fixed finite-dimensional curvature basis has a different meaning. It bounds that basis unless its dual inequalities have also been checked for every curvature location t as above.

## 6. What the atoms at the anchor can and cannot do

**Anchor-atom exclusion.** Suppose alpha>1/2 and a completed BV joint condition holds with delta>=0. Write the anchor trace amplitudes as

\[
p(1+)=A_+,\quad p(1-)=-A_-,\quad
G(1+)=B_+,\quad G(1-)=-B_-,\qquad A_\pm,B_\pm\ge0.
\]

Let q,z tend to zero in each of the four quadrants, with arbitrary ratios. Terms involving c are quadratic. The first-order joint terms give

\[
\alpha A_-\le B_+\le(1-\alpha)A_+,
\qquad
\alpha A_+\le B_-\le(1-\alpha)A_-.
\tag{13}
\]

If one A vanishes all four amplitudes vanish. If both are positive, multiplication implies alpha²<=(1−alpha)², a contradiction. Thus all four vanish. This eliminates the left/right anchor atoms, including concentration of smooth sequences at the anchor. It does not eliminate singular continuous curvature, unbounded curvature near 1, or atoms away from 1.

If P_BV>0, no maximizing measure has mass at an outer endpoint either. Removing an outer-endpoint atom leaves all interior values unchanged and changes an outer value to its already-required inner trace. The old completed constraints therefore remain valid. Renormalizing the smaller total mass strictly increases a positive delta, contradicting optimality. This observation concerns positive optimizers; the zero optimum can be attained by an unused endpoint atom.

**No automatic bounded curvature.** A concrete local example shows that atom exclusion cannot supply an L-infinity cap. Take alpha=9/10, c=0 and, near q=z=0,

\[
h(1+q)=\frac23|q|^{3/2},\quad p(1+q)=\operatorname{sgn}(q)\sqrt{|q|},
\quad G(1+z)=\frac12\operatorname{sgn}(z)\sqrt{|z|}.
\]

Its curvature and m are integrable but unbounded, proportional to inverse square roots. The leading homogeneous joint J0 has degree 3/2. With u=sqrt(|q|/|z|), its value times 10/|z|^(3/2) is, for equal signs,

\[
u^3-5u^2+9u+5=u[(u-5/2)^2+11/4]+5>0,
\]

and for opposite signs,

\[
u^3+5u^2-9u+5=u^3+5(u-9/10)^2+19/20>0.
\]

The q- and z-axis limits are positive as well. A fully explicit local box is available. For u<=5 the equal-sign polynomial is at least 5; for u>=5 its square term is at least u³/4. Both sign polynomials are therefore at least (u³+1)/32, and J0>=(|q|^(3/2)+|z|^(3/2))/320. The exact remainder is |q|^(3/2)[q−(3/10)(q−z)], bounded in absolute value by (8/5)epsilon |q|^(3/2) when |q|,|z|<=epsilon. Taking epsilon=1/1024 gives D>=W/640 on a=1023/1024, M=V=1025/1024. The total curvature/m mass is 3/32, so the globally normalized margin is at least 1/60. This is a local regularity counterexample, not a general-data endpoint or a proof of a positive relaxation gap.

**Partial smoothing statement.** If a completed BV witness has delta>0, finitely many atoms separated from 1 and the outer endpoints, piecewise continuous density parts, and one-sided continuous bounded densities on a neighborhood of 1, then it can be approximated by bounded nonnegative smooth or piecewise polynomial curvature densities with margins approaching delta. Mollify each remote atom inside a shrinking interval, preserving its mass. In that interval its cumulative value lies between the two old traces, up to a vanishing error; D is affine in those cumulative values. The completed trace inequalities control both extremes. Primitive errors vanish uniformly. Outside a fixed equilibrium neighborhood W is bounded below, so the errors are o(1)W. Near equilibrium leave the density parts unchanged, or approximate them uniformly; the kernel estimate in Section 8 controls the relative error. This proves smoothing for this stated class.

A proof for every completed BV optimizer, particularly for singular measures or uncontrolled curvature at arbitrarily small equilibrium scales, is not supplied here. Hence a general identity P_reg=P_BV is an open proof obligation in this analysis. The weak-dual exclusions and the upper hierarchy (12) are already valid without that identity.

## 7. Existence and no gap under L-infinity caps

Fix finite B_h,B_m and consider 0<=k<=B_h, 0<=m<=B_m, N=1. This set Z_B is convex and compact in the product weak-* L-infinity topology and the ordinary topology for c. For each physical point other than equilibrium, D/W is a continuous affine functional of Z_B: its kernels are L1 functions. The infimum over all physical points is upper semicontinuous and bounded. Thus the capped primal has an optimizer with h in C1,1 and G Lipschitz.

Compact finite covering gives, exactly as in Section 5,

\[
P_B=\inf_{\nu\ \text{finite probability on}\ R\setminus\{(1,1)\}}
\ \sup_{x\in Z_B}\int_R \frac{D_x}{W}\,d\nu.
\tag{14}
\]

This is strong equality of values. The supremum retains the caps: dropping them changes the dual and no longer proves strong duality for P_B. Ordinary finite Radon dual attainment is not asserted. A sequence of multipliers can concentrate at equilibrium, and uniform control of their total mass in the unnormalized D>=delta W representation is absent.

For nested dense physical test sets, their capped-primal relaxation values decrease to P_B. Compactness proves this: a subnet of optimizers has a weak-* limit satisfying every test in the union, hence every physical point by continuity of its C1 primitives. This convergence supplies an outer hierarchy but, by itself, no uniform near-equilibrium error rate or finite-piece lower approximation theorem.

## 8. A computable two-sided hierarchy with regularity caps

Here is a fully constructive answer with explicit hypotheses. Treat the two sides of 1 separately. On each of the four ordinary intervals for k−,k+,m−,m+, require

\[
0\le k,m\le B,\qquad\operatorname{Lip}(k),\operatorname{Lip}(m)\le L,
\qquad \mathcal N=1.
\tag{15}
\]

No matching of the left and right curvatures at 1 is imposed. Call this compact convex class Z_(B,L) and its optimal margin P_(B,L).

### 8.1 The correct compact constraint index

For each density/signal sign choose Q from {a−1,M−1} and Z from {a−1,V−1}. Two charts cover that quadrant:

\[
(q,z)=(\rho Q,\rho Z\theta),\qquad
(q,z)=(\rho Q\theta,\rho Z),\qquad 0\le\rho,\theta\le1.
\tag{16}
\]

The eight disjoint chart squares form a compact index T. After dividing D by rho², each chart extends continuously to rho=0. With the appropriate one-sided endpoint values k0,m0 its directional quadratic form is

\[
(1-\alpha)k_0 q^2+
[\alpha k_0-m_0+(1-\alpha)c]qz+
(m_0+\alpha c)z^2.
\tag{17}
\]

It is divided by q²+z² in the directional row. These rho=0 rows are essential for quantitative finite certification.

The extension follows directly by setting q=rho x,z=rho y and writing

\[
K_0(q)=\int_0^1 k(1+qt)dt,\quad
K_1(q)=\int_0^1t k(1+qt)dt,\quad
M_0(z)=\int_0^1m(1+zt)dt.
\]

The normalized numerator is

\[
\begin{aligned}
&[(1+\rho x)x^2-\alpha x(x-y)]K_0(\rho x)
-\alpha\rho x^2(x-y)K_1(\rho x)\\
&\quad-y(x-y)M_0(\rho y)
+c[(1+\rho x)xy-\alpha y(1+\rho y/2)(x-y)],
\end{aligned}
\tag{18}
\]

and the denominator is x²+y², bounded away from zero on each chart. Here K0 and M0 have Lipschitz constant at most L/2, K1 at most L/3; their absolute bounds are B,B,B/2 respectively.

Thus all rows have a common computable Lipschitz constant C_T in the chart coordinates. An explicit recipe is to write (18)/(x²+y²)=a0 K0+a1 K1+am M0+c ac. Let A_j bound |a_j| and D_j bound |partial_rho a_j|+|partial_theta a_j| on each chart, using the positive lower denominator bound. With R0=max(1−a,M−1,V−1), one may take the maximum over charts of

\[
C_T=B D_0+(B/2)D_1+B D_m+D_c
+2R_0 L(A_0/2+A_1/3+A_m/2).
\tag{19}
\]

Polynomial absolute-coefficient bounds and the positive denominator bound give finite rational A_j,D_j when all parameters are rational. Tighter interval bounds are optional.

The map is also uniformly continuous in the function variables. For any two bounded triples,

\[
\left\|\frac{D_x-D_{\tilde x}}W\right\|_\infty
\le C_h\|k-\tilde k\|_\infty+
C_m\|m-\tilde m\|_\infty+C_c|c-\tilde c|,
\tag{20}
\]

where the conservative explicit constants

\[
C_h=M(1+3\alpha/2),\qquad C_m=3/2,
\qquad C_c=M/2+3\alpha(V+1)/4
\]

suffice. For instance |q||q−z| and |z||q−z| are at most 3W/2. Equation (20) also controls rho=0 by continuity.

### 8.2 A mass-preserving finite-dimensional basis

Partition each of the four intervals uniformly, with cell width h. At each cell center place a variable value. Interpolate linearly between centers and constantly on the two endpoint half-cells. Impose 0<=value<=B and neighboring differences at most Lh. This is a finite nonnegative piecewise-linear curvature class contained in Z_(B,L).

Its integral is **exactly** h times the sum of its center values. Given any original L-Lipschitz density, take its cell averages as those values. The averages preserve bounds and neighboring-difference constraints; the interpolant preserves the original integral exactly and approximates the density uniformly to at most Lh. Consequently the normalization (2) is preserved, with c unchanged. This provides an actual approximation theorem inside the fixed capped class.

Let Z_n be this finite basis, h_n the maximum cell width, and T_n a rational mesh of the eight chart squares with covering radius epsilon_n. Solve the finite LP

\[
v_n=\max_{x\in Z_n}\min_{t\in T_n}f_x(t),\qquad f_x=D_x/W.
\tag{21}
\]

All coefficients are rational for rational parameters, cells, and chart samples, including the rho=0 rows. Let

\[
E_n=(C_h+C_m)Lh_n.
\]

Then

\[
v_n-C_T\varepsilon_n\ \le\ P_{(B,L)}\ \le\ v_n+E_n.
\tag{22}
\]

The left inequality follows by applying the common chart modulus to a finite-LP optimizer. For the right inequality, approximate a capped-continuum optimizer by its cell-average interpolant and apply (20); its minimum on the finite test set is at least P_(B,L)−E_n.

If the finite LP is bounded by an exact primal value v_n^lo and exact dual value v_n^up, use v_n^lo−C_T epsilon_n and v_n^up+E_n. This separates numerical optimization from rigorous bounds. Taking running maxima of the lower bounds and running minima of the upper bounds produces monotone certified bounds converging to P_(B,L) as h_n,epsilon_n tend to zero. No assertion about a finite sampled optimizer alone is needed.

The compact continuous game also has an attained nonnegative-probability-measure dual on the chart space:

\[
P_{(B,L)}=\min_{\nu\in\mathcal P(T)}
\ \sup_{x\in Z_{(B,L)}}\int_T f_x\,d\nu.
\tag{23}
\]

Compactness and continuity give minimax equality and both attainments. The inner supremum, or equivalent extra cap multipliers, must be retained. The plain eta dual (5) without the caps is an upper bound for a larger problem.

### 8.3 What this exhaustion covers

Any finite piecewise-continuous curvature witness with one-sided continuous values near 1 can be approximated in the normalized joint norm by members of some Z_(B,L), allowing B,L to grow. Smooth its finitely many jumps away from 1 in shrinking intervals; W is bounded away from zero there. Near 1 approximate the one-sided curvatures uniformly and use (20). Preserve nonnegativity and renormalize by the convergent total mass. Thus the supremum over B,L equals the supremum over this finite-piece witness class.

This gives an exhaustive lower hierarchy for that specified class. It does not identify its value with P_BV. A computable uniform global upper/lower convergence claim without regularity caps would require a proof that the relaxation gap vanishes, or an independent a-priori compactness/regularity theorem for optimizing sequences.

## 9. The equilibrium topology and the role of Slater

In the unnormalized C(R) constraint space every residual D−delta W vanishes at (1,1). It cannot be strictly positive in the ordinary cone interior. An ordinary compact-index Slater assertion in that space is therefore false. Removing equilibrium makes the index noncompact; the dual of bounded continuous functions on that punctured space cannot automatically be identified with finite Radon measures on the puncture.

The blow-up in (16) resolves this issue for the stated one-sided regularity class. An atom of the chart dual at rho=0 represents a directional quadratic constraint. An ordinary physical measure atom at (1,1) has integral W=0 and cannot represent that multiplier by itself.

There is also a useful coercivity fact that does not require one-sided curvature limits. For convex C1 h and alpha<1, r=1 in the joint inequality gives

\[
q[(1-\alpha)s p(s)+\alpha h(s)]\ge\delta q^2.
\]

Since 0<=h<=q p, for q>0 it follows that p/q>=delta/(M−alpha); for q<0 one obtains p/q>=delta/(1−alpha). Integrating yields

\[
h(s)\ge\frac{\delta}{2(M-\alpha)}(s-1)^2.
\tag{24}
\]

A bounded curvature upper bound gives the corresponding upper quadratic bound. A BV limit need not have that upper bound, so its optimization feasibility should not automatically be promoted to the existing exponential-stabilization theorem.

## 10. Relation to established semi-infinite programming theory

Shapiro's author-deposited survey describes function-space choices, nonnegative measure multipliers, discretization, and the role of constraint qualifications for semi-infinite programs. Its standard primal variable is finite-dimensional. Those theorems cannot be cited as automatic strong duality for the present full curvature-function problem. The compact-game proofs above supply the hypotheses and conclusions used here directly. Their minimax step is also a special case of the compact convex minimax theorem in Sion (1958), Theorems 3.4 and 4.2.

Primary source: Alexander Shapiro, “Semi-infinite programming, duality, discretization and optimality conditions,” Optimization 58 (2009), 133–161, DOI 10.1080/02331930902730070; author-deposited preprint, Sections 2–3: https://optimization-online.org/wp-content/uploads/2008/07/2028.pdf .

Primary minimax source: Maurice Sion, “On general minimax theorems,” Pacific Journal of Mathematics 8 (1958), 171–176, DOI 10.2140/pjm.1958.8.171; publisher PDF: https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-s.pdf .

The proved conclusions are: explicit weak duality for the regular family; existence and strong value duality for the precisely completed BV relaxation; exclusion of anchor atoms for alpha>1/2; existence under L-infinity caps; and a computable two-sided convergent LP hierarchy under the stated one-sided Lipschitz caps. General no-gap equivalence between the uncapped regular and BV families remains a separate proof obligation.

## 11. Exact algebra checks

[verify_continuum_identities.py](../verification/continuum-20261015/continuum/verify_continuum_identities.py) uses only Python standard-library Fraction arithmetic. The archived [exact-continuum-identities.json](../verification/continuum-20261015/continuum/exact-continuum-identities.json) records 20 kernel/primitive checks, 72 chart and equilibrium-quadratic checks, 12 mass-preserving center-interpolant checks, the two-sided atomic weak-* counterexample, and the positive polynomial decompositions and rational constants in the local singular-curvature example. These are algebra checks accompanying the proofs, not a coefficient acceptance program or a proof that a relaxation gap vanishes. Run from the repository root with `python3 verification/continuum-20261015/continuum/verify_continuum_identities.py`. The output records the SHA-256 hashes of this theory note and the verifier; the [manifest](../verification/continuum-20261015/continuum/manifest.json) binds the note, verifier, archived output, primary sources, and independent review.
