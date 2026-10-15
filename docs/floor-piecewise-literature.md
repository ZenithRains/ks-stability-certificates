# Density-floor calibration and piecewise entropy: mathematical sources

Research date: 15 October 2026.

This continuation combines classical obstacle duality, Hilbert-space moment bounds, piecewise Lyapunov construction, and polynomial entropy verification in the logistic Keller–Segel comparison and dissipation estimates. The project-specific objects are the kernel-matched rational calibration, the resulting density–signal rectangle, and the fixed entropy certificates.

## Model and coefficient records

The normalized whole-space model is

$$
u_t=\Delta u-\alpha\lambda\nabla\!\cdot(u\nabla v)+\lambda u(1-u),
\qquad v=(I-\Delta)^{-1}u,\qquad \alpha=\chi/\mu.
$$

The records concern every $\lambda>0$ and global bounded classical solutions with $u_0\in BUC(\mathbb R^d)$ and $\inf u_0>0$. Their stabilization conclusion is uniform exponential decay of $u-1$ and of $v-1$ in $W^{1,\infty}$, with constants depending on the parameters and datum.

| Dimensions | Exact endpoint $\alpha_0$ |
| --- | --- |
| $d=1$ | $73/80=0.9125$ |
| $1\le d\le3$ | $169/200=0.845$ |
| $1\le d\le5$ | $33/40=0.825$ |
| $1\le d\le7$ | $81/100=0.81$ |
| $1\le d\le9$ | $403/500=0.806$ |

Each fixed certificate extends to $0<\alpha\le\alpha_0$ through its stated parameter-descent argument. Arithmetic acceptance and external mathematical review have separate records. External independent PDE review has status `pending`.

The [one-dimensional milestone](../theory/piecewise-floor-09125.md) combines the two constructions discussed here. The [radial calibration](../theory/radial-calibration-20261015.md) and [odd-dimensional calibration](../theory/odd-calibrations-20261015.md) documents describe the higher-dimensional mechanisms. The sources of the positive nonlocal energy are recorded in [positive-potential-literature.md](positive-potential-literature.md).

## A positive density floor in the signal comparison

For $d=1$, retain an established lower bound $u\ge a>0$ while estimating the pointwise signal quadratic. After even symmetrization at a point with $v(0)=V$, the associated constrained energy is

