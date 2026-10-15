# Literature and method contributions

Research snapshot: 15 October 2026.

This project develops kernel-compatible bounds for the logistic Keller–Segel signal, explicit radial calibrations, exact integral certificates and optimized density–signal entropies. These ingredients extend sufficient coefficient ranges for uniform exponential stabilization. The [positive-potential literature review](positive-potential-literature.md) records the additional nonlocal-energy contribution. The comparison below identifies the established analytic tools and the model-specific contributions.

## Model and result class

The physical system is

$$
n_t=\Delta n-\chi\nabla\cdot(n\nabla c)+\lambda n-\mu n^2,
\qquad (I-\Delta)c=n
\quad\text{on }\mathbb R^d.
$$

Set $u=\mu n/\lambda$, $v=\mu c/\lambda$ and $\alpha=\chi/\mu$. The normalized system is

$$
u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)
+\lambda u(1-u),\qquad v=(I-\Delta)^{-1}u.
$$

The general-data result class consists of global bounded classical solutions with $u_0\in BUC(\mathbb R^d)$ and $\inf u_0>0$, for every growth rate $\lambda>0$. The stabilization conclusion is

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}
\le Ce^{-\omega t},\qquad t\ge1,
$$

with $C,\omega>0$ depending on the parameters and datum.

The coefficient records and analytic review states are tracked separately. At this research snapshot:

| Dimension | Coefficient endpoint | Certificate state |
|---|---:|---|
| $d=1$ | $91/100=0.91$ | Exact signal comparison and positive-potential joint entropy accepted |
| $1\le d\le3$ | $83/100=0.83$ | Exact radial calibration and joint entropy accepted |
| $d=4$ | $409/500=0.818$ | Exact radial calibration and joint entropy accepted |

External independent PDE review has status **pending**. Each row combines signal comparison, a complete exact joint entropy certificate and the analytic closure. The one-dimensional row uses the [positive-potential energy](../theory/positive-potential-091.md); the earlier kernel-square local-entropy track reaches `901/1000`.

## Comparison with existing stabilization theorems

The following table uses the present ratio $\alpha=\chi/\mu$. Each source retains its spatial domain, signal dynamics and initial-data class.

| Source and precise location | Domain and data | Sufficient condition in the present notation | Conclusion |
|---|---|---|---|
| Salako–Shen [1], Theorem 1.8, (1.17)–(1.18) | $\mathbb R^d$; BUC datum with positive infimum | $\mu>2\chi$, equivalently $\alpha<1/2$, for every $\lambda>0$ | Global classical solution and uniform convergence of density and signal |
| Salako–Shen [2], Theorem 1.5, (1.22)–(1.23), Remark 1.3 | $\mathbb R^d$; strictly positive BUC perturbations; constant coefficients as a specialization of the heterogeneous model | $\alpha<1/2$ for the constant-coefficient specialization | Uniform exponential convergence of density and signal |
| Chen–Ruau–Shen [3], Theorem 2.4(i), (2.13), Section 7.1 | Bounded connected smooth Neumann domain; global bounded positive classical solutions | $\alpha^2\lambda<16$ | Exponential convergence to the positive constant equilibrium |
| Galakhov–Salieva–Tello [4], Theorem 1.2 | Bounded regular Neumann domain; positive datum satisfying the stated $W^{1,p}$ and boundary conditions | $\alpha<1/2$ after setting all three nonlinear exponents to one | Uniform convergence; the original theorem also treats power nonlinearities |

In [3], set the sensitivity exponent $\beta=0$, the three exponents $m=\gamma=\alpha_{\rm source}=1$, the signal coefficients $\mu_{\rm signal}=\nu=1$, the growth $a=\lambda$ and the damping $b=\mu$. Formula (2.13) becomes $\chi<4\mu/\sqrt\lambda$. Hence this bounded-domain condition covers every $0<\alpha<1$ when $0<\lambda\le16$. The whole-space general-data results in this project use translated weighted entropies to handle the stated BUC class.

