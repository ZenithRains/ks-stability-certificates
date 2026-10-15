# Nonlinear high-frequency stabilization and a two-scale obstruction

Status: the short-period theorem and the cone counterexample below have complete arguments. They do not establish stabilization for general bounded data on R^d. No priority claim is made. The failed ratio-entropy candidates are not used in the theorem.

## 1. Equation

Let 0 < alpha < 1, lambda > 0, beta = 1-alpha, and

    U_t = Delta U - alpha*lambda*div(U grad V) + lambda*U*(1-U),
    V = K U,  K=(I-Delta)^(-1).

Original variables are U=mu*n/lambda, V=mu*c/lambda, alpha=chi/mu. Spatial averages on a torus are normalized. In particular, both the original density and its equilibrium are scaled, not the spatial variable.

## 2. A general oscillation-contraction criterion

Suppose K preserves constants and positivity and has an oscillation contraction factor theta<1:

    osc(Kf) <= theta*osc(f).

For the PDE above, suppose

    delta = 1-alpha-alpha*theta > 0.

Every strictly positive smooth periodic datum has a globally bounded classical solution which converges exponentially and uniformly to (1,1). No amplitude smallness or restriction on lambda is imposed. The gradient of V also converges exponentially.

### Proof

Write M(t)=max U(t), m(t)=min U(t), L(t)=log(M(t)/m(t)), and c(t)=<U(t)>.
The expanded equation is

    U_t = Delta U - alpha*lambda*grad V . grad U
          +lambda*U*[1-beta*U-alpha*V].

At spatial maximum and minimum points, diffusion has the favorable sign and drift vanishes. The usual upper-Dini derivative argument (or almost-everywhere differentiation of the extrema on compact positive-time intervals) gives

    D^+ L <= -lambda*beta*(M-m) + alpha*lambda*osc(V)
           <= -lambda*delta*(M-m).                         (2.1)

Thus R(t)=M(t)/m(t) <= R0=M(0)/m(0). Also

    c' = lambda*(c-<U^2>),
    <U^2> <= M*c <= R0*c^2.

Consequently

    c(t) >= c_low := min(c(0),1/R0)>0,
    m(t) >= c(t)/R0 >= m_* := c_low/R0>0.                 (2.2)

This supplies a positive lower bound within this proof; no external persistence theorem is needed for the short-period result. Since

    log(M/m) <= (M-m)/m,

(2.1) implies

    L(t) <= L(0)*exp(-gamma*t),  gamma=lambda*delta*m_*.   (2.3)

Scalar upper comparison gives M(t)<=Mbar=max(M(0),1/beta). Hence

    M(t)-m(t) <= Mbar*L(t).

Writing Var(U)=<U^2>-c^2, we have

    c' = lambda*c*(1-c)-lambda*Var(U),
    Var(U) <= (M-m)^2/4.

The equation for e=c-1 is

    e' = -lambda*c*e-lambda*Var(U).

Since c>=c_low, gamma<lambda*c_low, and Var(U)<=C*exp(-2*gamma*t), variation of constants yields |c-1|<=C*exp(-gamma*t). Together with (2.3), this proves ||U-1||_infinity<=C*exp(-gamma*t). Positivity and mass one of K imply the same bound for V-1. Integrability of the gradient of the periodic Bessel kernel gives the asserted gradient estimate. Standard parabolic smoothing covers strictly positive continuous periodic initial data after a positive entry time.

The result applies in any spatial dimension whenever the stated oscillation contraction factor satisfies delta>0. The explicit computation in the next section is one-dimensional.

## 3. Exact one-dimensional coefficient

On the circle of length ell, the periodic Bessel kernel, written for |x|<=ell/2 and extended periodically, is

    G_ell(x)=cosh(ell/2-|x|)/(2*sinh(ell/2)).

It is nonnegative and has integral one. For two spatial points the difference of Kf at those points is bounded by osc(f) times the total-variation distance between the two corresponding translated probability kernels. Therefore the optimal oscillation coefficient is

    theta_ell = sup_h (1/2) integral_0^ell |G_ell(x)-G_ell(x-h)| dx.

For an even circularly decreasing kernel, the largest total variation occurs at the antipodal shift h=ell/2. This follows by integrating the difference over the semicircle where the first translated kernel is larger: its mass is largest when that semicircle is centered at the kernel maximum. Hence

    theta_ell = 2*integral_{-ell/4}^{ell/4} G_ell(x) dx - 1
              = 1-sech(ell/4).

The sufficient condition is thus

    1-2*alpha + alpha*sech(ell/4) > 0.                    (3.1)

For alpha>1/2 this is equivalent to

    ell < 4*arcosh(alpha/(2*alpha-1)).                    (3.2)

For alpha<=1/2 it holds for every finite ell. The coefficient theta_ell is sharp for the kernel oscillation inequality; (3.1) is only a sufficient stability criterion, not a claimed sharp dynamical threshold.

Example: alpha=0.9, ell=pi/2 gives

    theta = 0.07244422853070187,
    delta = 0.03480019432236829 > 0.

The conclusion holds for every lambda>0 and every strictly positive ell-periodic initial density, without requiring proximity to 1. For instance, lambda=100 is allowed even though alpha^2*lambda=81 exceeds 16.

