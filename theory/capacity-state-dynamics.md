# Dynamics of the explicit static-capacity obstruction

The explicit capacity obstruction at alpha 0.914 initially moves toward the
boundary of the bad-state region under the true Keller–Segel vector field.
The same first-derivative sign holds for the entire interval
`0.914 <= alpha <= 1`. Near the zero-gap boundary this yields a genuine local
finite-exit theorem. Direct evolution of a smoothed periodic version gives
finite exits through alpha 1.

## Model and quantities

Work on the line in dimension one. Set

$$
 \tau=\lambda t,\qquad \varepsilon=\lambda^{-1},\qquad
 u_\tau=\varepsilon u_{xx}-\alpha(uv_x)_x+u(1-u),\quad
 v=Bu,\quad B=(I-\partial_x^2)^{-1}.
$$

The analytic local statements use smooth bounded even initial densities with
a positive infimum. They concern one explicit family of initial states.
Alpha 1 is included in the algebraic and numerical investigations as an
endpoint of the parameter interval.

For even states define

$$
 R[u]=v(0)-\mathcal Q_\alpha[u,v](0),\qquad
 H[u]=R[u]+\varepsilon\bigl(v(0)-u(0)\bigr).
$$

Here Q is the exact signal quadratic from the two-segment capacity proof.
Along an even classical trajectory,

$$
 H[u(\tau)]=v_\tau(\tau,0).
$$

Thus R measures outward motion predicted by the reaction part of the
signal equation. H measures the actual initial growth of the central signal
peak. These have distinct exit times when diffusion is present.

## Exact derivative identities

At an even state put `f = u_tau` and `g = Bf`. Weighted integrals below are
resolvent values at zero. The identity

$$
 Q=B(u^2)(0)-\frac\alpha2 B(uv)(0)
       +\frac{3\alpha}{4}B(v^2)(0)-\frac\alpha4v(0)^2
$$

gives

$$
 \boxed{\begin{aligned}
 R_\tau={}&g(0)-2B(uf)(0)
    +\frac\alpha2B(fv+ug)(0)\\
    &-\frac{3\alpha}{2}B(vg)(0)
    +\frac\alpha2v(0)g(0).
 \end{aligned}}
$$

For the large-growth vector field set

$$
 f_0=u-u^2-\alpha(uv_x)_x,\qquad g_0=Bf_0.
$$

The diffusion direction is `f_D=u_xx`, `g_D=v-u`. Hence

$$
 R_\tau=P(\alpha)+\varepsilon D(\alpha),
$$

where P is quadratic and D is affine in alpha when the initial profile is
held fixed. For a piecewise affine density, the diffusion term is evaluated
distributionally: if the density has derivative jumps `j_k` at `x_k`, then

$$
 B(uu_{xx})(0)=\tfrac12\sum_k e^{-|x_k|}u(x_k)j_k.
$$

The analogous identity holds with `u(x_k)` replaced by `v(x_k)`.
Normalized heat smoothing converges to these derivative values. In
particular, `B(u_sigma (u_sigma)_{xx})(0)` has the stated limit: integrate by
parts, use uniform convergence of the densities and local L2 convergence
of their bounded first derivatives. The exponentially weighted tails are
uniformly integrable.

The replay computes `g_0` as a piecewise polynomial-exponential expression.
It verifies `(1-d_x^2)g_0=f_0`, continuity of `g_0,g_0'`, the even boundary
condition, and the independent identity `g_0(0)=R`.

## The fixed 0.914 capacity profile

Use the exact profile from the [0.914 capacity obstruction](two-segment-capacity-obstruction-0914.md):

$$
 a=\frac{226519301767}{430000000000},\qquad
 V=\frac{10445253169}{10000000000},\qquad L=\frac{431}{250}.
$$

The even shape has values `1, 2307/5000, 0` at `0,L,2L`, and is zero beyond
`2L`. Its amplitude is chosen so that `v(0)=V`. The state is kept fixed
while alpha varies. The characteristic relation between a and V is imposed
at alpha 0.914.

At alpha 0.914, the exact rational interval calculation gives

$$
\begin{aligned}
 R(0)&=9.061314713514\ldots\times10^{-8},\\
 P(0.914)&=-0.00198864851643617\ldots,\\
 D(0.914)&=0.217752230295579\ldots,\\
 v(0)-u(0)&=-0.217593991364177\ldots.
