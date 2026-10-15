# Positive signal-potential energy: literature and contribution

Research date: 15 October 2026.

This note places the positive signal-potential criterion among established inverse-elliptic energy and chemotaxis entropy methods. Its contribution is the combination of the screened signal potential, the logistic reaction term, a one-dimensional cancellation, and an exactly verifiable joint inequality for whole-space stabilization.

## Model and solution class

The normalized model is

$$
u_t=\Delta u-\alpha\lambda\nabla\!\cdot(u\nabla v)
       +\lambda u(1-u),\qquad v=Bu,\qquad B=(I-\Delta)^{-1}.
$$

Here $\lambda>0$ is arbitrary and $\alpha=\chi/\mu$. The stabilization criterion concerns global bounded classical solutions on $\mathbb R^d$ whose initial density is bounded and uniformly continuous with positive infimum. Its conclusion is exponential convergence of $u$ to $1$ in the uniform norm and of $v$ to $1$ in $W^{1,\infty}$. The decay constants can depend on the parameters, dimension, and solution bounds.

Write $q=u-1$ and $z=v-1=Bq$. For $c\ge0$, the added positive energy is

$$
\mathcal E_c=\int h(u)+\frac c2\int qBq,
\qquad
\int qBq=\int(z^2+|\nabla z|^2).
$$

Thus the potential term is the squared inhomogeneous $H^{-1}$ norm of the density perturbation and the squared $H^1$ norm of its screened signal. The unweighted formulas apply to periodic fields or fields for which the integrations are justified. Translated weights provide the whole-space version below.

## Primary precedents

