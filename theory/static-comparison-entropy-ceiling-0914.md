# A static-comparison and convex-entropy ceiling at 457/500

Consider the normalized logistic Keller–Segel system on the whole line,

$$
u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),\qquad
v=(I-\partial_x^2)^{-1}u,
$$

with $0<\alpha<1$ and $\lambda>0$. The PDE class consists of global bounded classical solutions with positive-infimum $BUC$ initial density.

Set

$$
\alpha_0=\frac{457}{500},\qquad
a_* =\frac{226519301767}{430000000000},\qquad
V_* =\frac{10445253169}{10000000000}.
$$

They satisfy $a_*=(1-\alpha_0V_*)/(1-\alpha_0)$ exactly. Their decimal values are $a_*=0.526789073876744\ldots$ and $V_*=1.0445253169$.

**Theorem.** For every $\alpha\in[457/500,1)$, raw-square initialization followed by arbitrary static density-floor capacity feedback and the complete convex-entropy joint criterion produces no positive joint margin. This conclusion permits any number of feedback stages, exact optimal floor capacities, and arbitrary admissible convex density entropies and signal multipliers. Every positive-potential local contact construction also has a weak global closure obstruction within this mechanism.

The mechanism is defined in [the static-comparison theorem](static-comparison-entropy-ceiling.md): a universal signal reaction estimate based on the current density floor and signal value gives a signal ceiling; scalar density comparison gives the next floor and the final density ceiling. Its rules are

$$
\ell_{\rm new}<D_\alpha(V):=\frac{1-\alpha V}{1-\alpha},\qquad
M>U_\alpha(a):=\frac{1-\alpha a}{1-\alpha}.
$$

The following fixed rational data lower the upper bound for this mechanism from $183/200$ to $457/500$.

## 1. A strict capacity obstruction

Put $L=431/250$ and $w=2307/5000$. Let $f$ be the even continuous piecewise linear function with values $1,w,0$ at distances $0,L,2L$, and zero for distances at least $2L$. Write $E=e^{-L}$ and

$$
D=(Bf)(0)=1+\frac{w-1}{L}+\frac{1-2w}{L}E+\frac{w}{L}E^2,
\qquad B=(I-\partial_x^2)^{-1}.
$$

Define

$$
u_*=a_*+\frac{V_*-a_*}{D}f,\qquad v_*=Bu_*.
$$

The density is bounded, uniformly continuous and at least $a_*$. Both $f$ and the resolvent kernel are even and nonincreasing on the positive half-line, so $v_*$ has global maximum $V_*$ at zero.

The [exact interval capacity certificate](../verification/continuum-20261016/static-ceiling-0914/capacity-receipt.json) gives

$$
\mathcal Q_{\alpha_0}[u_*,v_*](0)<V_*-\frac9{10^8},
\qquad
\frac{d}{d\alpha}\mathcal Q_\alpha[u_*,v_*](0)<-\frac{114}{1250}.
$$

Here $\mathcal Q_\alpha$ is the signal quadratic in the [two-segment calculation at this endpoint](two-segment-capacity-obstruction-0914.md). The derivative is taken with this profile fixed. The same strict capacity gap holds throughout $\alpha\in[\alpha_0,1]$.

The replay integrates the actual signal quadratic using rational interval arithmetic. It checks the elementary expression

$$
\mathcal Q_\alpha(0)=U_2-\frac\alpha2U_V+\frac{3\alpha}{4}V_2-\frac\alpha4V_*^2,
$$

where $U_2=B(u_*^2)(0)$, $U_V=B(u_*v_*)(0)$ and $V_2=B(v_*^2)(0)$. The profile, integral identities and heat-smoothing argument follow the two-segment construction with the displayed new rational knot parameters. Smoothing and rescaling preserve the floor, signal maximum and strict inequalities. Varying the amplitude gives a uniform open interval of signal values around $V_*$ on which the capacity remains strictly below the signal value.

## 2. Every feedback chain stays outside the obstructing pair

For the sharp raw square, write $\kappa(\alpha)=1-P^2$ with

$$
P^2+(1+S)P=\alpha/2,\qquad P>0,\quad 0<S<1.
$$

For $\alpha\ge\alpha_0$, one has $P>207/1000$, because

$$
\left(\frac{207}{1000}\right)^2+\frac{414}{1000}
=\frac{456849}{1000000}<\frac{457}{1000}=\frac{\alpha_0}{2}.
$$

Thus every available raw coefficient obeys

$$
K_\alpha\le\kappa(\alpha)<\overline K:=\frac{957151}{1000000}.
$$