The Fourier spectrum of an ell-periodic function is the lattice (2*pi/ell)Z, including zero. This class is preserved by the nonlinearity. The result relies on this full lattice structure, not on an unsupported claim that arbitrary high-pass Fourier support remains high-pass under multiplication.

On higher-dimensional shrinking flat tori the oscillation coefficient of the resolvent tends to zero. This follows, for example, from the representation K=integral_0^infinity exp(-t)*exp(t*Delta) dt and the heat-kernel mixing estimate after rescaling the torus. Thus for every fixed alpha<1, sufficiently small periodic cells meet the criterion. No explicit dimension-independent cell-size constant is asserted here.

## 4. A rigorous counterexample to instantaneous ratio-cone invariance

An initially promising candidate was that U>=a V, 0<a<1, might be preserved and become stronger. The following exact construction disproves this.

On the circle of length 2*pi, set

    alpha=9/10, a=47/50, c=1-a=3/50, N=80,
    h(x)=(3/50+(53/1000)*cos x)*(1-cos(x/2)^(2*N))^2,
    V=(c-d_xx)^(-1)h, U=h+a*V.

The first factor in h is bounded below by 7/1000. Thus h>=0, is nonzero, and h(0)=h'(0)=h''(0)=0. The positive resolvent implies V>0, U>0, and

    (1-d_xx)V=U,
    U-aV=h>=0,
    U(0)/V(0)=a.

Every Fourier coefficient is rational. Let

    Q_alpha=K[beta*U^2+alpha*(U*V+U_x*V_x)],
    S=Q_alpha(0)-(beta*a+alpha)*V(0)^2.

At this symmetric contact point V_x=U_x=0. The PDE implies exactly

    (U-aV)_t(0) = lambda*a*S,                            (4.1)

because the diffusion contribution is h''(0)=0. The companion standard-library script constructs a rigorous rational enclosure

    -0.000788235950 <= S <= -0.000788235949 < 0.

Therefore the cone fails to be invariant for every lambda>0. Equivalently, the minimum of U/V initially decreases, so the maximum of V/U increases. This is a failure of the proposed instantaneous comparison mechanism, not a counterexample to eventual stabilization.

The script uses exact rational Fourier coefficients, rounds them downward to dyadic rationals with 80 fractional bits, evaluates convolution sums with exact integer/rational arithmetic, and bounds the accumulated error by Fourier l1 estimates. The internal enclosure radius is below 1.55e-20. The degree is 161. No numerical time integration is used in this sign proof.

### Why generic random tests missed this

The broad component and the narrow flat-bottom notch have very different scales. A low-degree random trigonometric ansatz does not adequately test that configuration. In particular, favorable isolated k+k->2k phase feedback does not control interactions between a narrow defect and a slowly varying background. This construction is a necessary adversarial test for future claims of pointwise order or ratio contraction.

## 5. An exact inverse-power transformation

There is also a useful algebraic identity, retained here without an unsupported Lyapunov conclusion. Put

    p=alpha/(1-alpha)>0, W=U^(-p).

Direct chain and product rules give

    W_t = Delta W - alpha*lambda*div(W grad V)
          +p*lambda*W*(V-1)
          -((p+1)/p)*|grad W|^2/W.                       (5.1)

The choice p*(1-alpha)=alpha cancels the local U coefficient in the conservative formulation. This identity uses the full density, so it introduces no truncation interface terms. Its integrated form is

    d/dt <W> = p*lambda*<W*(V-1)>
               -((p+1)/p)*<|grad W|^2/W>.

The right-hand side has no established global sign: a density minimum can sit inside a region of elevated signal. Thus (5.1) does not by itself prove stabilization.

For the candidate F=(V/U)^p, one obtains, with g=|grad V|^2 and

    S_alpha=K[U^2+alpha*div(U grad V)]-V^2-alpha*g,

    d/dt <F> = p*<F*(Delta V/V-Delta U/U)>
               -p*lambda*<F*S_alpha/V>.                 (5.2)

Both terms require proof of their sign. In dimension two the diffusion term alone can be positive. Hence it must not be silently discarded. The ratio maximum principle is independently disproved by Section 4. These distinctions prevent a conjectural entropy from being promoted into a theorem.

## 6. Literature check and scope

Jin and Wang, 'The Keller-Segel system with logistic growth and signal-dependent motility', DCDS-B 26 (2021), 3023-3041, DOI 10.3934/dcdsb.2020218; preprint arXiv:2005.11462, state stabilization on a two-dimensional bounded domain under mu>K0/16, where K0=max |chi(v)|^2/gamma(v). Setting gamma=1, sensitivity=alpha*lambda, and their reaction coefficient=our lambda yields alpha^2*lambda<16. Thus the numerical constant 16 from the earlier discussion is already present in that published entropy criterion. Their stated domain/result does not itself establish a whole-space BUC extension.

The new calculation here closes a nonlinear small-period subproblem for all alpha<1 and all lambda>0, and rigorously rejects a plausible instantaneous density/signal ratio mechanism. General bounded whole-space perturbations can contain arbitrarily low nonzero frequencies and uncontrolled cross-scale interactions. No global contraction estimate for that full class has been established in this note.
