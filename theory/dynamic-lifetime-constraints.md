# Time scales, residence bounds, and the hypotheses a dynamic certificate needs

Date: 2026-10-16. Research note for round 9. The identities and deductions below are analytic results; they do not establish global stabilization for arbitrary data. They concern the normalized equation

$$
u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u),
\qquad v=(I-\Delta)^{-1}u,
$$

with $0<\alpha\le1$, $\lambda>0$. The endpoint $\alpha=1$ appears only in the identities and conditional local estimates below. Periodic statements use a smooth positive classical solution on an arbitrary flat torus, and normalized spatial averages $\langle\cdot\rangle$. Statements about spatially constant solutions also apply on $\mathbb R^d$.

## 1. Three questions which require different definitions

* A static reaction obstruction at a signal maximum is $v-\mathcal Q_\alpha>0$. The actual signal velocity also contains $\Delta v=v-u$.
* An energy obstruction is a state with $E'(u)>0$ for a specified functional. It need not have a growing signal maximum.
* A consecutive residence time measures one interval contained in a specified bad set. Its total occupation time also counts later returns.

An abstract positive combination of density–signal pairs in an entropy dual is not automatically a spatial state or a PDE trajectory. The two-segment capacity example, in contrast, is an actual admissible spatial profile.

## 2. Low initial density enforces a logarithmic entry delay

For every $\alpha$, the constant solution with $u(0)=\varepsilon\in(0,1)$ is

$$
u(t)=v(t)=\frac{1}{1+(\varepsilon^{-1}-1)e^{-\lambda t}}.
$$

For $0<\delta<1$ and $\varepsilon<1-\delta$, its first entry into $u\ge1-\delta$ occurs at

$$
T_{\delta}(\varepsilon)=\lambda^{-1}
\log\frac{(1-\delta)(1-\varepsilon)}{\delta\varepsilon}.
$$

Consequently an entry time uniform over all strictly positive infima does not exist, even with fixed $\alpha,\lambda$. A parameter-independent time also fails when $\lambda\downarrow0$ with fixed $\varepsilon,\delta$.

This is an entry obstruction, **not** an example of a capacity- or energy-bad state that persists for that long: the constant solution's usual quadratic and reverse-KL errors decrease throughout.

### Necessary singularity of a uniform finite-step energy

Suppose a state functional restricts to an error $e(c)>0$ on constant states $0<c<1$, and suppose

$$
e(u(T;c))\le\theta e(c),\qquad 0<\theta<1,
$$

holds for every such constant state, with fixed $T>0$. Fix $b\in(0,1)$ and put

$$
c_n=\frac{1}{1+(b^{-1}-1)e^{n\lambda T}},
\qquad r=\frac{\log(1/\theta)}{\lambda T}>0.
$$

Iteration of the claimed inequality gives the necessary condition

$$
e(c_n)\ge\theta^{-n}e(b)
=e(b)\left(\frac{c_n^{-1}-1}{b^{-1}-1}\right)^r.
$$

Thus a uniform contraction on the entire positive state class requires at least power growth along this sequence as $c\downarrow0$. Every error bounded near zero, including an energy with a uniform upper comparison by $(c-1)^2$, fails this test. So does the reverse-KL error $c-1-\log c$, whose growth on $c_n$ is only linear in $n$.

Power-singular energies are compatible with this obstruction. For example

$$
e(c)=\frac{(c-1)^2}{c},\qquad
\frac{d}{dt}e(c(t))=-\lambda(1+c)e(c)\le-\lambda e(c).
$$

The initial energy then records the low-density delay through its divergence. Therefore the obstruction does not exclude all coercive Lyapunov functionals or contraction estimates whose constants depend on a prescribed positive lower bound.

## 3. Large period and alpha approaching one do not close the local L2 gap

Write $q=u-1$, $z=Bq$, $B=(I-\Delta)^{-1}$. The exact equation is

$$
q_t=(\Delta-\lambda(1-\alpha)-\alpha\lambda B)q
-\lambda q^2-\alpha\lambda\nabla\cdot(q\nabla z).
$$

At squared frequency $s\ge0$, the linear decay rate is

$$
r(s)=s+\lambda(1-\alpha)+\frac{\alpha\lambda}{1+s}.
$$

Minimizing over the entire half-line gives the lower bound, uniform over the torus and its periods,

$$
\gamma(\alpha,\lambda)=
\begin{cases}
\lambda,&\alpha\lambda\le1,\\
\lambda(1-\alpha)+2\sqrt{\alpha\lambda}-1,&\alpha\lambda>1.
\end{cases}
$$

The derivative is $r'(s)=1-\alpha\lambda/(1+s)^2$; this proves the formula. Restricting to a frequency lattice can only increase the minimum. In particular,

$$
\gamma(1,\lambda)=
\begin{cases}\lambda,&\lambda\le1,\\2\sqrt\lambda-1,&\lambda>1,
\end{cases}
\quad >0.
$$

For the full nonlinear PDE, integration by parts gives

$$
\begin{aligned}
\frac12\frac d{dt}\langle q^2\rangle={}&
-\langle|\nabla q|^2\rangle
-\lambda(1-\alpha)\langle q^2\rangle
-\alpha\lambda\langle qBq\rangle\\
&-\lambda(1-\alpha/2)\langle q^3\rangle
-\frac{\alpha\lambda}{2}\langle q^2Bq\rangle.
\end{aligned}
$$

