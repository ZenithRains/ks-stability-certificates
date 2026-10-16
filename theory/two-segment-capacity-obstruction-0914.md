# An explicit static-capacity barrier at alpha 0.914

Consider the normalized one-dimensional logistic Keller–Segel model on
$\mathbb R$, with every $\lambda>0$, global bounded classical solutions,
and positive-infimum $BUC$ initial density. Put $B=(I-\partial_x^2)^{-1}$.
The signal quadratic is the expression defined in the
[preceding capacity proof](two-segment-capacity-obstruction.md).

Set

$$
\alpha_0=\frac{457}{500},\qquad
a_* =\frac{226519301767}{430000000000},\qquad
V_* =\frac{10445253169}{10000000000}.
$$

These constants satisfy $a_*=(1-\alpha_0V_*)/(1-\alpha_0)$.

**Proposition.** There are smooth, bounded, even densities $u\ge a_*$,
with $u<127/100$, for which $v=Bu$ has its global maximum $V_*$ at zero
and

$$
\mathcal Q_\alpha[u,Bu](0)<V_*-\frac9{100000000}
\quad\text{for all }\alpha\in[457/500,1].
$$

The same profile works throughout this coefficient interval. It is
admissible for every density floor at most $a_*$.

## Construction and exact arithmetic

Take $L=431/250$. Let $f$ be even, linear between the three points

$$
(0,1),\qquad (L,2307/5000),\qquad (2L,0),
$$

and zero for $|x|\ge2L$. Its two slopes on the positive half-line are

$$
m_1=-\frac{2693}{8620},\qquad m_2=-\frac{2307}{8620}.
$$

The derivative jumps at $L$ and $2L$ are $j_1=193/4310$ and
$j_2=2307/8620$. Writing $E=e^{-L}$, the distributional resolvent identity
gives

$$
F(s):=Bf(s)=f(s)+m_1e^{-s}
 +\frac{j_1}{2}\left(e^{-|s-L|}+e^{-s-L}\right)
 +\frac{j_2}{2}\left(e^{-|s-2L|}+e^{-s-2L}\right),\qquad s\ge0.
$$

In particular,

$$
D:=F(0)=\frac{5927+386E+2307E^2}{8620}>0.
$$

Set $t=(V_*-a_*)/D$, $u=a_*+tf$ and $v=a_*+tF$.
Then $u\ge a_*$, $v(0)=V_*$, and both fields are even and decreasing
on the positive half-line. The signal therefore has its global maximum
at zero. The density is continuous and the signal is $C^2$.

Define the three weighted moments

$$
U_2=\int_0^\infty e^{-s}u^2\,ds,\quad
U_V=\int_0^\infty e^{-s}uv\,ds,\quad
V_2=\int_0^\infty e^{-s}v^2\,ds.
$$

The [integration-by-parts identity](two-segment-capacity-obstruction.md)
applies because $v'(0)=0$ and gives

$$
\mathcal Q_\alpha(0)
=U_2-\frac\alpha2U_V+\frac{3\alpha}{4}V_2-\frac\alpha4V_*^2.
$$

The rational interval [replay](../verification/continuum-20261016/static-ceiling-0914/README.md)
establishes

$$
V_*-\mathcal Q_{457/500}(0)>\frac9{100000000},\qquad
\frac{d}{d\alpha}\mathcal Q_\alpha(0)<-\frac9{100},\qquad
a_*+t<\frac{127}{100}.
$$

For orientation, the capacity gap is approximately
$9.061314713514\cdot10^{-8}$ and the coefficient slope is approximately
$-0.0912228928141$. Acceptance uses rational interval endpoints.

On each of the three intervals, $F=f+A e^s+C e^{-s}$.
Every weighted moment is a finite elementary integral of $s^d e^{ks}$,
with $d\le2$ and integer $k$. The replay encloses $e^L$ by its positive
Taylor sum through degree 100 and a geometric tail. All subsequent
interval operations round outward on the rational grid $10^{-70}\mathbb Z$.
It evaluates both the displayed moment identity and the original positive
resolvent formula. Both have width below $10^{-45}$ and give the strict
bounds above.

## Smooth profiles and the barrier mechanism

Convolve $f$ with the heat kernel to obtain $f_\varepsilon$, and normalize
by $t_\varepsilon=(V_*-a_*)/(Bf_\varepsilon)(0)$.
Then $u_\varepsilon=a_*+t_\varepsilon f_\varepsilon$ is smooth,
bounded and at least $a_*$, while $Bu_\varepsilon$ retains the same
global maximum $V_*$ at zero. Uniform convergence preserves the strict
gap, negative coefficient slope and upper density bound. Since
$\mathcal Q_\alpha$ is affine in $\alpha$, one sufficiently small
$\varepsilon$ works for every $\alpha\in[457/500,1]$.

Replacing $V_*$ by a nearby signal value in the amplitude normalization
preserves the strict gap on an open interval. Consequently a universal
static signal reaction bound based on a floor at most $a_*$ cannot cross
$V_*$. The [combined method theorem](static-comparison-entropy-ceiling-0914.md)
connects this obstruction to scalar density feedback and the full entropy
criterion.

The trial also gives an explicit large-growth statement. For
$\lambda\ge3000000$, the actual signal equation at its maximum satisfies

$$
v_t(0)=v_{xx}(0)+\lambda(V_*-\mathcal Q_\alpha(0))
>V_*-\frac{127}{100}+3000000\frac9{100000000}
=V_*-1>0.
$$

Thus a static maximum barrier on this admissible-state class also has
an outward state when the signal Laplacian is retained. This describes
the static comparison mechanism; trajectory restrictions supply
additional information.
