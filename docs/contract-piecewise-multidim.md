# Multidimensional piecewise joint entropy with positive potential

Contract ID `ks-joint-entropy-piecewise-multidim-v1`.

## Model and scope

On $\mathbb R^d$, let $B=(I-\Delta)^{-1}$ and consider

$$
u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u),
\qquad v=Bu.
$$

Assume $\lambda>0$, $0<\alpha<1$, a global bounded classical solution, and
$u_0\in BUC(\mathbb R^d)$ with $\inf u_0>0$. The perturbation may lack global
spatial integrability. The analytic claim associated with a witness at
$\alpha$ is that for every $0<\alpha_{\rm actual}\le\alpha$ in its dimension
range there exist $C,\omega>0$ such that

$$
\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}\le Ce^{-\omega t},\qquad t\ge1.
$$

The constants may depend on dimension, parameters and datum. The label
`dimension_bound` is exactly one of `"all"`, `"3"`, `"5"`, `"7"`, `"9"`.
The first label covers every integer $d\ge1$. A numeric string $D$ covers
every integer $1\le d\le D$. Constant extension in the extra coordinates
commutes with $B$ by the heat-kernel representation and preserves the
equations and the required norms.

## Input and resource limits

The coefficient object has exactly these keys: `contract_id`,
`dimension_bound`, `alpha`, `a`, `V`, `M`, `signal_K`,
`radial_calibration`, `potential_coefficient`, `delta`, `h_convexity`,
`modified_G_derivative`, `denominator`, `h_knots`, `h_curvatures`,
`signal_knots`, `modified_G_derivatives`.

The contract ID and dimension labels are strings. Scalar coefficients and
knots are canonical reduced rational strings, except for the common integer
denominator $L$ with $1\le L\le 10^{24}$. The shared parser requires unique
JSON keys, disallows floating-point and nonfinite numbers, limits each JSON
file to 8 MiB and bounds integers, including each rational numerator and
denominator, to 120 decimal digits. Require

$$
0<\alpha<1,\quad 0<a<1<\min(V,M),\quad
\alpha<K<1,\quad c\ge0,\quad \delta,h_0,m_0>0,
$$

where $K=\texttt{signal_K}$, $c=\texttt{potential_coefficient}$,
$h_0=\texttt{h_convexity}$ and $m_0=\texttt{modified_G_derivative}$.

## Signal comparison

The exact signal equation is $v_t=\Delta v+\lambda v-\lambda\mathcal Q_\alpha$,
where

$$
\mathcal Q_\alpha=(1-\alpha)B(u^2)+\frac\alpha2[v^2+B(v^2)]
+\frac\alpha2|\nabla v|^2+\frac{3\alpha}2B|\nabla v|^2+\alpha B|D^2v|^2.
$$

### All dimensions

The field `radial_calibration` must be `null`. The signal bound is
$\mathcal Q_\alpha\ge\kappa_0(\alpha)v^2$, where

$$
\kappa_0(\alpha)=\frac{1+\sqrt{1-\alpha^2}}2.
$$

The exact acceptance tests are $2K-1>0$ and $(2K-1)^2<1-\alpha^2$. These
give $\kappa_0(\alpha)>K$. To see the square identity, set
$\ell=(1+\sqrt{1-\alpha^2}/(1-\alpha))/2$.
Then $(1-\alpha)\ell(\ell-1)=\alpha/2$ and
$\kappa_0=(1-\alpha)\ell+\alpha/2$. Using
$B(uv)=[v^2+B(v^2)]/2+B|\nabla v|^2$ gives

$$
\mathcal Q_\alpha=\kappa_0v^2+(1-\alpha)B[(u-\ell v)^2]
+(2\kappa_0+\alpha/2)B|\nabla v|^2
+\frac\alpha2|\nabla v|^2+\alpha B|D^2v|^2.
$$

### Generalized odd-dimensional radial calibration

For $D\in\{3,5,7,9\}$, `radial_calibration` is an object with exactly
`kind`, `beta`, `g`, `b`. The kind is `"generalized-odd-polynomial"`.
The rational rate satisfies $1/2<\beta\le12$. The arrays `g` and `b`
contain respectively 1 to 17 canonical rational coefficients in ascending
monomial degree for $g_0(r)$ and $b(r)$. Require $g_0(0)=1$.

The mass-one kernel $K_D$ of $B_D$ has radial measure
$w_D(r)=|S^{D-1}|r^{D-1}K_D(r)=rP_D(r)e^{-r}/c_D$. The heat representation
gives $K_3(r)=e^{-r}/(4\pi r)$ and
$K_{D+2}=-(2\pi r)^{-1}K_D'$. The checker verifies the induced polynomial
recurrence against the fixed table:

