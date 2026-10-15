# Joint-entropy structure and exact mechanism ceilings

Research date: 2026-10-15. Model and solution class: the normalized logistic Keller–Segel system on the whole space, every growth rate lambda > 0, and global bounded classical solutions with BUC initial density of positive infimum. The coefficient is alpha = chi/mu.

## 1. Comparison-only ceiling

For a trace constant eta, the existing square uses

$$
\kappa_\eta(\alpha)=\frac{1-\eta\alpha+\sqrt{(1+\eta\alpha)^2-\alpha^2}}2.
$$

A positive comparison lower bound requires kappa_eta(alpha) > alpha. Squaring the positive side gives

$$
(1+\eta\alpha)^2-\alpha^2-[(2+\eta)\alpha-1]^2
=\alpha[4(1+\eta)-(5+4\eta)\alpha].
$$

The resulting ceiling is alpha < 4(1+eta)/(5+4eta): 4/5 for the all-dimension track and 5/6 for the eta = 1/4 track. Dimension-specific eta = 1/d gives 4(d+1)/(5d+4).

## 2. Eliminate the signal multiplier

For fixed h and margin delta, put H(s)=s h'(s)-h(s), R(s)=s(s-1)h'(s), and

$$
F_\delta(s;r)=\frac{R(s)-\delta[(s-1)^2+(r-1)^2]}{s-r}-\alpha H(s).
$$

The joint inequality requires

$$
\sup_{s<r}F_\delta(s;r)\le G(r)\le\inf_{s>r}F_\delta(s;r).
$$

These envelopes diagnose a density-entropy obstruction independently of the chosen basis for G. An increasing G also requires compatibility of the monotone envelopes. The anchor G(1)=0 supplies, for s<1,

$$
(1-\alpha)s[-h'(s)]\ge\alpha h(s)+\delta(1-s).
$$

The homogeneous equality has the power law $h(s)\propto s^{-\alpha/(1-\alpha)}$. Efficient witnesses combine a gentle region around equilibrium with a steep lower-density layer.

## 3. Exact finite-function obstructions

There are exact rational Farkas certificates at the following endpoints:

| Frozen track | alpha | Rational inner rectangle [a,M] x [a,V] | Nonnegative dual terms |
| --- | --- | --- | --- |
| all dimensions, eta = 0 | 79/100 | [49/500, 439/100] x [49/500, 1239/1000] | 114 |
| dimensions at most four, eta = 1/4 | 81/100 | [207/1000, 219/50] x [207/1000, 593/500] | 230 |

These obstructions apply to every convex C1 density entropy h and every signal multiplier G with h(1)=h'(1)=G(1)=0 and a strictly positive quadratic joint margin on those rectangles. They cover arbitrary function families and polynomial degrees. The dual proofs use density convexity and joint dissipation.

To prove the statement, suppose the joint margin is delta > 0.

At the rational nodes s_i and r_j supplied in each certificate, write h_i=h(s_i), p_i=h'(s_i), and g_j=G(r_j). Remove the three zero variables at equilibrium. The joint inequalities give

$$
-\alpha(s_i-r_j)h_i-s_i[(s_i-1)-\alpha(s_i-r_j)]p_i+(s_i-r_j)g_j
\le-\delta[(s_i-1)^2+(r_j-1)^2].
$$

For adjacent density nodes, convexity gives the supporting-line inequality

$$
-h_i+h_{i+1}-(s_{i+1}-s_i)p_{i+1}\le0.
$$

These necessary finite inequalities suffice for both obstructions. Divide each row by the maximum absolute nonzero coefficient. Write the resulting finite system as A x <= delta b, with zero entries of b for convexity rows.

The supplied rational weights y satisfy y >= 0, A^T y = 0, and b^T y = -1 exactly. Taking their nonnegative weighted sum gives 0 <= -delta < 0, a contradiction.

The replay script also proves that each rational inner rectangle lies inside every rectangle allowed by the frozen comparison inequalities at that alpha. For both rational thresholds t = 1/V and t = alpha/[1-(1-alpha)a], it verifies

$$
2t-1+\eta\alpha>0,\qquad
(1+\eta\alpha)^2-\alpha^2<(2t-1+\eta\alpha)^2,
$$

which gives kappa_eta(alpha) < t. The upper-density inclusion follows from M < (1-alpha a)/(1-alpha). Thus no frozen-contract witness exists at either endpoint.

The same ceilings exclude larger frozen-contract endpoints. A witness at a larger alpha scales to either stated endpoint by the existing affine entropy identity. Its comparison rectangle contains the rational inner rectangle: kappa_eta decreases on the relevant alpha interval, the density lower capacity decreases with alpha and increases with kappa, and the upper density capacity increases with alpha and decreases with its lower bound.

Replay uses Python's standard library only:

```bash
python counterexamples/joint-entropy-ceilings/verify_obstruction.py counterexamples/joint-entropy-ceilings/all-alpha-079.json counterexamples/joint-entropy-ceilings/four-alpha-081.json
```

Floating optimization located each finite support; exact rational linear algebra reconstructed its weights. The clean replay artifacts contain rational nodes, inequality labels and rational weights. Replay reconstructs the necessary inequalities and verifies the exact dual equalities directly.

## 4. New one-dimensional square

For the one-dimensional Bessel kernel Bf(x) = (1/2) integral exp(-|y-x|) f(y) dy, let p,q > 0 and define

$$
c_1=2-\alpha/2-p^2-p+2q,\qquad
c_0=\alpha/2-q(q+p+1),\qquad
K=1-\alpha/2+q(1+p).
$$

Half-line integration by parts gives the global identity

$$
\begin{aligned}
\mathcal Q_\alpha(x)={}&K v(x)^2+(p+\alpha/2)v'(x)^2\\
&+B_y[(v''(y)+p\,\operatorname{sgn}(y-x)v'(y)+qv(y))^2](x)\\
&+c_1B[(v')^2](x)+c_0B[v^2](x).
\end{aligned}
$$

For nonnegative c_0,c_1, this proves Q_alpha >= K v^2. At alpha=9/10, the rational choice

$$
p=9867/10000,\quad q=821/4000,\quad
K=38310807/40000000
$$

has c_1=22311/10^8 and c_0=8181/(8*10^7). It supports the strict rectangle a=603/1000, V=10441/10000, M=2287/500. The new one-dimensional contract and exact entropy witness are developed separately from the frozen all-dimension/four-dimension contracts.

For the optimal real square, put A=2-alpha/2, B_0=alpha/2, y_±=(A±sqrt(A^2-4B_0))/2, k_±=(sqrt(1+4y_±)-1)/2, p=k_++k_-, q=k_+k_-. Then c_0=c_1=0 and K=1-q^2. Its positive-comparison ceiling is approximately 0.9531508423. This identifies the remaining comparison restriction of this one-dimensional square family.

The [independent AI review](../../docs/reviews/joint-entropy-ceilings-20261015.md) rederives the necessary inequalities and rectangle containment. Its [Fraction replay](independent_review.py) uses a separate variable representation and exact summation.
