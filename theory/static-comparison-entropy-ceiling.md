# A parameter ceiling for static comparison followed by convex entropy

Consider the one-dimensional normalized logistic Keller–Segel system on
$\mathbb R$,

$$
u_t=u_{xx}-\alpha\lambda(uv_x)_x+\lambda u(1-u),\qquad
v=(I-\partial_x^2)^{-1}u,
$$

where $0<\alpha<1$ and $\lambda>0$. The PDE research class consists of global
bounded classical solutions with positive-infimum $BUC$ initial density.
This theorem determines an upper bound for a specified proof mechanism:
raw square comparison, arbitrary static density-floor capacity feedback, and
then the complete convex-entropy joint inequality on the resulting rectangle.

Set

$$
\alpha_0=\frac{183}{200},\qquad
a_* =\frac{88322936933}{170000000000},\qquad
V_* =\frac{10446322749}{10000000000}.
$$

**Theorem.** For every $\alpha\in[\alpha_0,1)$, the mechanism defined below
cannot produce a positive joint entropy margin. This conclusion permits any
number of comparison stages, exact optimal floor capacities, and arbitrary
convex density entropies and admissible signal multipliers.

## The comparison mechanism

The raw square starts with a universal bound
$\mathcal Q_\alpha\ge K_\alpha v^2$, where $K_\alpha$ is at most the sharp
raw coefficient $\kappa(\alpha)$. It yields an eventual signal ceiling above
$1/K_\alpha$. A positive initial density floor $a_0$ satisfies

$$
a_0<\frac{K_\alpha-\alpha}{K_\alpha(1-\alpha)}.
$$

The trivial floor zero can also be used. The displayed condition is the
[existing raw comparison rule](shifted-floor-calibration.md), equivalently
$K_\alpha>\alpha/[1-(1-\alpha)a_0]$.

At each subsequent stage, an established density floor $\ell$ is used to
choose an arbitrary universal pointwise lower bound

$$
F_\ell(z)\le\mathcal Q_\alpha[u,Bu](0)
\quad\text{whenever }u\ge\ell,\quad (Bu)(0)=z.
$$

The inequality may be required only at global signal maxima; the trial used
below satisfies that additional condition. The scalar signal argument drops
$v_{xx}\le0$ at a maximum and uses $v_t\le\lambda(v-F_\ell(v))$. To lower the
current ceiling to $V$, it requires $F_\ell(z)>z$ throughout the intervening
signal range. The usual sufficient condition $F_\ell(z)>z$ for all $z\ge V$
is included. Scalar density comparison then gives a strict new floor

$$
\ell_{\rm new}<D_\alpha(V):=\frac{1-\alpha V}{1-\alpha}.
$$

The standard final density ceiling satisfies

$$
M>U_\alpha(a):=\frac{1-\alpha a}{1-\alpha},
$$

where $a$ is the terminal established floor. The joint entropy is sought on
$[a,M]\times[a,V]$. The stage information consists of the current floor and
signal value; spatial curvature and additional relations between the fields
have separate proof mechanisms.

## 1. Every raw initial floor lies below the obstruction

The [sharp raw square](density-floor-capacity-barrier.md) has

$$
\kappa(\alpha)=1-P^2,\qquad
P^2+(1+S)P=\alpha/2,\qquad 0<S<1,\quad P>0.
$$

For $\alpha\ge\alpha_0$, one has $P>207/1000$. Indeed, the alternative would
imply

$$
\frac\alpha2=P^2+(1+S)P<P^2+2P
\le\left(\frac{207}{1000}\right)^2+\frac{414}{1000}
=\frac{456849}{1000000}<\frac{183}{400}.
$$

Consequently

$$
K_\alpha\le\kappa(\alpha)<\overline K:=\frac{957151}{1000000}.
$$

For $0<K<1$, the expression $(K-\alpha)/[K(1-\alpha)]$ increases with $K$
and decreases with $\alpha$. Therefore every positive raw initial floor obeys