$$
c_{D+2}=Dc_D,\qquad P_{D+2}=(r+D-2)P_D-rP_D'.
$$

| $D$ | $P_D(r)$ | $c_D$ |
| --- | --- | --- |
| 3 | $1$ | 1 |
| 5 | $1+r$ | 3 |
| 7 | $3+3r+r^2$ | 15 |
| 9 | $15+15r+6r^2+r^3$ | 105 |

It verifies positive coefficients, $\sum_j(P_D)_j(j+1)!=c_D$ and
$(D-2)P_D(0)=c_D$. With $L_D=-1-(D-2)/r+P_D'/P_D$, it checks the elliptic
ODE identity $L_D'+L_D^2+(D-1)L_D/r=1$ as a rational function on $r>0$.
Here $L_D=K_D'/K_D$.

Let $f(r)$ be the rotation average of $v(x+\cdot)$ at radius $r$, so
$f(0)=v(x)$ and $f'(0)=0$. Write $C=\alpha/2$, $A=2-\alpha/2$, and

$$
\mathscr D_D=Ar^2P_D+(D-1)P_D
+(1-\alpha)(D-1)\{(r+D-2)P_D-rP_D'\},
\qquad D_D(r)=\frac{\mathscr D_D(r)}{r^2P_D(r)}.
$$

The checker verifies positive coefficients of $\mathscr D_D$. The identity
$B(u^2)=v(x)^2+2B|\nabla v|^2+B(\Delta v)^2$, Jensen's inequality under
rotations, and the radial Hessian identity give

$$
\mathcal Q_\alpha(x)\ge (1-\alpha/2)v(x)^2+E_D[f],\qquad
E_D[f]=\int_0^\infty w_D\{(f'')^2+D_D(f')^2+Cf^2\}\,dr.
$$

In this reduction the cross term from the radial Laplacian is
$2(1-\alpha)(D-1)\int w_D f''f'/r$. Integration by parts uses
$w_D\sim r/(D-2)$ and $f'=O(r)$ at zero, and bounded derivatives and
exponential decay of the kernel at infinity.

Put $W=rP_D$, $p_0=P_D(0)$, $s_0=\mathscr D_D b$ and
$D_\beta=\partial_r-\beta$. The leading dual density and the other two
weighted dual functions are

$$
p(r)=\frac{W(r)g_0(r)e^{-\beta r}}{p_0}=w_D\mathfrak g,\qquad
w_D\mathfrak s=\frac{W s_0 e^{-\beta r}}{p_0},\qquad
w_D\mathfrak q=\frac{W q_0 e^{-\beta r}}{p_0}.
$$

The checker forms $N=D_\beta(Ws_0)-D_\beta^2(Wg_0)$ and reconstructs
$q_0$ by exact polynomial division $N=Wq_0$ with zero remainder. It
verifies the interior identity

$$D_\beta^2(Wg_0)-D_\beta(Ws_0)+Wq_0=0.$$

At zero, $p(0)=0$, $p'(0)=1$ and $w_D\mathfrak s(0)=0$. At infinity
the weighted dual functions and their derivatives decay exponentially.
Integrating twice for $\mathfrak g$ and once for $\mathfrak s$ gives
$f(0)=\int_0^\infty w_D(\mathfrak g f''+\mathfrak s f'+\mathfrak q f)\,dr$.
Cauchy-Schwarz yields $E_D[f]\ge f(0)^2/J_D$, with

$$
J_D=\frac{c_D}{p_0^2}\int_0^\infty W e^{-(2\beta-1)r}
\left[g_0^2+r^2P_D\mathscr D_D b^2+\frac{2q_0^2}{\alpha}\right]\,dr .
$$

The checker evaluates each monomial moment
$\int_0^\infty r^k e^{-(2\beta-1)r}\,dr=k!/(2\beta-1)^{k+1}$
exactly and requires $J_D>0$ and $K<1-\alpha/2+1/J_D$. These conditions
give $\mathcal Q_\alpha\ge K v^2$.

### The eventual rectangle and smaller parameters

Both branches require three strict rational comparisons:

$$
K>1/V,\qquad K>\frac{\alpha}{1-(1-\alpha)a},\qquad
M>\frac{1-\alpha a}{1-\alpha}.
$$

For $\alpha'=\theta\alpha$ with $0<\theta\le1$,
$\mathcal Q_{\alpha'}=\theta\mathcal Q_\alpha+(1-\theta)B(u^2)$ and
$B(u^2)\ge v^2$. Thus $K<1$ gives the same bound $\mathcal Q_{\alpha'}\ge Kv^2$.
Choose a fixed intermediate signal ceiling

$$
\frac1K<\bar V<\min\!\left\{V,\frac{1-(1-\alpha)a}{\alpha}\right\}.
$$

Logistic comparison in the signal equation gives $v\le\bar V$ after a
finite time. The upper endpoint $[1-(1-\alpha')a]/\alpha'=a+(1-a)/\alpha'$
increases as $\alpha'$ decreases. Therefore the lower scalar carrying
capacity $(1-\alpha'\bar V)/(1-\alpha')$ is strictly greater than $a$.
Indeed, the density equation has drift $-\alpha'\lambda\nabla v$ and
reaction $\lambda u[1-\alpha' v-(1-\alpha')u]$. Boundedness of $v$ and
$\inf u_0>0$ give a positive density floor at every finite starting time.
Scalar comparison then gives $u\ge a$ eventually and positivity of $B$
gives $v\ge a$. Finally the upper carrying capacity
$(1-\alpha'a)/(1-\alpha')=a+(1-a)/(1-\alpha')$ decreases as $\alpha'$
decreases, so it stays strictly below $M$. The resulting eventual rectangle
is $[a,M]\times[a,V]$.

## Entropy, multiplier and exact checks

Let $a=s_0<\cdots<s_J=M$ and $a=r_0<\cdots<r_{K_{\rm seg}}=V$ be the
density and signal knots. Each list contains $1$ and has 3 to 33 entries,
and $JK_{\rm seg}\le1024$. Each consecutive segment has one integer
coefficient row of length 1 to 17. On a density interval $[\ell,u_*]$,
the row $(d_i)$ defines the curvature polynomial

$$
h''(s)=L^{-1}\sum_i d_i L_i\!\left(2\frac{s-\ell}{u_*-\ell}-1\right),
\qquad L_i(1)=1,
$$

where $L_i$ is the Legendre polynomial. The checker integrates from
$h(1)=h'(1)=0$ outward in both directions, checks the continuity of $h,h'$
at every knot and requires $h''(1-)+h''(1+)=2$. This gives
$h\in C^{1,1}([a,M])$ and permits curvature jumps. Each curvature is
checked on its closed segment with the margin $h''\ge h_0>0$.

On the signal intervals, the same Legendre recipe defines $m$ from
`modified_G_derivatives`. The continuous, piecewise-polynomial Lipschitz
multiplier is

$$
G(r)=c\alpha M(r-1)+\int_1^r m(t)\,dt.
$$

The checker verifies continuity and $G(1)=0$, reconstructs
$G'-c\alpha M=m$ on each segment and checks $m\ge m_0>0$ on each closed
segment. Set $H(s)=s h'(s)-h(s)$ and $R(s)=s(s-1)h'(s)$. The joint check is

$$
R(s)-[\alpha H(s)+G(r)](s-r)+c s(s-1)(r-1)
\ge\delta[(s-1)^2+(r-1)^2].
$$

On each of the four segment products adjoining $(1,1)$, use signed endpoint
displacements $Q,Z$ and the two maps

$$
(s-1,r-1)=(Q\rho,Z\rho\tau),\qquad
(s-1,r-1)=(Q\rho\tau,Z\rho),\qquad 0\le \rho,\tau\le1.
$$

The polynomial residual must have order at least two at equilibrium.
After dividing exactly by $\rho^2$, the $\rho=0$ edges still test the
directional quadratic form for the relevant one-sided traces. Every other
segment product maps affinely to a square. The complete check count is
$J+K_{\rm seg}+JK_{\rm seg}+4$, where $K_{\rm seg}$ counts signal segments.
Exact tensor Bernstein subdivision replaces each unresolved box by both
children. All leaves must have nonnegative exact lower bounds. The shared
limits are depth 55 and 10,000 visited nodes per polynomial.

For $\alpha'=\theta\alpha$ set $c'=\theta c$ and $G_{\alpha'}=\theta G$.
Writing $\mathcal J$ for the left side of the joint inequality, the exact
identities are

$$
\mathcal J_{\alpha'}=(1-\theta)R+\theta\mathcal J,\qquad
G_{\alpha'}'-c'\alpha'M=\theta m+\theta(1-\theta)c\alpha M.
$$

Convexity and the equilibrium anchors give $R\ge0$. The joint and signal
derivative margins are at least $\theta\delta$ and $\theta m_0$.

## Analytic bridge for $F=0$

The positive-potential argument uses $F\equiv0$ in the
[dimension-dependent criterion](../theory/dimension-dependent-potential-criterion.md).
With $q=u-1$, $z=v-1=Bq$, and
$\phi_y=e^{-\varepsilon\sqrt{1+|x-y|^2}}$, use

$$\mathcal E_y=\int\phi_y h(u)+\frac c2\int\phi_y qz.$$

The knot level sets may have positive Lebesgue measure in any dimension.
On each density knot level set $\nabla u=0$ almost everywhere, and on each
signal knot level set $\nabla v=0$ almost everywhere. The Sobolev case of
the Ambrosio and Dal Maso chain rule applies to the Lipschitz maps $h'$ and
$G$, with arbitrary derivative values at the knots in the gradient products.
The weak derivatives of the compositions are absolutely continuous and
there is no interface measure. [Ambrosio and Dal Maso, A general chain rule for distributional derivatives](https://www.math.sissa.it/publication/general-chain-rule-distributional-derivatives/index.html).

The uniform lower bound $h_0>0$ provides both the density gradient
dissipation used to absorb commutator errors and quadratic coercivity
$h(u)\ge h_0 q^2/2$. Bounded curvature supplies an upper quadratic
bound. The identity

$$
\int\phi_y qz=\int\phi_y(z^2+|\nabla z|^2)-\tfrac12\int \Delta\phi_y\,z^2
$$

gives nonnegative potential for small $\varepsilon$. Testing the elliptic
equation with $\phi_y z$ bounds $\|z\|_{\phi_y}+\|\nabla z\|_{\phi_y}$ by
$C\|q\|_{\phi_y}$, where $\|f\|_{\phi_y}^2=\int\phi_y|f|^2$. Hence
$\mathcal E_y$ is comparable to $\|q\|_{\phi_y}^2$ uniformly in $y$.

Writing $w=B(\phi_y q)-\phi_y z$, the derivative of the potential is
$c\int(\phi_y z+w/2)q_t$ and

$$
(I-\Delta)w=2\nabla\phi_y\cdot\nabla z+z\Delta\phi_y,\qquad
\|w\|_{\phi_y^{-1}}+\|\nabla w\|_{\phi_y^{-1}}
\le C\varepsilon(\|z\|_{\phi_y}+\|\nabla z\|_{\phi_y}).
$$

The estimate uses the exponential moments of the Bessel kernel and its
first derivative for small $\varepsilon$ and
$|\nabla\phi_y|+|\Delta\phi_y|\le C_d\varepsilon\phi_y$. Integration by
parts in the potential diffusion term gives
$-c\int\phi_y(|\nabla z|^2+(\Delta z)^2)$ up to weight fluxes and the
commutator. For example
$-\tfrac c2\int\nabla w\cdot\nabla u$ is absorbed by Young's inequality
using $h_0\|\nabla u\|_{\phi_y}^2$ and the strict joint and signal margins.
The potential transport term contributes
$c\alpha\lambda\int\phi_y u|\nabla v|^2$, and the reaction term contributes
$-c\lambda\int\phi_y u(u-1)(v-1)$. The test of the elliptic equation by
$\phi_y G(v)$ supplies the dissipation $\lambda\int\phi_y G'(v)|\nabla v|^2$.
Together the two signal gradient terms have coefficient
$G'(v)-c\alpha u\ge G'(v)-c\alpha M\ge m_0$.

After combining the reaction terms with the joint inequality, the remaining
weight and commutator terms are absorbed for small fixed $\varepsilon$
by $h_0\|\nabla u\|_{\phi_y}^2$,
$\lambda m_0\|\nabla v\|_{\phi_y}^2$ and
$\lambda\delta(\|q\|_{\phi_y}^2+\|z\|_{\phi_y}^2)$. Positive-time
regularity and compact cutoffs justify the whole-space integrations. The
resulting exponential decay of $\mathcal E_y$ is uniform in the center.
Uniform positive-time spatial Hölder bounds turn this decay into
$L^\infty$ decay of $u-1$. The integrable Bessel kernel and its first
derivative give the $W^{1,\infty}$ decay of $v-1$.

## Receipts and review

Run `python -m checker_piecewise_multidim [dirs ...] --output report.json`.
The default directory family is `certificates-piecewise-multidim/*`.
The receipt binds the raw coefficient bytes, the six module sources, the
three shared checker sources, and this contract with SHA-256. Every cover
is regenerated internally. If present, `subdivision.json` must agree
with the regenerated data, including JSON types and the order of checks
and leaves. The archived values supply no arithmetic premises.

A passing receipt records `status: algebra-certified` and
`pde_reviewed: false`. The PDE comparison, localization, regularity and
decay argument have a separate review requirement.
