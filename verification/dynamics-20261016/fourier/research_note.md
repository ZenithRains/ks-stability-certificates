# A certified finite lifetime for one Fourier energy-growth episode

Date: 2026-10-16. Status: exact arithmetic certificate with a full-PDE error
argument; independent mathematical review requested. No new general-data
coefficient record is asserted.

## 1. Equation, initial state and claim

On the circle of length pi, with normalized spatial averages, consider

    u_t = u_xx - 90 (u v_x)_x + 100 u(1-u),  v=(I-d_xx)^(-1)u,
    u(0,x)=7/10+(133/200) cos(2x).

This is alpha=9/10 and lambda=100. The initial density is in [7/200,273/200].
Let E(t)=< (u(t)-1)^2 >/2 and let A(t)=2 <u(t) cos(2x)> be its fundamental
cosine coefficient. The archived calculation proves E'(0)=349699/200000>0,
and, more strongly, every positive diagonal Fourier quadratic energy increases
at this same initial state.

The present certificate targets the following statements for the full PDE:

1. A'(t)<0 throughout [1/100,1/20].
2. E'(t)<0 throughout [3/200,1/20].
3. E(1/20)<E(0)/2.
4. At t=1/50, E'(t)<-1, A'(t)<-5, and the spatial mean is increasing.

The code prints PASS only when all four claims have been checked with integer
and rational arithmetic. These assertions describe the original explicit
counterexample trajectory. They do not assert a universal residence-time bound
for all positive states, and they do not imply all Fourier weights have become
monotone: higher harmonics can continue receiving energy while the total
unweighted energy decreases.

## 2. Time scaling and the approximate path

Set tau=100t and epsilon=1/100. Then

    u_tau=F(u)=epsilon u_xx-alpha (u (Ku)_x)_x+u-u^2,
    K=(I-d_xx)^(-1), alpha=9/10.

The physical frequencies are 2n. The n-th Fourier equation is

    F(u)_n=(1-n^2/25) u_n + sum_{a+b=n} B(n,a,b) u_a u_b,
    B(n,a,b)=-1+(9/5)n[a/(1+4a^2)+b/(1+4b^2)].

The approximate path p(tau,x) is continuous and piecewise polynomial in tau.
Each step has length 1/20, space modes |n|<=36 and time degree 12. Every
coefficient is an integer divided by Q=2^90. The time coefficients are computed
by the exact Taylor recurrence and then rounded by a specified integer rule.
The end of one step, the sum of its integer coefficient vectors, is exactly the
start of the next step. Thus there are no jumps at the step interfaces.

The residual r=p_tau-F(p) includes every quadratic mode through |n|<=72 and
every time degree through 24. Its norm is bounded using the absolute sum of
all monomial coefficients in the local variable s=20(tau-tau_start) in [0,1].
No spatial tail is discarded from r. All modes |n|>72 have residual zero.
The resulting residual bound is in Fourier l1, hence also normalized L2.

This finite approximate path is an input to the full PDE error estimate below.
It is not assumed to equal the solution of a finite-dimensional ODE.

## 3. Full PDE L2 error estimate

The scalar maximum principle gives 0<u<=10 for all times, since alpha<1 and

    u_tau=epsilon u_xx-alpha v_x u_x+u[1-(1-alpha)u-alpha v].

The initial datum is strictly positive and smooth. This scalar upper bound and
the one-dimensional elliptic/parabolic continuation estimates give the global
classical periodic solution. Positivity of K gives v>=0.

Put w=u-p and z=Kw. The exact error equation is

    w_tau=epsilon w_xx-alpha (w v_x+p z_x)_x+(1-u-p)w-r.

Multiply by w and integrate. Use v_xx=v-u and z_xx=z-w. This gives

    (1/2) d_tau ||w||_2^2
    =-epsilon ||w_x||_2^2
     +< [1-(1-alpha/2)u-(1-alpha)p-alpha v/2] w^2 >
     -alpha <p w z>-alpha <p_x w z_x>-<w r>.

If ||p||_infty<=P and ||p_x||_infty<=P1, then positivity of u,v and
the Fourier multiplier bounds ||K||_(2->2)<=1, ||d_x K||_(2->2)<=1/2 yield

    (1/2) d_tau ||w||_2^2
       <= [1+P+(alpha/2)P1] ||w||_2^2 + ||w||_2 ||r||_2.

No sign assumption on p is needed. In particular, no norm of the unknown
gradient u_x appears in this estimate. The nonpositive term -epsilon||w_x||^2
is simply omitted at this stage.

