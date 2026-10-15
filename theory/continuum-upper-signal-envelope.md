# Upper-signal adjoints and the axis-enhanced entropy-free envelope

This note proves a classification of positive upper-signal entropy annihilators
and an axis-enhanced necessary envelope for the continuous convex entropy
criterion on
\([a,M]\times[a,V]\), with \(0<a<1<V\le M\), \(0<\alpha<1\), and
\(\beta=1-\alpha\). Its PDE application is the positive-potential energy
for the logistic parabolic–elliptic Keller–Segel model on \(\mathbb R\),
for global bounded classical solutions with positive-infimum BUC initial
data and every \(\lambda>0\). The statements below are algebraic necessary
conditions for that entropy family.

Let \(h\in C^1([a,M])\) be convex and satisfy
\(h(1)=h'(1)=0\). Write

\[
q=s-1,\quad z=r-1,\quad D=\beta q+\alpha z,
\qquad L_rh=sD h'(s)+\alpha(s-r)h(s).
\]

The positive-potential joint criterion is

\[
L_rh-(s-r)G(r)+c\,s(s-1)(r-1)
\ge\delta\bigl((s-1)^2+(r-1)^2\bigr),
\tag{1}
\]

with \(c\ge0\), \(\delta>0\),
\(G\in W^{1,\infty}([a,V])\), \(G(1)=0\), and
\(G'(r)\ge c\alpha r\) almost everywhere.

## 1. Complete classification of positive single-fiber entropy annihilators

Fix \(r\in(1,V]\), put

\[
t=\frac{1-\alpha r}{\beta}<1,\qquad
I_r=[\max\{a,t\},1],
\]

and let \(\nu\) be a finite nonnegative measure on \([a,M]\).
Then

\[
\int L_rh\,d\nu\le0
\quad\text{for every anchored convex }C^1\text{ entropy }h
\tag{2}
\]

holds exactly when \(\nu\) is supported on \(I_r\).

**Proof: sufficiency.** For \(s\in I_r\), the signs are
\(D\ge0\), \(h'(s)\le0\), \(h(s)\ge0\), and \(s-r<0\).
They give \(L_rh\le0\) pointwise.

**Proof: lower density support.** When \(t>a\), choose an integer
\(p\ge2\) with

\[
(\beta p+\alpha)a>\alpha r.
\]

The function \(h_L(s)=(t-s)_+^p\) is an anchored convex \(C^1\)
entropy. On \(s<t\), direct differentiation gives

\[
L_rh_L=(t-s)^p\bigl[(\beta p+\alpha)s-\alpha r\bigr]>0.
\tag{3}
\]

It vanishes on \([t,M]\). Equation (2) applied to this test forces
\(\nu([a,t))=0\).

**Proof: upper density support.** The anchored convex function
\(h_R(s)=(s-1)_+^2\) gives, for \(q=s-1>0\),

\[
L_rh_R=q\bigl[(2-\alpha)q^2+(2\beta+\alpha z)q+2\alpha z\bigr]>0.
\tag{4}
\]

It vanishes for \(s\le1\). Thus (2) forces
\(\nu((1,M])=0\). These two separating entropies prove the support
classification. \(\square\)

Finite mass is the natural scope for a normalized positive combination of
joint inequalities on this fiber. Since \(r>1\), the strict-margin norm
is bounded below by \((r-1)^2>0\). A measure with finite joint-norm mass
therefore has finite total mass. The classification covers every positive
single-fiber combination that eliminates the entire homogeneous convex
entropy cone. It also describes combinations with convexity inequalities,
because those combinations require the same inequality (2) on that cone.

### The exact optimal homogeneous entropy-free bound

Every nonzero measure in the class gives

\[
G(r)\ge
\frac{\int_{I_r}\{c z s(1-s)+\delta[(1-s)^2+z^2]\}\,d\nu(s)}
     {\int_{I_r}(r-s)\,d\nu(s)}.
\tag{5}
\]

The quotient is an average against the probability measure proportional to
\((r-s)d\nu\). Its optimum over all such positive measures is therefore

\[
\max_{s\in I_r}
\frac{c z s(1-s)+\delta[(1-s)^2+z^2]}{r-s},
\tag{6}
\]

attained by a Dirac measure at a maximizing density state.
This proves that integrating a single upper fiber and adding homogeneous
convexity constraints has exactly the strength of the pointwise sign bound.

At zero strict margin, \(D\ge0\) gives

\[
\frac{s(1-s)}{r-s}\le\alpha s\le\alpha.
\]

The \(c\)-part of (6) is therefore bounded above by \(c\alpha(r-1)\).
The integrated gradient condition already gives
\(G(r)\ge c\alpha(r^2-1)/2\), which is at least that value.
The zero-margin upper-fiber information from this homogeneous class is
fully contained in the gradient condition.

### Positive normalization at the singular adjoint endpoint

Suppose \(a<t<1<r\). The upper-fiber homogeneous integrating factor is

\[
\mu(s)=s^A\left(\frac{s-t}{1-t}\right)^\eta,\qquad
A=\frac{\alpha r}{\beta t},\qquad
\eta=\frac{\alpha(t-r)}{\beta t}<0,
\]

with positive adjoint weight
\(w(s)=\mu(s)/[\beta s(s-t)]\) on \((t,1]\).
For \(\varepsilon>0\), its restriction to
\([t+\varepsilon,1]\) has finite mass. Let

\[
A_\varepsilon=\int_{t+\varepsilon}^1(r-s)w(s)\,ds,\qquad
d\pi_\varepsilon=\frac{(r-s)w(s)}{A_\varepsilon}\,ds.
\]

Near \(t\), \(w(s)\) is a positive constant times
\((s-t)^{\eta-1}\). Therefore \(A_\varepsilon\to\infty\), while
the mass on every fixed interval \([t+\rho,1]\) remains bounded.
It follows that \(\pi_\varepsilon\) converges weakly to the Dirac
measure at \(t\). For every continuous joint integrand, the normalized
positive average thus converges to its characteristic-point value.
In particular, (1) yields in the limit

\[
G(r)\ge\alpha h(t)
 +\frac{c(r-1)t(1-t)
          +\delta[(1-t)^2+(r-1)^2]}{r-t}.
\tag{6a}
\]

The entropy contribution remains \(\alpha h(t)\), exactly as in the
characteristic-point inequality. Positive truncation and normalization
therefore recover this point constraint. A finite-part subtraction removes
the divergent characteristic contribution through a signed counterterm;
its use requires a separate inequality controlling that counterterm.

## 2. The axis-enhanced upper-signal envelope

The equilibrium signal fiber \(r=1\) yields the exact negative-power
obstacle

\[
h(s)\ge\delta h_0(s),\qquad
h_0(s)=s-1+\frac\beta\alpha(s^{-\alpha/\beta}-1).
\tag{7}
\]

On the lower density interval it also gives

\[
h'(s)\le\delta h_0'(s)
=\delta(1-s^{-1/\beta}),\qquad s<1.
\tag{8}
\]

For \(s\in I_r\), the two coefficients in \(L_rh\) have the signs
needed to combine (7)–(8):

\[
L_rh\le\delta L_rh_0.
\tag{9}
\]

The exact simplification is

\[
L_rh_0=(s-1)^2+(r-1)(1-s^{-\alpha/\beta}).
\tag{10}
\]

One way to obtain it is to use
\(L_rh_0=L_1h_0+\alpha(r-1)(s h_0'-h_0)\), together with
\(L_1h_0=(s-1)^2\) and
\(\alpha(s h_0'-h_0)=1-s^{-\alpha/\beta}\).

Substitution in (1) gives the enhanced envelope

\[
\boxed{\qquad
G(r)\ge\mathcal E_r(s)
 :=\frac{(r-1)\{c s(1-s)
       +\delta[s^{-\alpha/\beta}+r-2]\}}{r-s},
\quad s\in I_r.
\qquad}
\tag{11}
\]

It incorporates the global axis obstacle and its derivative consequence.
At \(s=1\), it gives \(G(r)\ge\delta(r-1)\). At \(s=t\), when that
point belongs to the density interval, it gives the characteristic-line
condition combined with the negative-power obstacle. Its interior states
can also contribute to the optimal bound.

## 3. Closed scalar maximization for \(\alpha>1/2\)

Set \(\gamma=\alpha/\beta>1\), \(l=\max\{a,t\}\), and divide
\(\mathcal E_r\) by \(z=r-1>0\). Define

\[
N(s)=c s(1-s)+\delta(s^{-\gamma}+r-2),\qquad
F(s)=\frac{N(s)}{r-s}.
\]

Its derivative has the sign of

\[
\begin{aligned}
H(s)&=(r-s)N'(s)+N(s)\\
&=c(s^2-2rs+r)
 +\delta\{s^{-\gamma-1}[(\gamma+1)s-\gamma r]+r-2\}.
\end{aligned}
\tag{12}
\]

The second derivative of \(N\) gives the monotonicity formula

\[
H'(s)=(r-s)\bigl[\delta\gamma(\gamma+1)s^{-\gamma-2}-2c\bigr].
\tag{13}
\]

The bracket is strictly decreasing in \(s\). Hence \(H\) first increases
and then decreases, with either portion possibly absent. Moreover,

\[
H(1)=(r-1)[-c+\delta(1-\gamma)]<0.
\tag{14}
\]

It follows that \(F\) has at most one interior local maximum. When this
maximum exists, it is the largest root \(\xi\in(l,1)\) of \(H=0\),
and it lies on the strictly decreasing branch of \(H\). Every other
interior stationary point is a local minimum. Consequently,

\[
\boxed{\quad
\max_{s\in I_r}\mathcal E_r(s)
=(r-1)\max\{F(l),F(\xi)\},
\quad}
\tag{15}
\]

with the \(\xi\)-term included exactly when this interior local maximum
exists. If \(c=0\), or
\(\delta\gamma(\gamma+1)\ge2c\), then \(H\) is increasing and negative
on the whole interval, so the optimum is \(\mathcal E_r(l)\).

There is also a useful geometric endpoint region. The derivative of the
\(c\)-part has the sign of
\(s^2-2rs+r\), and its maximum is at
\(s_c=r-\sqrt{r(r-1)}\). The \(\delta\)-part is strictly decreasing
for every \(s\le1\), because its derivative numerator is increasing
and equals \((r-1)(1-\gamma)<0\) at \(1\). Thus

\[
l\ge s_c\quad\Longrightarrow\quad
\max_{I_r}\mathcal E_r=\mathcal E_r(l).
\tag{16}
\]

When \(l=t\), the boundary \(t=s_c\) is precisely

\[
r_*=[\alpha(2-\alpha)]^{-1},\qquad
t_*=(2-\alpha)^{-1}.
\tag{17}
\]

This is the same \(\eta=-1\) adjoint endpoint resonance found in the
[contact equations](continuum-contact-equations.md). For \(1<r\le r_*\), equation (16) holds whenever
\(t\ge a\).

### Exact rational-parameter certification

For rational \(\gamma=m/n\) in lowest terms, put \(s=u^n\). After
multiplication by the positive factor \(n u^{m+n}\), the stationary
equation (12) becomes the polynomial

\[
\begin{aligned}
P(u)={}&nc\,u^{m+n}(u^{2n}-2r u^n+r)\\
&+\delta\{(m+n)u^n-mr+n(r-2)u^{m+n}\}=0.
\end{aligned}
\tag{18}
\]

A rational bracket \([L,U]\) satisfying

\[
P(L)>0>P(U),\qquad
\delta\gamma(\gamma+1)<2cL^{m+2n}
\tag{19}
\]

isolates the unique decreasing-branch stationary maximum. The second
inequality makes \(H'<0\) throughout the bracket and beyond. Equations
(13)–(14) establish completeness of the two candidates in (15).
Rational power enclosures and interval evaluation then enclose both values
and the global maximum. Floating calculations may propose the bracket;
conditions (19) and the rational value intervals accept it.

## 4. A stronger normalized-margin upper bound

The [lower-signal adjoint estimate](continuum-global-obstacles.md) gives

\[
\int_a^1m\ge\frac{c\alpha}{2}(1-a)^2+\delta N_\alpha(a),
\qquad m=G'-c\alpha r\ge0,
\tag{20}
\]

provided \((1-\alpha a)/\beta\le M\). The axis and convexity estimates
also give

\[
-h'(a)\ge\delta(a^{-1/\beta}-1),\qquad
h'(M)\ge\delta\frac{M-1}{M-\alpha}.
\]

Under the homogeneous normalization

\[
h'(M)-h'(a)+\int_a^V m+c=1,
\]

put

\[
\begin{gathered}
A=a^{-1/\beta}-1+\frac{M-1}{M-\alpha}+N_\alpha(a),
\qquad B=1+\frac\alpha2(1-a)^2,\\
l=\max\{a,(1-\alpha V)/\beta\},\quad z=V-1,\\
K_\delta=\frac{z(l^{-\gamma}+V-2)}{V-l},\qquad
K_c=\frac{z l(1-l)}{V-l},\qquad
P_V=\frac\alpha2(V^2-1).
\end{gathered}
\]

The upper-signal envelope at \((l,V)\), together with
\(G(V)=cP_V+\int_1^V m\), implies

\[
\int_1^V m\ge\delta K_\delta+c(K_c-P_V).
\]

Adding all masses gives the new necessary bound

\[
\boxed{\quad
1\ge\delta(A+K_\delta)+c(B+K_c-P_V).
\quad}
\tag{21}
\]

If \(B+K_c-P_V\ge0\), it yields

\[
\boxed{\qquad \delta\le(A+K_\delta)^{-1}.\qquad}
\tag{22}
\]

The remaining \(c\)-coefficient is strictly positive for all five fixed
comparison boxes in the [verification inputs](../verification/continuum-20261015/upper-signal/boxes.json); the script accepts this by exact rational
comparison. It uses the rational lower estimate
\(N_\alpha(a)\ge\tfrac45(1-a)\) and exact negative-power enclosures.
The resulting upper bounds, with displayed decimals rounded upward, are:

| \(\alpha\) | Lower-signal margin bound | Upper bound from (22) |
|---|---:|---:|
| \(73/80\) | \(0.000833948793\) | \(0.000796533339\) |
| \(913/1000\) | \(0.000739053291\) | \(0.000706289242\) |
| \(1827/2000\) | \(0.000653251460\) | \(0.000624639643\) |
| \(457/500\) | \(0.000575706093\) | \(0.000550798511\) |
| \(183/200\) | \(0.000442959787\) | \(0.000424270892\) |

These bounds concern the normalized strict margin. The additional upper
signal mass sharpens that scalar quantity while retaining each fixed
parameter's feasibility question.

For fixed \(r\), the \(\delta\)-part of (11) is maximized at the left
density endpoint \(l(r)\). Its value there is strictly increasing in
\(r>1\). In the characteristic regime \(l=t\), it is
\(\beta(t^{-\gamma}+r-2)\), whose derivative is
\(\alpha\gamma t^{-\gamma-1}+\beta>0\). In the regime \(l=a\), its
derivative has numerator
\(z^2+2(1-a)z+(a^{-\gamma}-1)(1-a)>0\).
Thus the upper signal endpoint \(V\) supplies the strongest coefficient
\(K_\delta\) in this family.

## 5. Scope and exact replay

The positive-measure classification concerns one fixed upper signal fiber
and the full anchored convex entropy cone. The enhanced envelope uses the
inhomogeneous obstacle supplied by the equilibrium signal fiber. The scalar
upper bounds concern the normalized strict margin on each displayed
comparison rectangle. A complete global parameter obstruction also combines
signal monotonicity and constraints from other fibers.

The starting joint criterion and energy are stated in
[the positive-potential milestone](positive-potential-091.md). The lower
signal mass bound, the axis obstacle, and the original normalized-margin
bound are proved in [the global-obstacle note](continuum-global-obstacles.md).
The cutoff tests, singular endpoint lemma, envelope simplification, scalar
optimization, and strengthened mass sum above have self-contained proofs.

The [verification package](../verification/continuum-20261015/upper-signal/)
contains explicit comparison boxes, frozen rational stationary-root brackets,
a standard-library verifier, and an exact receipt. From the repository root:

```sh
python3 -S verification/continuum-20261015/upper-signal/verify_upper_signal.py
python3 -S verification/continuum-20261015/upper-signal/verify_upper_signal.py --check-manifest
```

The replay verifies polynomial coefficients and rational bracket inequalities,
encloses both global-maximum candidates, and accepts all five strengthened
margin bounds through exact integer-power comparisons. The frozen brackets
serve as inputs; every acceptance check uses `Fraction` arithmetic. The hash
manifest binds the proof, inputs, verifier, and receipt to the independent
review.