The raw comparison floor and ceiling satisfy

$$
a_0<\frac{\overline K-\alpha_0}{\overline K(1-\alpha_0)}
=\frac{21575500}{41157493}<a_*,\qquad
\frac1{\overline K}>V_*.
$$

The trivial initial floor zero obeys the same bound. At every established floor $\ell\le a_*$, the smooth trial in Section 1 is admissible. Therefore every universal pointwise floor-capacity lower bound $F_\ell$ obeys $F_\ell(V_*)<V_*$. The scalar signal reaction comparison cannot cross its open neighborhood of strict obstruction. Every next signal ceiling remains above $V_*$, and then

$$
\ell_{\rm new}<D_\alpha(V)<D_\alpha(V_*)\le D_{\alpha_0}(V_*)=a_*.
$$

Induction gives $a<a_*$ and $V>V_*$ after every finite number of stages. Limits retain $a\le a_*$ and $V\ge V_*$. This argument allows arbitrary static capacities and arbitrary choices of feedback parameters.

## 3. An exact 269-state zero dual lies in every generated rectangle

The [fixed rational certificate](../verification/continuum-20261016/static-ceiling-0914/dual.json) has 269 strictly positive weights. Its support lies in

$$
s\in\left[a_*,\frac{299}{256}\right],\qquad
r\in\left[\frac{6157}{6400},V_*\right].
$$

The exact scalar checks give

$$
\frac{6157}{6400}>a_*,\qquad
U_{\alpha_0}(a_*)>\frac{299}{256}.
$$

Monotonicity of $U_\alpha(a)$ therefore puts this support inside every generated comparison rectangle and every limiting rectangle.

Let $W_i=(s_i-1)^2+(r_i-1)^2$ and let $w_i$ be the artifact's normalized `D_weight`. Then $y_i=w_i/W_i>0$ and $\sum_i y_iW_i=1$. The exact hinge identity gives

$$
\sum_i y_iJ_{\alpha_0}(s_i,r_i)
=\int A(t)\,d h'(t)
 +\int B(t)\,d\bigl(G(t)-c\alpha_0t^2/2\bigr)+cC.
$$

The frozen rational replays establish $A\le0$, $B\le0$ and $C=0$ over the full curvature intervals, including all one-sided traces. A positive margin $J_{\alpha_0}\ge\delta W$ would force the left side to be positive and the right side to be nonpositive. This excludes positive margins for the regular, absolutely continuous and completed BV classes at $\alpha_0$.

For $\alpha_1\ge\alpha_0$, use $\theta=\alpha_0/\alpha_1$ and transform $(h_1,G_1,c_1)$ to $(h_1,\theta G_1,\theta c_1)$. The coefficient-descent identity is

$$
J_{\alpha_0}=\theta J_{\alpha_1}+(1-\theta)s(s-1)h_1'(s).
$$

Convexity makes the last term nonnegative, and the modified signal derivative remains nonnegative. A positive margin at $\alpha_1$ would yield one at $\alpha_0$. The regularization no-gap theorem gives the same conclusion for the completed BV optimum. This proves the full coefficient range in the theorem.

## 4. Positive-potential contact branches have no weak global closure

The certificate's density kernel is strictly negative at the midpoint of each of its 245 internal affine intervals, and nonpositive at every endpoint. Hence its zero set inside $[a_*,299/256]$ is finite.

Suppose a globally feasible convex $C^1$ entropy satisfies $J_{\alpha_0}\ge0$. Complementarity confines its nonnegative curvature measure to the zero set of $A$. Since $h'$ is continuous, that measure has no atoms. Thus

$$
h=0\quad\hbox{on }[a_*,299/256].
$$

For $c>0$, evaluating the joint condition at density states $3/4$ and $9/8$, both with signal $99/100$, would give

$$
\frac{G(99/100)}c\ge-\frac1{128},\qquad
\frac{G(99/100)}c\le-\frac1{96}.
$$

These bounds are incompatible. Consequently every weakly feasible global $C^1$ entropy has $c=0$. Coefficient descent preserves weak feasibility and a positive value of $c$, so the same closure obstruction holds for all $\alpha\in[\alpha_0,1)$ and all rectangles generated by this mechanism.

The [exact verification package](../verification/continuum-20261016/static-ceiling-0914/README.md) contains the fixed dual, both frozen replay receipts, the strict-kernel check and the capacity trial. These are mathematical statements about the specified static-comparison and entropy mechanism. External independent mathematical review of the PDE framework remains pending.