Two neighboring lines of work provide additional context. Burczak–Granero-Belinchón [5], Theorems 2–3, obtain homogeneous asymptotics for fractional diffusion on a fixed torus in dimensions one and two. Their conditions retain the diffusion order, absolute coefficients and spatial scale. Li–Chen [6] study whole-space parabolic–parabolic systems; their stabilization result treats logistic exponents between one and two. These conclusions concern their respective operators and parameter regimes.

### The 2023 corrigendum to [1]

The associated corrigendum [7] identifies repairs to the proof of Theorem 1.1, specifically estimates (3.18), p. 5652, and (3.19), p. 5653. The publisher's accessible text confirms these locations and the two correction subsections. Verification of the complete replacement estimates remains an open literature-check item. The latest arXiv version of [1] is v3, dated 22 June 2017; the corrigendum is a separate 2023 publication.

## Kernel-compatible signal bounds

Write $B=(I-\Delta)^{-1}$ and $u=v-\Delta v$. The exact signal evolution is

$$
v_t=\Delta v+\lambda v-\lambda\mathcal Q_\alpha,
$$

where

$$
\begin{aligned}
\mathcal Q_\alpha={}&(1-\alpha)B(u^2)
+\frac\alpha2\{v^2+B(v^2)\}
+\frac\alpha2|\nabla v|^2\\
&+\frac{3\alpha}2B(|\nabla v|^2)
+\alpha B(|D^2v|^2).
\end{aligned}
$$

A full-point bound $\mathcal Q_\alpha\ge Kv^2$ supplies an eventual signal upper capacity $1/K$. Scalar density comparisons then give the lower and upper capacities

$$
\frac{1-\alpha/K}{1-\alpha},
\qquad
\frac{1-\alpha a}{1-\alpha},
$$

where $a$ is a chosen strict density lower bound. The condition $K>\alpha$ makes the first capacity positive. Improving $K$ therefore strengthens the rectangle used by the joint entropy.

In one dimension, the exact kernel $Bf(x)=\tfrac12\int e^{-|y-x|}f(y)\,dy$ yields a half-line square identity. Opposite first derivatives on the two half-lines cancel the mixed boundary terms. The construction gives an explicit sharp constant for the specified signal quadratic and an associated positive-density extremizing profile. This is a model-specific coercivity theorem and supplies the comparison step in the one-dimensional coefficient record.

## Radial calibration and weighted point capacity

Average the signal over rotations about a fixed center, and denote its radial profile by $f(r)$. Convexity of the quadratic derivative terms and radial integration by parts give

