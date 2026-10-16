# Finite lifetime at the parameter endpoint and for nearby initial data

This extends `research_note.md` using the separate, parameterized verifier
`validate_lifetime_parameters.py`. The original alpha=0.9 verifier is frozen.

## Exact conclusion already accepted by the parameter verifier

Let lambda=100, with period pi and normalized spatial averages, and set

    u_ref(x)=7/10+(133/200)cos(2x),  r=10^(-16).

For every alpha in [1-10^(-16),1], and every smooth initial datum satisfying

    0<u0<=2,   ||u0-u_ref||_2<=r,

the full classical periodic PDE solution satisfies

    E(1/20)<E(0)/2,
    E'(t)<0 for 1/40<=t<=3/100,
    A'(t)<0 for 3/200<=t<=3/100.

Here E=< (u-1)^2 >/2 and A=2<u cos(2x)>. This is a finite-time statement;
the inclusion of alpha=1 asserts a finite-time result at that endpoint.

Reproduction:

    python validate_lifetime_parameters.py --alpha 1 \
      --initial-radius 1/10000000000000000 \
      --parameter-radius 1/10000000000000000

The exact certificate is
`lifetime_parameters_1_r1_10000000000000000_a1_10000000000000000.json`.
The approximate endpoint energy is 0.0678001215; the certified full-solution
L2 distance from the approximate path at t=1/20 is at most 0.000221850.
The interval and energy assertions are checked by exact rational inequalities.

The same program also accepts alpha=99/100 and alpha=999/1000, with initial
L2 radius 10^(-16) and parameter radius zero. Rounded-up endpoint energy
bounds from these exact certificates are:

| alpha | rigorous upper bound for E(1/20) |
| --- | --- |
| 99/100 | 0.066464 |
| 999/1000 | 0.068035 |
| every alpha in [1-10^(-16),1] | 0.068376 |

The reference initial energy is 0.15555625. All three families have E'(t)<-2.6
on [1/40,3/100], and A'(t)<-4.9 on [3/200,3/100], using physical time t.

## An actual open family of initially increasing energies

Consider instead the H1 ball

    ||u0-u_ref||_(H1,normalized)<10^(-16),

with smooth real data. On the circle of length pi,

    ||f||_infty <= sqrt(sum_n 1/(1+4n^2)) ||f||_H1
               <= sqrt(2) ||f||_H1 < 2||f||_H1.

Indeed sum_(n>=1)1/n^2<=2 gives the displayed bound. Thus every datum in
this ball is strictly positive and below 2, and belongs to the L2 class above.

The reference state's D_alpha(u_ref)=dE/dtau is affine and increasing in
alpha, with D_(9/10)(u_ref)=349699/20000000. At time zero the difference
of polynomial parts of D is bounded in absolute value by 28||u0-u_ref||_2
using |u0|,|u_ref|<=2 and ||(u_ref)_xx||_infty<3. The gradient part has
the additional lower-error term -epsilon||(u0-u_ref)_x||_2^2. Consequently

    D_alpha(u0)>=349699/20000000-28r-r^2/100>1/100

for every alpha in the certified parameter interval. Hence E'(0)>1 for every
smooth datum in this H1 ball. The same trajectory family has E'<0 in the
certified later interval and E(1/20)<E(0)/2.

Thus the certified effect persists on an open set of H1 initial data. The
very small radius is a transparent consequence of a deliberately coarse
global error bound; no optimal basin radius is claimed.

## Three changes to the frozen proof

### 1. A uniform finite-time upper bound

For alpha<=1, the expanded PDE at a spatial maximum implies M_tau<=M.
Since u0<=2 and tau<=5,

    u<=2 exp(5)<=2(20/19)^100<512.

The latter bound follows from exp(1/20)<(1-1/20)^(-1), and its final inequality
is verified rationally in the code. Thus the same M=512 applies uniformly
as alpha tends to 1. Positivity and this finite-time bound supply classical
continuation on the full time interval required by the certificate.

### 2. Parameter errors treated as a PDE forcing term

The path p is built at alpha0. If |alpha-alpha0|<=delta, then

    F_alpha(p)-F_alpha0(p)=-(alpha-alpha0) d_x[p d_x(Kp)].

If P and P1 are the path's Fourier coefficient bounds, then

    ||d_x[p d_x(Kp)]||_2 <= P1 P/2+2P^2 =: S.

This uses ||d_x Kp||_2<=P/2 and (Kp)_xx=Kp-p. Therefore the residual bound
is enlarged by delta S at each step. The full PDE error estimate uses the
upper end of the allowed alpha interval in L=1+P+alpha P1/2.

The approximate energy derivative is enlarged by delta(P+1)S, because
|<(p-1)[F_alpha(p)-F_alpha0(p)]>|<=delta(P+1)S. The fundamental cosine
derivative is enlarged by 2delta S. The transfer constant C uses the lower
alpha endpoint for 1-alpha/2 and the upper endpoint for alpha/2. These choices
give uniform upper bounds throughout the parameter interval.

### 3. Initial-data errors treated in the same scalar recurrence

The error recurrence starts from the path's exact initial rounding error plus
r. It therefore controls every actual datum in the stated L2 neighborhood,
rather than just the reference trigonometric polynomial.

The reference energy E_ref=24889/160000 satisfies sqrt(2E_ref)<1. For
||u0-u_ref||_2<=r,

    E(u0)>=E_ref-r.

The code checks E(p(5))+energy_error<(E_ref-r)/2. This proves the claimed
factor-one-half reduction relative to each actual initial datum's own energy.

## Scope

This interval does not extend the general-data coefficient record and does
not give a universal residence-time bound. It proves that a particularly
strong static quadratic obstruction has a finite lifetime for an explicit
positive family, uniformly for coefficients arbitrarily close to 1 and at 1.
The next general problem remains to replace this trajectory-dependent
residual certificate by estimates applying to arbitrary large-data trajectories.