$$
E_a(V)=\inf\int_0^\infty e^{-s}
\left[(v'')^2+\left(2-\frac\alpha2\right)(v')^2+\frac\alpha2v^2\right]ds,
$$

with $v(0)=V$, $v'(0)=0$, boundedness, and $v-v''\ge a$. This is a weighted quadratic optimization with a differential obstacle. Its definition fixes the point, weight, operator, and floor used in this Keller–Segel comparison.

The [piecewise contract](contract-piecewise-1d.md#positive-floor-signal-comparison) uses a nonnegative sum of Gamma tests. Their weighted adjoint equation supplies $\phi$, $I$, $C$, and $N>0$ such that averaging the two outward half-lines cancels the first-derivative boundary terms. Cauchy–Schwarz then gives

$$
\mathcal Q_\alpha(x)\ge Kv(x)^2+
\frac{(aI+Cv(x))_+^2}{N}.
$$

Polynomial–exponential tests with rational parameters give rational adjoint coefficients and exact factorial Laplace moments. The accepted $73/80$ record uses six positive atoms and seven strict comparison stages.

| Primary source and location | Established mathematical tool | Application in this project |
| --- | --- | --- |
| W. Cao and D. Yang, *Adaptive optimal control approximation for solving a fourth-order elliptic variational inequality*, Comput. Math. Appl. 66 (2014), 2517–2531; [DOI:10.1016/j.camwa.2013.09.018](https://doi.org/10.1016/j.camwa.2013.09.018), [author full text](https://faculty.ecnu.edu.cn/picture/article/1606/89/a9/2bf0938b4c5088a0595943470647/07326bb7-e097-426d-8bc1-1ffa3ebc5b7f.pdf.x); Theorem 2.1, equations (2.1)–(2.3); Theorem 2.2, equations (2.5)–(2.6) | A fourth-order curvature-obstacle problem with $\Delta y\le0$ is equivalent to quadratic optimal control with $-\Delta y=u\ge0$ on a convex planar Dirichlet domain. The optimality system includes $u=\max\{0,p\}$. | A source lower bound becomes a differential inequality on its elliptic potential. The screened operator, exponential half-line weight, point value, and signal quadratic determine the present constrained problem. |
| P. Harasim and J. Valdman, *Verification of functional a posteriori error estimates for obstacle problem in 1D*, Kybernetika 49 (2013), 738–754; [journal PDF](https://www.kybernetika.cz/content/2013/5/738/paper.pdf); §2, equation (6), Lemma 2.1 | A nonnegative obstacle multiplier gives an unconstrained perturbed energy whose minimum bounds the obstacle energy from below. Lemma 2.1 supplies an optimal multiplier. | Nonnegative adjoint tests give certified lower bounds for the weighted floor-constrained signal energy. Numbering follows the journal PDF. |
| S. Repin and J. Valdman, *Error identities for variational problems with obstacles*, ZAMM 98 (2018), 635–658; [DOI:10.1002/zamm.201700105](https://doi.org/10.1002/zamm.201700105), [preprint](https://arxiv.org/pdf/1702.08689); equations (1)–(4), Theorem 1, equations (28)–(30) in the preprint | Convex primal and Fenchel-dual energies give a duality-gap identity. Obstacle constraints contribute explicit coincidence-set terms alongside quadratic errors. | Admissible primal profiles and nonnegative dual calibrations provide complementary bounds on the model-specific capacity. |
| N. Aronszajn, *Theory of reproducing kernels*, Trans. Amer. Math. Soc. 68 (1950), 337–404; [DOI:10.1090/S0002-9947-1950-0051437-7](https://doi.org/10.1090/S0002-9947-1950-0051437-7), [full text](https://pages.stat.wisc.edu/~wahba/stat860/pdf2/aronszajn.pdf); Part I, §3, pp. 345–346, equation (1) | Finite-dimensional Hilbert-space kernels are expressed using the inverse Gram matrix of an independent generating family. | Gram optimization chooses an aggregate adjoint test. The fixed certificate verifies its nonnegative weights and exact squared norm. |

The finite-test bound is an application of these classical dual and Hilbert-space tools. For moment lower bounds $b_i$ and Gram matrix $N$, completing a square gives

$$
R\ge2\eta^Tb-\eta^TN\eta\qquad(\eta_i\ge0).
$$

The accepted implementation fixes a single nonnegative aggregate test and verifies its Cauchy–Schwarz bound exactly. This keeps the continuous source constraint and the finite arithmetic certificate connected through an explicit adjoint identity.

The [density-floor capacity barrier](../theory/density-floor-capacity-barrier.md) gives an exact upper limitation for this static feedback mechanism. Its threshold is $\alpha_*\approx0.9531508423$. The proof uses an explicit admissible trial profile in the constrained energy.

## Piecewise convex entropy and signal margins

The positive-potential energy is

$$
\mathcal E=\int h(u)+\frac c2\int(u-1)B(u-1),\qquad c\ge0.
$$

Local polynomial curvatures define $h''$ on rational density intervals. Integrating from $h(1)=h'(1)=0$ fixes continuity of $h,h'$ at every knot. A positive piecewise polynomial margin $m$ defines

$$
G(r)=\frac{c\alpha}{2}(r^2-1)+\int_1^r m(t)\,dt,
\qquad m\ge m_0>0.
$$

Thus $h\in C^{1,1}$, $G\in W^{1,\infty}$, and $G'-c\alpha r=m$ almost everywhere. The complete certificate verifies uniform convexity, the signal margin, and

$$
R(s)-[\alpha H(s)+G(r)](s-r)+c s(s-1)(r-1)
\ge\delta[(s-1)^2+(r-1)^2],
$$

where $H(s)=sh'(s)-h(s)$ and $R(s)=s(s-1)h'(s)$.

| Primary source and location | Established mathematical tool | Application in this project |
| --- | --- | --- |
| R. Kamyar, C. Murti, and M. M. Peet, *Constructing Piecewise-Polynomial Lyapunov Functions for Local Stability of Nonlinear Systems Using Handelman's Theorem*, [arXiv:1408.5189v4](https://arxiv.org/pdf/1408.5189), 21 November 2014; Theorem 3, LP (13), Lemma 2 | Linear feasibility conditions select piecewise polynomial Lyapunov functions, enforce matching across interfaces, and verify positivity on each cell for polynomial ODEs on convex polytopes. | Rational interval subdivision and matching conditions represent the density entropy and signal multiplier. Convexity and the joint Keller–Segel dissipation inequality supply the model-specific obligations. |
| A. Jüngel and D. Matthes, *An algorithmic construction of entropies in higher-order nonlinear PDEs*, Nonlinearity 19 (2006), 633–659; [DOI:10.1088/0951-7715/19/3/006](https://doi.org/10.1088/0951-7715/19/3/006), [author manuscript](https://www.tuwien.at/index.php?eID=dumpFile&f=188214&t=f&token=456b340cc1ab7d5c6174537883d9febc3e97b5eb); §1.1, equations (6)–(9) | Integration-by-parts expressions modify entropy production, and nonnegativity is reduced to a polynomial decision problem. The examples include one-dimensional thin-film and quantum diffusion equations. | The screened logistic entropy identity and potential correction produce the polynomials verified here. |
| G. Fantuzzi, *Verification of some functional inequalities via polynomial optimization*, [arXiv:2201.00362](https://arxiv.org/pdf/2201.00362); [DOI:10.1016/j.ifacol.2022.09.018](https://doi.org/10.1016/j.ifacol.2022.09.018); §2, Problems 1–2, Remark 3; Propositions 13 and 16, equations (24)–(25) | Integral inequalities over constrained function classes admit sufficient algebraic positivity conditions and optimization of affine parameters. Remark 3 includes differential, boundary, and integral inequalities. | Exact rational reconstruction and complete Bernstein covers verify the fixed entropy and comparison data. |

The accepted $73/80$ witness has nineteen density-curvature intervals and fourteen signal-margin intervals, with degree at most four on each interval. Its two equilibrium curvatures are distinct. All 303 continuous-domain checks pass with complete covers. The [contract](contract-piecewise-1d.md#joint-entropy-over-the-complete-segment-product) and [milestone](../theory/piecewise-floor-09125.md) give the exact data and review links.

Piecewise convex functions, local polynomial bases, chain rules, and positive margin representations supply the established mathematical tools. This record combines their flexibility with the density-floor calibration and positive-potential dissipation. The exact certificate supplies the resulting coefficient bound. Earlier unsuccessful global-polynomial searches describe the tested representations; the accepted record establishes the larger verified range.

## 中文说明

本轮工作把经典障碍问题对偶、Hilbert 空间矩估计、分片 Lyapunov 构造和多项式熵验证用于当前 Keller–Segel 比较与耗散。具体成果是核匹配的有理伴随校准、自洽密度—信号区间，以及完整精确验收的分片熵证书。一维记录达到 $\alpha=73/80$。静态密度下界容量反馈的精确机制边界为 $\alpha_*\approx0.9531508423$，其适用范围和证明单独记录。