\end{aligned}
$$

Consequently, at `lambda=3000000`, the polygon's limiting initial jet has

$$
 H(0)=1.8081816680414\ldots\times10^{-8}>0,
 \qquad R_\tau(0)<-0.0019885.
$$

For the whole coefficient interval put `z=alpha-0.914`. The coefficients
of the exact quadratic have the following displayed decimal values:

$$
 P(\alpha)=-0.00198864851643617
            -0.129231095620417\,z
            +0.0471539082827044\,z^2.
$$

Acceptance uses the full rational interval coefficients. Its degree-two
Bernstein coefficients on `[0.914,1]` are enclosed around

$$
 (-0.0019886485164,\;-0.0075455856281,\;-0.0127537724341).
$$

All three are negative. P is strictly decreasing on this interval, and
`D(alpha)<0.218`. The replay therefore establishes uniformly

$$
 \boxed{R_\tau(0)<-0.0019885
 \quad(0.914\le\alpha\le1,\ \lambda\ge3000000)}
$$

for the polygon's limiting jet. A sufficiently small common heat smoothing
preserves a slightly weaker strict bound, for example `R_tau(0)<-0.00198`.
Compactness of the alpha interval and `0 <= epsilon <= 1/3000000` makes the
smoothing choice uniform over the displayed parameters.

### The cancellation has a specific direction

At alpha 0.914, applying the variation of R separately to the logistic and
chemotactic vector fields gives

| Direction | Contribution to `v_tau(0)` | Contribution to `R_tau(0)` |
|---|---:|---:|
| Logistic reaction `u-u^2` | -0.0833776334189 | +0.0809671320228 |
| Chemotaxis `-alpha(uv_x)_x` | +0.0833777240321 | -0.0829557805393 |
| Sum | +0.0000000906131 | -0.0019886485164 |

The true vector field creates the initial outward signal motion by a very
close cancellation. The subsequent decrease of R uses the spatial
redistribution produced by chemotaxis. A reaction-only explanation would
predict the opposite initial direction for R.

The density peak has `u_tau(0)=-0.0798144058623...` in the large-growth
limit. On the flat exterior `|x|>=2L`, the initial reaction-transport
velocity is at least `0.2039161486921...`. This exterior bound describes
the polygon's flat set. Heat smoothing changes where the density infimum
is attained, so the value is not asserted as the initial derivative of the
smoothed profile's global infimum.

## A strict local finite-exit statement

This section fixes `alpha=0.914`. The R statement takes `lambda>=3000000`;
the H statement fixes the smoothing scale first and then takes lambda
sufficiently large.

A negative initial derivative alone specifies an initial direction. A
finite-exit theorem additionally needs a neighborhood where that derivative
keeps its sign. The following local construction supplies such a
neighborhood.

Keep the floor and shape fixed and vary the prescribed peak `W`. For the
polygon, its reaction gap is a quadratic

$$
 R(W)=W-a^2-A(W-a)-C(W-a)^2,
$$

where the fixed shape determines C and

$$
 A=a\left(2-\alpha+\alpha\frac{B^2f(0)}{Bf(0)}\right).
$$

The `B^2f` term is essential: the background-shape cross term retains
the nonlocal signal averaging. The exact replay establishes

$$
 R_W(V)=-0.995826704748\ldots,
$$

and a unique zero `W_c` in

$$
 V+9\times10^{-8}<W_c<V+10^{-7}.
$$

Interval evaluation throughout this W interval gives

$$
 P(0.914,W)<-0.0019865,
 \qquad P+\varepsilon D<-0.00198
 \quad(0\le\varepsilon\le1/3000000).
$$

Now fix a sufficiently small positive heat smoothing parameter sigma and
normalize the amplitude by `B(T_sigma f)(0)`. The smoothed function `R(W)`
has a nearby simple zero and the negative derivative along the PDE persists.
For every fixed admissible lambda, there are a time `T_0>0`, a parameter
neighborhood of the simple zero, and a number `delta>0` such that all initial
profiles in that neighborhood with `0<R(0)<delta` obey

$$
 R_\tau\le-10^{-3}\quad\text{up to the first exit},\qquad
 \tau_{\rm exit}\le1000R(0).
$$