On each step, the exact Fourier coefficient sums provide rational P,P1,R,
where ||r||_2<=R. Writing L=1+P+(alpha/2)P1, e=||w||_2 satisfies the scalar
comparison e'<=Le+R (using regularization at e=0). Therefore, throughout a
step of length h,

    e <= exp(Lh)(e_start+hR) <= (e_start+hR)/(1-Lh),

provided Lh<1. The code checks 0<=Lh<1 and rounds this upper bound upward to
a dyadic rational. That single bound holds at every time in the step, not just
at its endpoint. It controls all Fourier modes of the full PDE solution.

## 4. Passing the approximate energy sign to the full PDE

Define D(f)=< (f-1) F(f) >. Periodic integration by parts gives

    D(f)=-epsilon <f_x^2>-(1-alpha/2)<f^3>
         -(alpha/2)<f^2 Kf>+2<f^2>-<f>.

For f=u this is dE/dtau. The negative gradient square permits a one-sided
L2 perturbation estimate. Indeed,

    -epsilon <u_x^2-p_x^2>
       =2epsilon <p_xx w>-epsilon<w_x^2>
       <=2epsilon ||p_xx||_infty ||w||_2.

With 0<=u<=M=10, |p|<=P, and ||p_xx||_infty<=P2, algebra and positivity/
contractivity of K give

    D(u)<=D(p)+C e,
    C=2epsilon P2
      +(1-alpha/2)(M^2+MP+P^2)
      +(alpha/2)[M(M+P)+P^2]
      +2(M+P)+1.

For the nonlocal term, write u^2 Ku-p^2 Kp=(u^2-p^2)Ku+p^2 K(u-p).
The first term uses Ku<=M; the second uses L1 contractivity of K and
||w||_1<=||w||_2. This proves the stated C.

The polynomial D(p(s)) is computed exactly from <(p-1)F(p)>, without using
p_tau in its place. Its supremum on [0,1] is bounded by its constant
coefficient plus the sum of positive higher coefficients. Adding C e gives
an upper bound for the full PDE derivative on the entire step.

For the energy value itself,

    |E(u)-E(p)| <= ||p-1||_2 e+e^2/2 <= (P+1)e+e^2/2.

## 5. Fundamental mode and the mean

For output frequency 2, the symmetric quadratic Fourier coefficient B has
|B|<=1+2alpha. By the Cauchy-Schwarz inequality for Fourier convolution,

    |A_tau(u)-A_tau(p)|
      <=2[|1-1/25|+(1+2alpha)(M+P)]e.

This uses the complete Fourier series of u and its full L2 error. Applying
the same polynomial interval bound as above certifies A_tau<0 throughout
the stated time interval. Physical-time derivatives equal 100 times these
tau derivatives.

The spatial mean c satisfies c_tau=c-<u^2>. Consequently

    |c_tau(u)-c_tau(p)| <= (1+M+P)e.

## 6. Exact initial curvature and its interpretation

The initial energy curvature is

    E''(0)=-1051410855509/13600000000 = -77.3096217286... .

Its separate mode contributions are

| mode | contribution to E'(0) | contribution to E''(0) |
| --- | --- | --- |
| mean | 2667/8000 | 46596529/640000 |
| fundamental cos(2x) | 17689/12500 | -167826492491/850000000 |
| generated cos(4x) | 0 | 37860987241/800000000 |

The fundamental amplitude has

    A''(0)=-1319734927/2125000.

The newly generated second harmonic contributes -1578619427/2125000 to this
number; all remaining initial contributions sum to 30457/250. Thus the same
harmonic generation simultaneously adds energy to the new mode and damps the
original mode. The certified evolution shows that the feedback wins for this
trajectory before t=3/200, with net energy contraction by t=1/20.

These computations do not prove that every large-data phase-correlation
remainder has a favorable sign. A general proof still requires either a
trajectory-independent way to control those remainders, or a finite-time
criterion incorporating additional spatial information.

## 7. Reproduction and scope

Run `python validate_lifetime.py` in this directory. It regenerates
`lifetime_certificate.json`, using only the Python standard library. Acceptance
uses exact integer and rational comparisons; decimal values and elapsed time
are reporting fields. The witness parameters are fixed in the source.

The result is a one-trajectory, full-PDE finite-time theorem conditional on
the displayed elementary PDE estimates and successful independent review of
the program. It is not a general-data stability theorem, not a sharp exit-time
calculation, and not a claim that every diagonal energy decreases after the
reported time. It supplies a concrete quantitative answer for the strongest
previously archived universal quadratic-growth example.
