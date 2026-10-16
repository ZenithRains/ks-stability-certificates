# Shifted positive tests for one-dimensional density-floor feedback

Consider the normalized logistic Keller–Segel system on the whole line,

$$
u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),\qquad
v=(I-\partial_x^2)^{-1}u,
$$

with $0<\alpha<1$ and $\lambda>0$. The PDE class consists of global bounded
classical solutions with $u_0\in BUC(\mathbb R)$ and $\inf u_0>0$.
This note proves a pointwise signal estimate from an established positive
density floor. It provides sharper comparison rectangles for subsequent
entropy optimization.

## A positive test with a movable starting point

Fix positive $S,P$ with $S^2>4P$ and

$$
c_1=2-\alpha/2-(S^2+S-2P)\ge0,\qquad
c_0=\alpha/2-[P^2+(1+S)P]\ge0.
$$

Write $K=1-\alpha/2+P(1+S)$ and
$p=(S-\sqrt{S^2-4P})/2$, $q=(S+\sqrt{S^2-4P})/2$.
Thus $0<p<q$, $p+q=S$ and $pq=P$.
The [one-dimensional square identity](../docs/contract-1d.md#global-one-dimensional-square)
gives, with outward half-line profiles $v_\pm(s)=v(x\pm s)$,

$$
\mathcal Q_\alpha(x)\ge K v(x)^2+
\frac12\sum_\pm\int_0^\infty e^{-s}|Lv_\pm(s)|^2\,ds,
\qquad L=D^2+SD+P.
$$

Choose $R>0$ and $A,B\ge0$, with $A+B>0$. Define

$$
f(s)=\begin{cases}
0,&0\le s<R,\\
A(s-R)e^{-(s-R)}+B\bigl(e^{-(s-R)}-e^{-2(s-R)}\bigr),&s\ge R.
\end{cases}
$$

Then $f\ge0$ and its mass is $I=A+B/2>0$. Set

$$
t_1=\frac{2A}{1+S+P},\qquad
t_2=\frac{3B}{4+2S+P},
$$

$$
X=\frac{(q+1)t_1+(q+2)t_2-(A+B)}{q-p},\qquad
Y=\frac{A+B-(p+1)t_1-(p+2)t_2}{q-p}.
$$

The adjoint function is

$$
\psi(s)=\begin{cases}
Xe^{p(s-R)}+Ye^{q(s-R)},&0\le s<R,\\
t_1e^{-(s-R)}+t_2e^{-2(s-R)},&s\ge R.
\end{cases}
$$

It is continuous at $R$, and
$\psi'(R+)-\psi'(R-)=-(A+B)$. Consequently

$$
(D^2-SD+P)\psi=f-f''
$$

holds as a distribution, including the derivative jump. On the right
half-line the smooth forcing is $2Ae^{-(s-R)}+3Be^{-2(s-R)}$;
its Dirac mass at $R$ is $-(A+B)\delta_R$.

Define

$$
C=\psi'(0)-S\psi(0)=-qXe^{-pR}-pYe^{-qR}
$$

and the strictly positive squared norm

$$
\begin{aligned}
N=\int_0^\infty e^s\psi(s)^2\,ds
=e^R\bigg[&\frac{X^2(1-e^{-(1+2p)R})}{1+2p}
+\frac{2XY(1-e^{-(1+S)R})}{1+S}\\
&+\frac{Y^2(1-e^{-(1+2q)R})}{1+2q}
+t_1^2+t_1t_2+\frac{t_2^2}{3}\bigg].
\end{aligned}
$$

For rational $S,P,R,A,B$, these formulas involve algebraic roots and
exponentials of real algebraic arguments. Rational interval evaluation gives certified bounds
$C_-\le C$ and $N\le N_+$ with $N_+>0$.

## Pointwise calibration and the two-half-line cancellation

For any bounded smooth $u\ge a>0$ and $v=(I-D^2)^{-1}u$, integration by
parts gives

$$
\int_0^\infty\psi Lv_\pm
=\int_0^\infty f u(x\pm s)\,ds
+Cv(x)-\psi(0)v_\pm'(0).
$$

The derivative terms cancel after adding the two outward half-lines.
Applying Cauchy–Schwarz in their direct sum therefore gives

$$
\boxed{\quad
\mathcal Q_\alpha(x)\ge
Kv(x)^2+\frac{[aI+C v(x)]_+^2}{N}
\ge Kv(x)^2+\frac{[aI+C_-v(x)]_+^2}{N_+}.
\quad}
$$

Here $[z]_+=\max\{z,0\}$. The formula holds at every spatial point.
The integration by parts includes the jump at $R$ through the distributional
adjoint equation. Boundedness of the profiles and exponential decay of
$f,\psi$ justify the endpoint terms at infinity.

## Strict scalar feedback and smaller coefficients

Write

$$
F_a(z)=Kz^2+\frac{[aI+C_-z]_+^2}{N_+}.
$$

This is a convex differentiable function. If $V>1$ satisfies

$$
F_a(V)>V,\qquad F_a'(V)>1,
$$

then $F_a(z)-z>0$ for every $z\ge V$. The signal equation
$v_t=v_{xx}+\lambda(v-\mathcal Q_\alpha)$ and scalar comparison
give eventual $v\le V$ with the strict slack needed for feedback.
The expanded density equation then gives every strict new floor

$$
a_{\rm out}<\frac{1-\alpha V}{1-\alpha}.
$$

The raw square supplies the initial floor when $\alpha<K<1$ and

$$
K>\frac{\alpha}{1-(1-\alpha)a_0}.
$$

Iteration raises the density floor. The terminal upper-density comparison
accepts every $M>[1-\alpha a]/(1-\alpha)$.

The calibration also satisfies the compatibility condition

$$
(1-K)N_+\ge[I+C_-]_+^2.
$$

Indeed, applying the adjoint identity to the constant profile gives
$I+C=P\int_0^\infty\psi$. Weighted Cauchy–Schwarz yields
$[I+C]_+^2\le P^2N$, and $1-K=P^2+c_0\ge P^2$.
The conservative bounds $C_-\le C$ and $N_+\ge N$ retain the inequality.
The replay checks it explicitly as an additional consistency condition.

Since $v\ge a$ and $I>0$, the calibration gain is at most $(1-K)v^2$.
For a fixed endpoint $\alpha_0$ and $0<\alpha\le\alpha_0$, set
$\theta=\alpha/\alpha_0$. The identity
$\mathcal Q_\alpha=\theta\mathcal Q_{\alpha_0}+(1-\theta)B(u^2)$,
together with $B(u^2)\ge v^2$, preserves the same pointwise bound $F_a(v)$.
The density lower comparison improves as $\alpha$ decreases, and its upper
comparison also preserves the endpoint rectangle. Thus a strict chain at
$\alpha_0$ supplies its stated rectangle throughout $0<\alpha\le\alpha_0$.

## Why the shifted shape tracks a contact boundary

For the sharp real square, equality in the positive gain requires equality
in both the floor test and Cauchy–Schwarz. The first condition forces
$u=a$ wherever $f>0$, hence on the tail $s>R$. The second forces
$Lv$ to be proportional to $e^s\psi$. On $s<R$, this produces the four
exponential modes

$$
e^{-ps},\quad e^{-qs},\quad e^{(1+p)s},\quad e^{(1+q)s}.
$$

On the tail, the floor equation $v-v''=a$ and boundedness give
$v=a+d e^{-(s-R)}$. The unknown $R$ is a candidate free boundary between a
density above its floor and a density touching its floor. Matching these
profiles provides a finite system for testing sharpness of the calibration.
Equality also requires interior $u\ge a$, the interface conditions,
$v'(x)=0$ at the tested point to saturate the discarded gradient term,
and a common nonnegative proportionality factor in the two half-line
Cauchy–Schwarz equalities.
The exact lower bounds proved above hold for every admissible $R,A,B$;
solving and certifying the free-boundary matching system is the additional
step that would identify the exact constrained capacity.

## Verification scope

The [fixed rational tests and receipts](../verification/continuum-20261016/shifted-floor/README.md)
give the following eventual comparison rectangles:

| Endpoint $\alpha_0$ | Density floor $a$ | Signal ceiling $V$ | Density ceiling $M$ |
| --- | --- | --- | --- |
| $913/1000$ | $534356721/1000000000$ | $2610928161/2500000000$ | $29432891599/5000000000$ |
| $183/200$ | $207603377/400000000$ | $10446822749/10000000000$ | $30888663247/5000000000$ |

Each record has seven strict stages and ten rejection controls. The interval
widths are below $3\cdot10^{-47}$ for $C$ and $5\cdot10^{-45}$ for $N$;
every signal margin exceeds $10^{-9}$ and every density margin exceeds
$10^{-8}$. The stored rational receipts specify the exact bounds.

At $\alpha_0=183/200$, the new floor exceeds the smallest-density point of
the [historical zero-dual support](positive-potential-0915-obstruction.md) by
$46189871/170000000000>0$. Its signal ceiling is below that support's
maximum signal by $252413/10000000000>0$. The
[exact support audit](../verification/continuum-20261016/shifted-floor/shifted-0915-scope-comparison.json)
identifies both excluded positive-weight states. The entropy optimum on
this new rectangle is a separate optimization problem.

The accompanying interval replay certifies fixed rational shifted tests and
strict comparison chains. Its arithmetic certificate concerns the signal
comparison. Coefficient stabilization records continue to use their own
entropy certificate and accepted mathematical contract. The classical
adjoint, Hilbert-space and obstacle precedents are recorded in
[floor-piecewise-literature.md](../docs/floor-piecewise-literature.md).
The [independent AI review](../verification/continuum-20261016/reviews/shifted-floor-independent-review.md)
checks the analytic identities and interval replay. External independent
mathematical review has status `pending`.