| Primary source and location | Established energy mechanism | Scope relevant to this comparison |
| --- | --- | --- |
| J. Azzam and J. Bedrossian, *Bounded Mean Oscillation and the Uniqueness of Active Scalar Equations*, [arXiv:1108.2735v2](https://arxiv.org/abs/1108.2735v2), revised 3 November 2012; Theorems 2, 5, and 6 | For a difference $w$ of two solutions, solve $-\Delta\varphi=w$ and evolve the positive energy $\frac12\int|\nabla\varphi|^2$. Theorem 5 gives quantitative $\dot H^{-1}$ stability for dissipative active scalars. | The active-scalar class includes parabolic–elliptic Patlak–Keller–Segel equations. Theorems impose their stated integrability and velocity-operator assumptions. The inverse potential is the homogeneous Poisson potential; the conclusions concern uniqueness and stability of solution differences. Logistic equilibrium stabilization and the joint criterion below have a separate scope. |
| M. Burger, P. Laurençot, and A. Trescases, *Delayed Blow-Up for Chemotaxis Models with Local Sensing*, [arXiv:2005.02734v2](https://arxiv.org/abs/2005.02734v2), revised 4 June 2020; [DOI:10.1112/jlms.12420](https://doi.org/10.1112/jlms.12420); §2.1, equation (2.1), and §2.2 | With $K=(-\Delta_N)^{-1}$ on mean-zero fields, the positive dual energy $\frac12\langle u-m,K(u-m)\rangle$ supplies an additional estimate. Its bound controls the entropy from below. | The model has local-sensing diffusion $u_t=\Delta(e^{-v}u)$, mass conservation, and bounded Neumann domains. Positive inverse-elliptic energy and entropy are used together. Their duality balance follows from that diffusion structure. |
| M. Winkler, *A three-dimensional Keller–Segel–Navier–Stokes system with logistic source: Global weak solutions and asymptotic stabilization*, J. Funct. Anal. 276 (2019), 1339–1401; [author manuscript](https://math.uni-paderborn.de/fileadmin/mathematik/ag-partielle-differentialgleichungen/Publikationen/Winkler/2019/three_dimensional_KS_NS_homepage.pdf), [DOI:10.1016/j.jfa.2018.12.009](https://doi.org/10.1016/j.jfa.2018.12.009); §8.1, equation (8.2), Lemma 8.1 | The positive mixed energy is $\int[n-n_* -n_*\log(n/n_*)]+\frac B2\int(c-n_*)^2$, with $B>0$. Lemma 8.1 derives dissipation under $\mu>\chi\sqrt\rho/4$ for logistic source $\rho n-\mu n^2$. | This is a direct precedent for combining logistic relative entropy and a positive signal penalty in attractive chemotaxis. It treats a fully parabolic signal and fluid coupling in a bounded three-dimensional domain. Its signal penalty is an $L^2$ term. |
| H.-Y. Jin and Z.-A. Wang, *The Keller–Segel system with logistic growth and signal-dependent motility*, Discrete Contin. Dyn. Syst. B 26 (2021), 3023–3041; [author manuscript](https://www.polyu.edu.hk/ama/profile/zawang/JW-PEKS-sub-R1.pdf), [DOI:10.3934/dcdsb.2020218](https://doi.org/10.3934/dcdsb.2020218); Theorem 1.1, Lemma 3.8, equations (54)–(56) | The entropy $\int(u-1-\log u)$ is differentiated and combined with the elliptic identity obtained by testing $\Delta v+u-v=0$ against $v-1$. A positive multiple of this identity yields signal-gradient dissipation. | The theorem treats bounded smooth Neumann domains in two dimensions and signal-dependent motility. Exponential stabilization holds when $\mu>K_0/16$, where $K_0=\sup_{v\ge0}|\chi(v)|^2/\gamma(v)$. The elliptic test is a constraint in the entropy derivative. |

These precedents establish positive inverse-elliptic metrics, positive signal penalties, and entropy–duality combinations as available mathematical tools. They provide the appropriate basis for assessing the specific criterion used here.

## The model-specific combination

The screened potential has the exact derivative

$$
\begin{aligned}
\frac d{dt}\frac c2\int qBq
={}&-c\int\nabla q\cdot\nabla z
 +c\alpha\lambda\int u|\nabla z|^2
 -c\lambda\int u qz,\\
\int\nabla q\cdot\nabla z
={}&\int\bigl(|\nabla z|^2+(\Delta z)^2\bigr).
\end{aligned}
$$

The last term retains the correlation between the logistic reaction and the signal perturbation. With $h(1)=h'(1)=G(1)=0$, define

$$
H(s)=s h'(s)-h(s),\qquad R(s)=s(s-1)h'(s).
$$

On an eventual comparison rectangle $[a,M]\times[a,V]$, a sufficient certificate consists of positive margins $h_0,g_0,\delta$ and the inequalities

$$
h''\ge h_0,\qquad G'(r)\ge c\alpha M+g_0,
$$

$$
R(s)-[\alpha H(s)+G(r)](s-r)
  +c s(s-1)(r-1)
\ge\delta\bigl[(s-1)^2+(r-1)^2\bigr].
$$

The cubic term in this joint inequality comes directly from the logistic contribution to the positive potential derivative. The entropy $h$, multiplier $G$, and coefficient $c$ are selected together.

On the line, the elliptic relation $u=v-v''$ yields

$$
\int u(v')^2=\int v(v')^2,
\qquad
v''(v')^2=\frac13\bigl((v')^3\bigr)'.
$$

This elementary total-derivative identity sharpens the certificate to

$$
G'(r)\ge c\alpha r+g_0.
$$

The contribution concerns this identity's role in the positive screened-potential criterion and its interaction with the logistic joint inequality. The calculus identity itself is standard.

## Whole-space localization and exact acceptance

For bounded positive data with no spatial decay assumption, use translated weights

$$
\phi_y(x)=\exp\bigl(-\varepsilon\sqrt{1+|x-y|^2}\bigr).
$$

The localized potential is positive for sufficiently small $\varepsilon$ because

$$
\int\phi_y qz
=\int\phi_y(z^2+|\nabla z|^2)-\frac12\int\Delta\phi_y z^2
\ge\int\phi_y|\nabla z|^2+
      (1-\varepsilon^2/2)\int\phi_y z^2.
$$

Differentiation produces the resolvent commutator

$$
w=B(\phi_y q)-\phi_y z,\qquad
(I-\Delta)w=2\nabla\phi_y\cdot\nabla z+z\Delta\phi_y.
$$

Weighted coercivity bounds its contribution by small quadratic errors. In one dimension the additional cubic flux is

$$
\int\phi_y u(v')^2
=\int\phi_y v(v')^2+\frac13\int\phi_y'(v')^3.
$$

The derivative of the weight supplies a factor $\varepsilon$, and bounded signal gradients allow absorption into the strict margins. Uniformity in $y$ then gives uniform decay. This provides the connection from the joint certificate to the stated whole-space solution class.

Exact rational polynomial witnesses and finite inequality verification supply coefficient records for this criterion. Piecewise polynomial entropies with continuous first derivative fit the $C^{1,1}$ chain rule on the compact comparison interval. Numerical feasibility identifies candidates for this exact verification step.

## Contribution statement and review status

A precise contribution statement is:

> We combine a positive Bessel-potential correction to a convex density entropy with the logistic reaction balance, a one-dimensional cubic-flux cancellation, and an increasing elliptic multiplier. Translated-weight commutator estimates extend the criterion to bounded uniformly continuous positive data on the whole line. Exact rational certificates choose the entropy, potential coefficient, and multiplier and verify the resulting parameter bounds.

The source comparison above supports this specific combination as the subject of the project's method contribution. The literature search covered positive $H^{-1}$ energies, screened-potential and signal energies, logistic entropy stabilization, entropy–duality estimates, and one-dimensional cubic gradient cancellations. Priority for the entire combination remains a question for specialist literature review; the established components receive explicit attribution here.

As of this research snapshot, the analytic closure has passed a separate AI critical review. External mathematical review is pending. The fixed $\alpha=91/100$ C² coefficient record passes all eleven exact conditions on 196 rational Bernstein rectangles, with a separate complete Fraction reconstruction. The [contract](contract-potential-1d.md) and [analytic review](reviews/positive-potential-20261015.md) fix the model, general-data scope and proof.

## 中文说明

正的逆椭圆能量、正的信号惩罚项和熵—对偶估计已有明确先例。本项目的方法贡献集中于这一具体组合：正 Bessel 势能产生 logistic 三次联合项，一维总导数抵消把信号导数条件改进为 $G'(r)\ge c\alpha r+g_0$，平移权与预解式交换子连接到全空间 BUC 正初值，精确有理证书验证参数范围。解析闭包已通过单独 AI 审查；外部数学审查待完成。$\alpha=91/100$ 的精确证书正在修复与验收。
