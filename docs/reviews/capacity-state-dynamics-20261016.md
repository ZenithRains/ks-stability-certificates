# Independent AI review of the capacity-state dynamics

Date: 2026-10-16. The equation is the one-dimensional whole-line normalized
Keller–Segel equation, with tau=lambda t and epsilon=1/lambda. The reviewed
initial family is the archived alpha=0.914 two-segment capacity profile and
its normalized heat smoothings. Analytic trajectories use smooth bounded
even positive densities. The numerical experiments use separately specified
periodic smoothings.

## Decision and scope

The following results pass mathematical and arithmetic review:

1. The exact first derivative of R=v(0)-Q(0) at the fixed polygon, interpreted
   as the limit of the derivatives at normalized heat-smoothed states.
2. Uniform negativity of that first derivative for alpha in [0.914,1] and
   lambda>=3,000,000, with R_tau<-0.0019885 in the polygon limit and a
   slightly weaker common strict bound after sufficiently small smoothing.
3. At fixed alpha=0.914, a simple zero of R in the specified signal-peak
   interval and a strictly negative PDE derivative at that boundary.
4. For each sufficiently small fixed smoothing, a local finite-exit theorem
   for nearby states with small R>0. For the actual growth H=v_tau(0), the
   corresponding statement holds after fixing smoothing and then taking
   lambda sufficiently large.

These are first-derivative and local-boundary results. The fixed original
profile's ratio R(0)/(-R_tau(0)) is an initial time scale, not a certified
hitting time. The periodic trajectory exit times in the note have numerical
status and are not promoted by this review to rigorous whole-line times.
This is an independent AI review, separate from external PDE review.

## Reviewed hashes

| File | SHA-256 |
| --- | --- |
| initial_derivatives.py | cb70b42161d95d38e4df58932a172e547200280e5befb64fd7899346f8612795 |
| interval_signs.py | 75b3d500361ccdf7b336cddb245be1b4f3a5665c03ae2c50c94e89203ecd8bcd |
| capacity-state-dynamics.md | 54b750180777318bd6ad03037c4dbf128647edc929c2a7a0633a4917a1a2064a |

Both arithmetic programs were independently replayed. The regenerated
exact interval receipt agrees with the author's receipt. The code uses
only rational intervals and the archived exponential bounds for acceptance.

## Independent derivation of the differentiated functional

For an even state, v_x(0)=0. The exact one-dimensional identity is

    Q(0)=B(u^2)(0)-(alpha/2)B(uv)(0)
          +(3alpha/4)B(v^2)(0)-(alpha/4)v(0)^2.

The full spatial version includes +(alpha/2)v_x^2; its variation at the
origin vanishes along even variations. If f=u_tau and g=Bf, differentiation
therefore gives precisely

    R_tau=g(0)-2B(uf)(0)+(alpha/2)B(fv+ug)(0)
           -(3alpha/2)B(vg)(0)+(alpha/2)v(0)g(0).

For f0=u-u^2-alpha(uv_x)_x, the independently checked resolvent formula is

    Bf0(x)=(1/2)[exp(-x) integral_0^x exp(y)f0(y)dy
                 +exp(x) integral_x^infinity exp(-y)f0(y)dy
                 +exp(-x) integral_0^infinity exp(-y)f0(y)dy], x>=0.

This matches the piecewise polynomial-exponential construction used by the
code. It also explains its symmetry, continuity, and resolvent checks.

For diffusion, fD=u_xx and gD=v-u. Substitution into the same first variation
gives the code's expression. For the piecewise affine density, u_xx is the
finite signed sum of its derivative jumps. Multiplication by continuous u
or v and convolution with exp(-|x|)/2 gives the displayed jump formulas.
Under heat smoothing, u_sigma converges uniformly and its first derivatives
converge locally in L2 with uniform bounds. Integration by parts consequently
justifies the nonlinear distributional limit B(u_sigma u_sigma,xx)(0).
The exponentially weighted tails are controlled uniformly.

## Uniform parameter interval and the peak-direction correction

Holding the profile fixed, f0 is affine in alpha and the first variation of
R is affine in alpha. Thus its value P(alpha) is a quadratic polynomial.
The diffusion contribution D(alpha) is affine. Three rational interval
evaluations determine valid interval enclosures for the quadratic's Bernstein
coefficients. All three are strictly negative. An affine upper bound for D
at the two parameter endpoints then gives the stated bound for every
epsilon in [0,1/3,000,000]. This verifies an interval result, rather than a
claim inferred from a finite set of sampled coefficients.

For the varying-peak family u=a+t f, v=a+t F, F=Bf, let d=F(0) and W=a+td.
Independently expanding Q gives

    Q=a^2+2atd+alpha a t [BF(0)-d]+t^2 Q_shape.

Equivalently,

    Q=a^2+A(W-a)+C(W-a)^2,
    A=a[2-alpha+alpha BF(0)/d].

The final reviewed code includes this nonlocal background-shape cross term.
It yields R_W(V)=-0.995826704748... and checks the two interval endpoints by
direct evaluation of the original functional as well as by the quadratic
formula. The zero lies strictly between V+9e-8 and V+1e-7. Evaluation over
that entire W interval gives P<-0.0019865 and P+epsilon D<-0.00198 in the
stated epsilon range.

## Local finite exit and actual signal growth

Fix alpha=0.914 and a sufficiently small positive smoothing parameter. The
nearby simple R=0 boundary and its negative PDE derivative persist by smooth
dependence on the peak parameter. For each fixed admissible lambda, local
classical solvability and continuous dependence provide a common short
time T0 and a parameter neighborhood where R_tau<=-0.001. Choosing the
positive gap delta<0.001 T0 gives

    0<R(0)<delta  =>  tau_exit<=1000 R(0).

This is a valid existence statement for a neighborhood. Neither delta nor
T0 has been quantitatively certified for the fixed archived profile.

The actual center growth is H=R+epsilon(v-u). Its derivative is

    H_tau=P+epsilon[D+g0(0)-f0(0)]
           +epsilon^2[v(0)-u(0)-u_xx(0)].

The epsilon-squared term matters. Fixing the smoothing first makes every
coefficient finite. Taking epsilon sufficiently small then retains the
negative derivative at a nearby H=0 boundary. The same continuity and
integration argument proves the local bound tau_stop<=1000 H(0).

The signal initially has a strictly concave central maximum and a positive
height gap away from a small central interval. Evenness and uniform C2
continuity of the short-time flow preserve the origin as its global maximum.
The H exit therefore stops the upward movement of the actual signal
maximum, rather than merely changing a value at an arbitrary point.

The initial jet, the existential neighborhood, and the numerical periodic
times are distinct results and are stated with their respective scopes in
the reviewed note.

## Integrated file mapping

The reviewed manuscript is retained as `verification/dynamics-20261016/capacity/research_note.md`. The two reviewed exact programs retain their names and bytes in that directory. `theory/capacity-state-dynamics.md` presents the same mathematics with GitHub mathematical delimiters and navigation links.