To prove this, use local classical solvability and continuous dependence of
the smooth one-parameter family to keep the derivative below `-10^{-3}` on
a common short interval. Choose delta smaller than `10^{-3}T_0`. Integration
then forces a crossing before `1000R(0)`. The proof gives an existence
neighborhood; it supplies no explicit numerical value of delta or T_0.

The same construction applies to the actual growth functional H after
fixing sigma and then taking lambda sufficiently large. At a smooth state,

$$
 H_\tau=P+\varepsilon\{D+g_0(0)-f_0(0)\}
       +\varepsilon^2\{v(0)-u(0)-u_{xx}(0)\}.
$$

All coefficients are finite for fixed sigma. At the nearby root of H, its
time derivative is negative for sufficiently small epsilon. The implicit
function theorem and the same continuity argument give constants
`delta_H,T_H>0` for which

$$
 0<H(0)<\delta_H\quad\Longrightarrow\quad
 \tau_{\rm stop}\le1000H(0).
$$

The central point remains the global signal maximum on a common sufficiently
short interval: the initial peak is strictly concave locally, there is a
positive height separation outside a small central interval, and the
classical flow is continuous in the uniform C2 norm. Thus this last exit is
an actual stopping time for upward motion of the signal maximum.

This theorem concerns initial states in a neighborhood of the zero-gap
boundary. The exact jet of the fixed original profile gives a first-order
reaction-gap time scale

$$
 R(0)/[-P(0.914)]\simeq4.55652\times10^{-5},
$$

which is recorded as a first-order estimate. Determining a certified hitting
time for that fixed profile requires a quantitative remainder estimate or
a validated trajectory enclosure.

## Direct PDE exploration

The numerical experiment solves the periodic PDE in tau with period 40,
`lambda=3000000`, and normalized heat smoothing `sigma=10^-4`. It uses exact
Fourier coefficients for the periodic polygon before smoothing, a spectral
resolvent, flux dealiasing and DOP853 time integration. The smoothing
parameter is a heat time, so its length scale is of order `sqrt(sigma)`.

| alpha | First exit of `R>0` | First exit of actual growth `H>0` |
|---:|---:|---:|
| 0.914 | 0.00007947637 | 0.00004350165 |
| 0.95 | 0.40906686 | 0.40905994 |
| 0.99 | 0.58071460 | 0.58070949 |
| 1 | 0.61324613 | 0.61324125 |

Times in the table are tau times; physical times are divided by lambda.
The maximum signal remained at the origin at every recorded sample.
At alpha 0.99, the peak rises by approximately `0.00201573` before turning
downward. At alpha 1 the corresponding rise is approximately `0.00238573`.

For alpha 0.99, doubling the spatial grid from 4096 to 8192 changes the
actual-growth exit time by `5.4e-9`. Doubling the period to 80 at the same
spatial resolution gives the same exit time to the displayed digits.
For alpha 0.914, grids of 8192 and 16384 agree on the exit time to about
`2e-15` in these floating-point runs.

The normalized heat smoothing changes the alpha 0.914 initial gap from
`9.06131e-8` to approximately `1.58323e-7`; its corresponding H is approximately
`8.66457e-8`. The quoted small exit times therefore belong to this explicitly
specified smoothed periodic profile. Period and resolution convergence are
numerical checks; the exact whole-line claims are the jet identities and
local transversality statements above.

## Consequence for the next method

For this obstruction family, increasing alpha toward 1 strengthens the
negative initial derivative of the bad-state functional. The direct
trajectories exhibit bounded normalized exit times throughout the sampled
coefficient range. This supplies a concrete candidate for a dynamic
certificate: pair a signal value with its reaction gap or actual growth,
and prove a negative derivative of the growth functional near an outward
boundary.

The next global question is to characterize the reachable states for which
such a sign holds, or to identify the additional observables needed when it
fails. The calculations here certify one local family rather than a
uniform inequality for every bounded positive state.

## Verification and review

The [replay package](../verification/dynamics-20261016/capacity/README.md) separates exact arithmetic from numerical trajectories. The [independent AI review](../docs/reviews/capacity-state-dynamics-20261016.md) checks the first variations, smoothing limit, parameter polynomial, corrected peak branch and local exit proof. The reviewed source is preserved byte-for-byte in the replay package as `research_note.md`; this page changes mathematical delimiters and adds navigation. External independent PDE review remains pending.