$$
a_0<\frac{\overline K-\alpha_0}{\overline K(1-\alpha_0)}
=\frac{138200}{266747}<a_*,
$$

with exact separation

$$
a_*-\frac{138200}{266747}
=\frac{3875203415703}{2667470000000000}>0.
$$

If $K_\alpha\le\alpha$, the raw rule supplies no positive initial floor;
starting with the trivial floor zero preserves the same bound. The initial
raw signal ceiling is above $V_*$, since

$$
\frac1{\overline K}-V_*
=\frac{1291734471901}{9571510000000000}>0.
$$

## 2. Static floor feedback cannot cross the obstructing pair

The [two-segment trial](two-segment-capacity-obstruction.md) gives smooth
bounded fields with $u\ge a_*$, global signal maximum $v(0)=V_*$, and

$$
\mathcal Q_\alpha(0)<V_*-\frac1{40000}
\qquad(\alpha_0\le\alpha<1).
$$

The same fields are admissible for every lower floor $\ell\le a_*$. Hence
any allowed universal lower bound satisfies

$$
F_\ell(V_*)<V_*.
$$

The strict obstruction also persists in an open interval of signal values.
Fix one sufficiently smoothed trial shape $f_\varepsilon$ from that note and
replace its amplitude by

$$
t_\varepsilon(z)=\frac{z-a_*}{(Bf_\varepsilon)(0)}.
$$

For $z$ near $V_*$, the resulting density remains at least $a_*$ and has
global signal maximum $z$ at zero. Its signal quadratic is continuous in
$(z,\alpha)$. The strict gap at $z=V_*$ is uniform over the compact interval
$\alpha\in[\alpha_0,1]$, so a common open neighborhood of $V_*$ satisfies
$\mathcal Q_\alpha(0)<z$. Thus the crossing obstruction applies with either
open or closed endpoints in the intervening scalar range and requires no
continuity assumption on $F_\ell$.

Starting from a ceiling above $V_*$, the scalar signal reaction criterion
therefore yields only ceilings $V>V_*$. For $V>1$, the carrying floor
$D_\alpha(V)$ is decreasing in both $V$ and $\alpha$. Since

$$
D_{\alpha_0}(V_*)=a_*,
$$

every next floor satisfies

$$
\ell_{\rm new}<D_\alpha(V)<D_\alpha(V_*)\le a_*.
$$

Induction proves that all finite-stage floors are below $a_*$ and all
signal ceilings remain above $V_*$. Limits of such chains obey the weak
bounds $a\le a_*$ and $V\ge V_*$, which suffice for support containment.

## 3. Every generated rectangle contains the same zero dual

The [fixed 197-state continuum certificate](shifted-global-contact-obstruction.md)
has positive rational weights and support contained in

$$
s\in\left[a_*,\frac{185903287963}{160000000000}\right],\qquad
r\in\left[\frac{38395789091}{40000000000},V_*\right].
$$

The lower signal support endpoint is strictly above $a_*$. Moreover,
$U_\alpha(a)$ decreases with $a$ and increases with $\alpha$ when $a<1$.
Thus the final density ceiling satisfies

$$
M>U_\alpha(a)\ge U_{\alpha_0}(a_*)
=\frac{17836902541261}{2890000000000}
>\frac{185903287963}{160000000000}.
$$

Every rectangle produced by the mechanism contains the full certificate
support and the equilibrium. The same support containment holds for limits
of these rectangles.

At $\alpha_0$, the certificate's density and signal curvature kernels are
nonpositive, and its potential kernel is zero. Its joint quadratic mass is
one. It therefore excludes a positive uniform joint margin for the entire
convex-entropy function class on every such rectangle.

## 4. The entropy obstruction persists for larger coefficients

For completeness, write the joint expression as

