# A smooth signal peak that grows and accelerates

Reconstructed and checked: 2026-10-26. The candidate was obtained during
the unfinished 2026-10-16 research round. This note and its replay are the
current reconstruction, with current dates and independently checked claims.

## Statement

Consider on the real line the complete normalized equation, in reaction
time tau=lambda t,

\[
 u_\tau=\varepsilon u_{xx}-\alpha(uv_x)_x+u(1-u),
 \qquad v-v_{xx}=u,\qquad \varepsilon=\lambda^{-1}.
\]

There is one family of smooth even initial densities, with the common bounds

\[
 a<u_0(x)<1.901,\qquad
 a=\frac{226519301767}{430000000000}>0.526,
\]

such that, for every alpha in [457/500,1] and every lambda>=3000, the
corresponding actual PDE solution has an initial signal maximum at x=0
and satisfies

\[
 v_\tau(0,0)>10^{-4},\qquad v_{\tau\tau}(0,0)>19/1000.       \tag{1}
\]

The same initial profile can be used simultaneously for all these
parameters. Both strict signs persist for a positive time interval for
each fixed profile and parameter pair. The signal maximum remains at
the origin on a sufficiently short such interval.

Thus positive upper and lower density bounds do not force a growing
signal maximum to decelerate immediately. This is an initial and local
dynamical counterexample. It imposes no long-time nonconvergence claim.

## 1. The fixed polygon and its smooth family

Let f be even, linear between the following points on the positive axis,
and zero beyond the last point:

\[
 (0,1),\qquad (1/4,2/5),\qquad (5/2,0).
\]

Let B=(I-partial_xx)^(-1), with convolution kernel exp(-|x|)/2, and set

\[
 V=1001/1000,\qquad
 \rho=\frac{V-a}{Bf(0)},\qquad
 u=a+\rho f,\quad v=Bu.
\]

The exact normalizing denominator is

\[
 Bf(0)=-\frac75+\frac{20}{9}e^{-1/4}
                    +\frac8{45}e^{-5/2}>0.
\]

The replay verifies

\[
 u(0)=1.900273250486455\ldots<1.901,
 \qquad v(0)=1.001.
\]

For sigma>0 define the smooth profiles

\[
 u_\sigma=e^{\sigma\partial_{xx}}u,
 \qquad v_\sigma=Bu_\sigma=e^{\sigma\partial_{xx}}v.
\]

Heat convolution preserves the floor, the density ceiling, evenness and
monotonicity on the positive half-line. The signal is strictly decreasing
there, so its unique global maximum is at zero. In particular
u_sigma(0)>v_sigma(0) and v_sigma,xx(0)<0.

The second distributional derivative of the polygon is

\[
 u_{xx}=\rho\left[-\frac{24}{5}\delta_0
 +\frac{20}{9}(\delta_{-1/4}+\delta_{1/4})
 +\frac8{45}(\delta_{-5/2}+\delta_{5/2})\right].             \tag{2}
\]

Its positive weights sum to 24 rho/5, exactly cancelling the negative
central weight. Since a centered Gaussian is strictly largest at zero,
(2) gives u_sigma,xx(0)<0 for every sigma>0. This sign will control the
apparently singular second-order diffusion term.

## 2. Exact full-PDE first-jet identities

For an even smooth state, write all following evaluations of B at x=0:

\[
 Q=B(u^2)-\frac\alpha2B(uv)+\frac{3\alpha}{4}B(v^2)
                  -\frac\alpha4v(0)^2,
 \qquad R=v(0)-Q.
\]

The exact signal equation gives its actual velocity

\[
 H:=v_\tau(0)=R+\varepsilon[v(0)-u(0)].                  \tag{3}
\]

For any even variation F of u, let G=BF. The directional derivative of
R is

\[
 DR[u]F=G(0)-2B(uF)+\frac\alpha2B(Fv+uG)
       -\frac{3\alpha}{2}B(vG)+\frac\alpha2v(0)G(0).     \tag{4}
\]

Define the inviscid velocity and the two first-jet quantities

\[
 F_\alpha=-\alpha(uv_x)_x+u(1-u),\qquad
 P=DR[u]F_\alpha,\qquad D=DR[u]u_{xx}.
\]

Then along the full PDE, R_tau=P+epsilon D. At an even center,

\[
 F_\alpha(0)=u(0)\{1-(1-\alpha)u(0)-\alpha v(0)\}.
\]

Differentiating (3), including both diffusion contributions, gives

\[
 H_\tau=P+\varepsilon[D+R-F_\alpha(0)]
          +\varepsilon^2[v(0)-u(0)-u_{xx}(0)].           \tag{5}
\]

Formula (5) is used only for smooth states. The polygon supplies the
limits of R, P and D; its pointwise second derivative is never substituted
into (5).