$$
\mathcal Q_\alpha(x)\ge(1-\alpha/2)v(x)^2+
\int_0^\infty w_d(r)
\left\{f''(r)^2+D_d(r)f'(r)^2+\frac\alpha2f(r)^2\right\}\,dr,
$$

with the Bessel kernel $K_d$,

$$
w_d(r)=|S^{d-1}|r^{d-1}K_d(r),\qquad
D_d(r)=2-\alpha/2+\frac{d-1}{r^2}
-(1-\alpha)(d-1)\frac{K_d'(r)}{rK_d(r)}.
$$

This weighted radial decomposition belongs to the Hardy–Rellich tradition. Ghoussoub–Moradifam [8], Theorem 3.1 and its proof in the cited arXiv version, exhibit the correction term $(d-1)(V/r^2-V'/r)$. Their theorem uses a specified origin-weight hypothesis. The present Bessel-kernel calculation supplies its own origin and infinity boundary limits for bounded smooth signals.

A calibration represents evaluation at the center through

$$
f(0)=\int_0^\infty w_d(gf''+sf'+qf)\,dr,
\qquad (w_dg)''-(w_ds)'+w_dq=0,
$$

with the matching endpoint conditions. Weighted Cauchy–Schwarz gives

$$
f(0)^2\le J\int_0^\infty w_d
\left\{f''{}^2+D_df'{}^2+\frac\alpha2f^2\right\}\,dr,
\quad
J=\int_0^\infty w_d
\left(g^2+\frac{s^2}{D_d}+\frac{2q^2}{\alpha}\right)\,dr.
$$

Thus a rigorous upper bound $J\le J_0$ supplies

$$
\mathcal Q_\alpha(x)\ge
\left(1-\frac\alpha2+\frac1{J_0}\right)v(x)^2.
$$

The abstract step is quadratic trace duality. The project contribution is the signal-specific radial energy, explicit admissible calibrations, exact moment or interval-integral certificates and the resulting coefficient improvements. Three-dimensional exponential–polynomial calibrations give elementary integrals. Higher-dimensional certificates also control the Bessel-kernel weight. A sharp capacity statement includes a matching extremal or primal–dual equality; an explicit admissible calibration provides its stated certified bound.

## Joint entropy, exact certification and method ceilings

For a convex density entropy $h$ and an increasing signal multiplier $G$, put

$$
H(s)=sh'(s)-h(s),\qquad R(s)=s(s-1)h'(s).
$$

The construction enforces a positive quadratic margin

$$
R(s)-[\alpha H(s)+G(t)](s-t)
\ge\delta[(s-1)^2+(t-1)^2]
$$

throughout the eventual comparison rectangle. Uniform convexity, signal monotonicity and the joint margin give the translated weighted entropy decay used in the stabilization proof.

Polynomial Lyapunov optimization has established precedents in Goulart–Chernyshenko [9]. Fantuzzi [10] develops polynomial conditions for constrained functional inequalities and parameter optimization. Bernstein positivity certificates appear in Boudaoud–Caruso–Roy [11] and Hamadneh et al. [12]. This project applies these tools to the present density–signal criterion and records rational coefficients with a complete continuous-domain verification.

Floating-point optimization supplies candidate coefficients and calibrations. Exact rational reconstruction, polynomial positivity checks and rigorous integral bounds establish each accepted algebraic record. The analytic argument then connects those accepted obligations to the stated PDE conclusion.

Exact Farkas witnesses also establish method ceilings. For the current one-dimensional square-comparison and joint-entropy recipe, an exact obstruction excludes endpoints $\alpha\ge91/100$ within $\alpha<1$. The certificate covers every convex $C^1$ entropy $h$ and every signal multiplier $G$ with $h(1)=h'(1)=G(1)=0$ and a positive quadratic joint margin on the forced comparison rectangles. Its scope includes arbitrary function families and polynomial degrees. The resulting research direction is sharper reachable regions or additional spatial and nonlocal energy structure.

## Contribution statement

The project develops explicit kernel-compatible coercivity estimates for the logistic Keller–Segel signal, combines them with optimized density–signal entropies, and certifies the resulting coefficient records by exact arithmetic. Radial point-capacity calibrations extend the signal bound to higher dimensions. Exact dual obstructions characterize a boundary of the selected entropy mechanism. This positioning builds on classical weighted inequalities and computational Lyapunov methods while identifying the particular PDE identities, constants and parameter advances supplied here.

## References

1. R. B. Salako and W. Shen, *Global existence and asymptotic behavior of classical solutions to a parabolic–elliptic chemotaxis system with logistic source on $\mathbb R^N$*, J. Differential Equations **262** (2017), 5635–5690. [DOI](https://doi.org/10.1016/j.jde.2017.02.011); [arXiv:1608.02031v3](https://arxiv.org/pdf/1608.02031v3).

2. R. B. Salako and W. Shen, *Parabolic–elliptic chemotaxis model with space–time dependent logistic sources on $\mathbb R^N$. II. Existence, uniqueness, and stability of strictly positive entire solutions*, J. Math. Anal. Appl. **464** (2018), 883–910. [DOI](https://doi.org/10.1016/j.jmaa.2018.04.034); [arXiv:1801.05310v2](https://arxiv.org/html/1801.05310v2).

3. L. Chen, I. Ruau and W. Shen, *Chemotaxis models with signal-dependent sensitivity and a logistic-type source, II: Persistence and stabilization*, 3 April 2026. [arXiv:2604.02599v1](https://arxiv.org/html/2604.02599v1).

4. E. Galakhov, O. Salieva and J. I. Tello, *On a parabolic–elliptic system with chemotaxis and logistic type growth*, J. Differential Equations **261** (2016), 4631–4647. [DOI](https://doi.org/10.1016/j.jde.2016.07.008); [institutional full text](https://blogs.uned.es/edeba/wp-content/uploads/sites/259/2020/12/j-gst1.pdf).

5. J. Burczak and R. Granero-Belinchón, *Boundedness and homogeneous asymptotics for a fractional logistic Keller–Segel equations*. [DOI](https://doi.org/10.3934/dcdss.2020008); [arXiv:1707.04527v1](https://arxiv.org/pdf/1707.04527v1), Theorems 2–3.

6. Q. Li and H. Chen, *Global boundedness and asymptotic stability of the Keller–Segel system with logistic-type source in the whole space*, 11 October 2024. [arXiv:2410.08648v1](https://arxiv.org/html/2410.08648v1). Related published work: *Global boundedness and asymptotic stability of the Keller–Segel system with growth source in the whole space*, NoDEA **32** (2025), [DOI](https://doi.org/10.1007/s00030-025-01134-7).

7. R. B. Salako and W. Shen, *Corrigendum: Global existence and asymptotic behavior of classical solutions to a parabolic–elliptic chemotaxis system with logistic source on $\mathbb R^N$*, J. Differential Equations **376** (2023), 773–775. [DOI](https://doi.org/10.1016/j.jde.2023.09.017); [publisher](https://www.sciencedirect.com/science/article/pii/S0022039623006083).

8. N. Ghoussoub and A. Moradifam, *Bessel pairs and optimal Hardy and Hardy–Rellich inequalities*, Math. Ann. **349** (2011), 1–57. [DOI](https://doi.org/10.1007/s00208-010-0510-x). Theorem numbering and radial identity above refer to [arXiv:0709.1954v1](https://arxiv.org/pdf/0709.1954v1), titled *Bessel potentials and optimal Hardy and Hardy–Rellich inequalities*, Theorem 3.1 and its proof, pp. 15–16.

9. P. Goulart and S. Chernyshenko, *Global Stability Analysis of Fluid Flows using Sum-of-Squares*, Physica D (2012). [DOI](https://doi.org/10.1016/j.physd.2011.12.008); [arXiv:1101.1043](https://arxiv.org/abs/1101.1043).

10. G. Fantuzzi, *Verification of some functional inequalities via polynomial optimization*, 2022. [arXiv:2201.00362](https://arxiv.org/abs/2201.00362).

11. F. Boudaoud, F. Caruso and M.-F. Roy, *Certificates of Positivity in the Bernstein Basis*, Discrete Comput. Geom. **39** (2008), 639–655. [DOI](https://doi.org/10.1007/s00454-007-9042-x).

12. T. Hamadneh, H. Al-Zoubi, H. Alzaareer and R. Wisniewski, *Optimization and Positivity Certificates of Rational Functions using Bernstein Form*, 2019. [arXiv:1906.11037](https://arxiv.org/abs/1906.11037).

## 中文概述

本项目的具体贡献是 logistic Keller–Segel 信号二次型的核匹配强制性估计、径向点容量校准、精确积分证书及稳定性参数推进。联合熵把改进后的信号界转化为指数稳定性；精确对偶证书刻画当前比较与熵机制的闭包边界。加权 Hardy–Rellich 分解、Hilbert 空间对偶、多项式 Lyapunov 优化和 Bernstein 正性证书构成既有方法基础。各项记录分别列明参数范围、算术验证与 PDE 审查状态。