$$
J_\alpha[h,G,c](s,r)
=s(s-1)h'(s)
-[\alpha(sh'(s)-h(s))+G(r)](s-r)
+cs(s-1)(r-1).
$$

The regular coefficient class has convex $C^1$ density entropy $h$ with
$h(1)=h'(1)=0$, an anchored signal multiplier $G(1)=0$, $c\ge0$, and
$G'(r)-c\alpha r\ge0$.

Suppose a witness at $\alpha_1\ge\alpha_0$ has
$J_{\alpha_1}\ge\delta[(s-1)^2+(r-1)^2]$ with $\delta>0$. Set

$$
\theta=\frac{\alpha_0}{\alpha_1},\qquad
h_0=h_1,\qquad G_0=\theta G_1,\qquad c_0=\theta c_1.
$$

Then

$$
J_{\alpha_0}[h_0,G_0,c_0]
=\theta J_{\alpha_1}[h_1,G_1,c_1]
 +(1-\theta)s(s-1)h_1'(s)
\ge\theta\delta[(s-1)^2+(r-1)^2],
$$

because convexity and anchoring give $(s-1)h_1'(s)\ge0$. The gradient
constraint also persists:

$$
G_0'-c_0\alpha_0r
=\theta(G_1'-c_1\alpha_1r)
 +\theta c_1(\alpha_1-\alpha_0)r\ge0.
$$

The transformed witness contradicts the zero dual at $\alpha_0$. This proves
the theorem for the regular and absolutely continuous classes. The
[regularization no-gap theorem](continuum-regularization-gap.md) equates their
normalized optima with that of the completed BV class on each fixed positive
rectangle. A positive completed-BV optimum would therefore yield a positive
regular margin and the same contradiction. The argument is independent of
polynomial degree, partition size, or the number and form of floor calibrations.

## 5. Positive-potential local branches also fail global closure

The same generated rectangles exclude every weakly feasible convex $C^1$
entropy with $c>0$. Indeed, descent from $\alpha_1$ to $\alpha_0$ preserves
$J\ge0$ and keeps $c_0=\theta c_1>0$. The 197-state dual and its
[strict interior kernel signs](shifted-global-contact-obstruction.md) then
force $h=0$ throughout $[a_*,185903287963/160000000000]$. This conclusion uses
only the certificate support and the absence of atoms in $d(h')$.

At the two density states $s=3/4$ and $s=9/8$, with $r=99/100$, the flat
entropy reduces the joint inequality to incompatible bounds:

$$
\frac{G(99/100)}{c_0}\ge-\frac1{128},\qquad
\frac{G(99/100)}{c_0}\le-\frac1{96}.
$$

All three coordinates lie inside every generated rectangle. Thus any local
contact branch carrying a positive potential coefficient has a global
closure obstruction throughout this comparison mechanism.

## 6. An outward static maximum for large growth

The smooth two-segment trials can simultaneously satisfy

$$
u(0)<\frac{63}{50},\qquad v(0)=V_*,\qquad
\mathcal Q_\alpha(0)<V_*-\frac1{40000}
$$

for all $\alpha\in[\alpha_0,1]$. At their global signal maximum, the exact
elliptic and signal identities give

$$
v_{xx}(0)=V_*-u(0)>V_*-\frac{63}{50},\qquad
v_t(0)=v_{xx}(0)+\lambda(V_*-\mathcal Q_\alpha(0)).
$$

Consequently, for every $\lambda\ge9000$,

$$
v_t(0)>V_*-\frac{63}{50}+\frac{9000}{40000}
=\frac{96322749}{10000000000}>0.
$$

Thus the tested static state points outward at the signal maximum even when
the bare Laplacian is retained. The amplitude variation used in Section 2
preserves this strict sign in a neighborhood of $V_*$. This observation
concerns pointwise static barriers on the class of admissible density fields;
trajectory restrictions introduce additional information.

The theorem bounds the specified static-comparison and convex-entropy
pipeline. Methods using trajectory information and additional joint spatial
constraints provide concrete directions for further analysis. The exact arithmetic and independent AI review are recorded
in the [replay package](../verification/continuum-20261016/static-capacity/README.md).
External independent mathematical review of the PDE framework remains pending.