For the polygon, D is computed from its measure (2). Since
B u_xx=v-u, every occurrence of G in (4) is an ordinary bounded function.
The terms B(u u_xx) and B(v u_xx) are finite weighted sums over the five
atoms in (2), using the continuous values of u and v at those atoms.

## 3. Rational interval certificate

The replay uses only Python integers and rational intervals rounded
outward to the grid 10^(-70). The exponential exp(-1/4) is enclosed by
inverting the positive Taylor lower and remainder upper bounds for
exp(1/4). The piecewise exponential-polynomial expressions are integrated
exactly with interval coefficients. No floating-point value is used in
acceptance.

Here are displayed approximations to the enclosed quantities:

| alpha | R | P | D |
| --- | ---: | ---: | ---: |
| 0.914 | 0.000465070301 | 0.045720872484 | 5.729329317423 |
| 0.95 | 0.004801426805 | 0.034924758432 | 5.699316718308 |
| 0.99 | 0.009619600699 | 0.023177730264 | 5.665969385958 |
| 1 | 0.010824144172 | 0.020281870279 | 5.657632552870 |

The profile is fixed as alpha changes. Consequently R and D are affine
in alpha, and P is quadratic. The degree-two Bernstein coefficients of
P on the entire alpha interval [457/500,1] are enclosed near

\[
 0.045720872484,
 \quad0.032698896742,
 \quad0.020281870279.
\]

Every coefficient is strictly larger than 1/50. Endpoint checks of the
two affine quantities and this Bernstein certificate prove, uniformly,

\[
 R>46/100000,\qquad P>1/50,\qquad D>28/5.                \tag{6}
\]

The replay also checks the resolvent identity G-G_xx=F_alpha on every
piece, evenness at zero, continuity of G and G_x at every knot, and the
overlap of G(0) with the independently evaluated gap R.

## 4. Transfer to smooth states and all lambda>=3000

As sigma decreases to zero, u_sigma converges uniformly to u; its first
derivative converges almost everywhere and remains uniformly bounded.
The signal and its first derivative converge uniformly. Thus F_alpha
converges in all the weighted integrals in (4), and so does BF_alpha.
This proves convergence of P. Convergence of R follows directly from
its bounded integral formula.

For D, the measures u_sigma,xx dx are heat convolutions of the fixed
finite measure (2). Their total variations are uniformly bounded, and
they converge weakly to (2). Multiplying them by u_sigma or v_sigma
preserves the limit, because these functions converge uniformly to the
continuous functions u and v. The weight exp(-|x|)/2 is continuous and
bounded. The remaining terms in D involve only bounded functions and B.
Therefore D also converges to the certified value.

These limits are uniform in alpha: R and D have only two polynomial
coefficients in alpha, and P has only three. The strict margins in (6)
give one sigma_*>0 such that every 0<sigma<sigma_* retains (6) for the
entire parameter interval. Reducing sigma_* also ensures v_sigma(0)>1.
This choice of sigma_* is independent of lambda.

For each such smoothed profile,

\[
 v(0)-u(0)>-1,\qquad u_{xx}(0)<0,\qquad
 F_\alpha(0)\le u(0)[1-v(0)]<0.
\]

Here u(0)>=v(0)>1 and alpha<=1 were used in the last inequality. From
(3), for epsilon<=1/3000,

\[
 H>\frac{46}{100000}-\frac1{3000}>\frac1{10000}.
\]

In (5) the coefficient D+R-F_alpha(0) is positive, and the last bracket
is larger than -1. Hence

\[
 H_\tau>\frac1{50}-\frac1{3000^2}>\frac{19}{1000}.
\]

This proves (1) for actual smooth full-PDE states, uniformly over the
stated parameter range.

The smooth positive initial data generate a classical local solution.
Evenness persists by uniqueness. Strict concavity of v near the origin
and a strict height gap away from a small neighborhood of zero persist
for sufficiently short time. Thus the spatial maximum remains at zero,
and the two strict derivative signs persist by time continuity. The
length of this interval is not estimated here and need not be uniform
in sigma or lambda.

## Consequence for the research strategy

The preceding capacity example had a negative initial derivative of R.
The present sharper central peak has a positive derivative, even with
a common floor above 0.526 and a ceiling below 1.901. These two actual
spatial families show that the initial direction of motion depends on
shape. A general bad-state lifetime argument must control the changing
spatial profile or a time-integrated budget. Initial negativity of the
gap derivative cannot be assumed throughout the bounded state class.

## Reproduction and review scope

Run `python verify_accelerating_peak.py` in this directory. It writes
`accelerating-peak-certificate.json` and certifies (6), the density
ceiling and the final rational bounds in (1). The smooth transfer and
short-time maximum statements have their separate analytic proof above.
An explicit numerical value of sigma_* is not part of this certificate.

The arithmetic primitives are preserved from the project's earlier
capacity verifier, with their source recorded in `interval_arithmetic.py`.
The first-jet calculation is reconstructed from the reviewed round-9
formula and independently checked against its resolvent identities.