Indeed the nonlinear taxis term is
$\alpha\lambda\langle q\nabla q\cdot\nabla z\rangle
=-(\alpha\lambda/2)\langle q^2(z-q)\rangle$.
The positive Markov resolvent satisfies $\|Bq\|_\infty\le\|q\|_\infty$. Hence on every time interval on which $\|q\|_\infty\le\varepsilon$, the quadratic error $E=\tfrac12\langle q^2\rangle$ satisfies

$$
E'\le-2[\gamma(\alpha,\lambda)-\lambda\varepsilon]E.
$$

No state in the strict tube $\|u-1\|_\infty<\gamma/\lambda$ has positive derivative of this quadratic error. This is a conditional local estimate; the estimate itself does not show that the tube is invariant or that arbitrary data enter it. It is an L2 estimate and does not infer an L-infinity semigroup norm from the Fourier spectrum.

## 4. A rigorous escape budget for a persistent signal obstruction

Assume throughout an interval $[0,T]$ that $0<u\le M$, with a constant $M$, and write $V(t)=\max_x v(t,x)$. Suppose at every time there is a maximizing point satisfying

$$
v-\mathcal Q_\alpha\ge g>0.
$$

The exact signal equation and elliptic relation give, almost everywhere,

$$
V'\ge V-M+\lambda g.
$$

This follows directly on a compact torus by differentiation at a maximum; the same conclusion applies on the line when the maximum is attained and the usual maximum-envelope differentiation is valid. If $V_0>M-\lambda g$, then comparison and $V\le M$ give

$$
T\le\log\frac{\lambda g}{V_0-M+\lambda g}.
$$

This bounds residence in the **joint class** consisting of the density ceiling and a fixed reaction-gap margin. The trajectory can leave that class by changing its shape, losing the gap, or exceeding the density ceiling. No conclusion about its subsequent behavior follows from this budget alone.

For the existing two-segment example use $M=1.27$, $V_0=1.0445253169$, $\lambda=3000000$, and the certified common lower gap

$$
g_\alpha=9\cdot10^{-8}+0.09(\alpha-0.914).
$$

The resulting conditional bounds are:

| alpha | Original-time bound | Fast-time bound lambda T |
|---|---:|---:|
| 0.914 | 1.802364013 | 5407092.038 |
| 0.95 | 0.000023196609 | 69.589826 |
| 0.99 | 0.000010987961 | 32.963883 |
| 1 | 0.000009710300 | 29.130899 |

The large value at 0.914 reflects the tiny certified reaction gap. These are comparison bounds for a hypothetical continued stay in the same class, not computed first-exit times of the example. The certified profile at alpha 1 is an initial state calculation; no alpha 1 global existence assertion is used.

## 5. The mean supplies an exact trajectory constraint and a consecutive-residence bound

Set

$$
m=\langle u\rangle,\qquad
\sigma^2=\langle(u-m)^2\rangle,\qquad
R=\frac{\sigma^2}{m}-(1-m).
$$

Integration of the full PDE, including taxis, gives exactly

$$
m'=\lambda[m(1-m)-\sigma^2],\qquad
(\log m)'=-\lambda R.
$$

If $m\ge a>0$ on an interval and $R\ge\eta>0$ throughout, that interval has length at most

$$
\frac{\log(m(0)/a)}{\lambda\eta}.
$$

For example, the common-growth Fourier datum from milestone 08 has
$m=7/10$, $\sigma^2=(133/200)^2/2$, so
$R=127/8000$ and $m'=-889/800$ when $\lambda=100$.
The displayed bound applies while a fixed positive margin on $R$ is retained; its initial value alone does not establish such persistence.

For any time interval the stronger exact signed occupation identity is

$$
\int_0^T R(t)\,dt
=\frac{\log m(0)-\log m(T)}{\lambda}.
$$

Under fixed bounds $a\le m\le M$, every long-time average of $R$ is zero. Thus a limiting trajectory occupation measure must satisfy this extra stationarity constraint. A dual certificate made only from static density–signal pairs need not satisfy it.

For the bad-time set $A=\{t:R(t)\ge\eta\}$, one has

$$
\eta |A\cap[0,T]|
\le\frac{\log(M/a)}{\lambda}+\int_0^T R_-(t)\,dt.
$$

The last term records episodes of mean recovery. A finite total bad-time theorem therefore needs to control this recovery term or charge it to another decreasing quantity. A consecutive escape estimate by itself does not control repeated returns.

## 6. Consequences for the next proof target

1. A proposed uniform contraction must state its dependence on the initial lower bound, or use an energy that records low-density delay with an adequate singularity.
2. A quantitative bad set needs a specified margin and a specified observable. The static gap alone is not the complete PDE velocity.
3. A single-episode exit proof needs a return-cost estimate before it yields finite total occupation.
4. The actual trajectory supplies moment stationarity constraints absent from a purely static dual. Adding the mean identity is exact, but its signed character is essential.
5. At fixed growth rate, the alpha-to-one problem is global entry into a stable neighborhood; neither increasing the period nor alpha approaching one forces the local L2 gap to vanish.

## Reproduction and review

The [verification package](../verification/dynamics-20261016/README.md) records the exact checks. The reviewed original is retained as [`lifetime-obstructions.md`](../verification/dynamics-20261016/constraints-review/lifetime-obstructions.md). This theory page renders the same mathematics and adds navigation. See the [AI mathematical review](../docs/reviews/dynamic-time-scales-20261016.md). External independent PDE review remains pending.
