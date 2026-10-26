# A signal maximum can turn from decreasing to growing

Date: 2026-10-26. This is a separate increment following
`accelerating-signal-peak.md`; the preceding proof and replay are unchanged.

## Statement

Fix alpha=457/500. For every lambda>=3000 there are smooth positive even
initial data on the real line, with the common bounds

\[
 a<u_0<1.903,\qquad
 a=226519301767/430000000000,
\]

whose actual signal maximum first decreases and then increases during
a short positive time interval. Its initial value is larger than one.

More precisely, a smooth one-parameter family contains a state with

\[
 H:=v_\tau(0)=0,\qquad H_\tau=v_{\tau\tau}(0)>39/1000.      \tag{1}
\]

The vector field therefore points from H=0 into the region H>0. Nearby
initial states on the H<0 side undergo one crossing into H>0 under the
complete PDE. This proves one transition from decreasing to growing;
no assertion about arbitrarily many returns or long-time instability is made.

## 1. Peak parameter and exact interval certificate

Keep a and the even polygon f from the preceding note. For

\[
 W\in[1001/1000,2003/2000]=[1.001,1.0015],
\]

define

\[
 u_W=a+\frac{W-a}{Bf(0)}f,\qquad v_W=Bu_W,
\]

so W is the signal peak of the unsmoothed polygon. With R, P and D as
defined in the preceding note, R and D have degree at most two in W,
and P has degree at most three. The independent supplement replay
`verify_outward_boundary.py` evaluates four or three rational parameter
points and converts them into their exact Bernstein coefficients.
The polynomial degree is known from the full first-jet identities, so
this calculation certifies the whole interval.

The four degree-three Bernstein coefficients for P are enclosed near

\[
 0.045720872484,
 \quad0.045959609817,
 \quad0.046198711807,
 \quad0.046438178882.
\]

The two degree-one Bernstein coefficients for dR/dW are enclosed near
-1.125223925257 and -1.126490295173. The exact accepted bounds are

\[
 P>1/25,\quad D>11/2,\quad R>-1/1000,\quad R_W<-1,
 \quad \max u_W<1.903.                                \tag{2}
\]

At the parameter endpoints the replay gives

\[
 R(1.001)>46/100000,
 \qquad R(1.0015)<-9/100000.                           \tag{3}
\]

## 2. Fix the smoothing before choosing the boundary state

For sigma>0 let u_sigma,W=exp(sigma partial_xx)u_W and v_sigma,W=B u_sigma,W.
The family is affine in W, including all its spatial derivatives.
The convergence proof in the preceding note applies coefficient by
coefficient in W. Therefore there is a single sigma_*>0 such that every
0<sigma<sigma_* retains (2)--(3), as well as

\[
 v_{\sigma,W}(0)>1,\quad
 u_{\sigma,W}(0)>v_{\sigma,W}(0),\quad
 u_{\sigma,W,xx}(0)<0,
\]

throughout the W interval. The derivative bound R_W<-1 also persists
because the polynomial coefficients and their derivatives converge.
The smoothing threshold is chosen independently of lambda.

Fix any one such sigma. For the actual full-PDE signal velocity at its
initial state,

\[
 H_\sigma(W)=R_\sigma(W)
           +\varepsilon[v_{\sigma,W}(0)-u_{\sigma,W}(0)],
 \qquad\varepsilon=1/\lambda,
\]

the coefficient of W in v_sigma,W(0)-u_sigma,W(0) is negative:

\[
 \frac{Bf_\sigma(0)-f_\sigma(0)}{Bf(0)}<0,
 \qquad f_\sigma=e^{\sigma\partial_{xx}}f.
\]

Consequently H_sigma'(W)<-1. At W=1.001, the density bound from the
preceding note and v_sigma,W(0)>1 give v-u>-1; hence, for lambda>=3000,

\[
 H_\sigma(1.001)>46/100000-1/3000>1/10000.
\]

At W=1.0015, both terms in H_sigma are negative by (3) and u>v. Thus
there is a unique interior parameter W_*(sigma,lambda) with H_sigma(W_*)=0.
The order of choices is: choose the common small smoothing, fix lambda,
then choose this boundary parameter.

## 3. The full vector field points outward

Formula (5) of the preceding note applies at every initial state in this
family:

\[
 H_\tau=P+\varepsilon[D+R-F_\alpha(0)]
          +\varepsilon^2[v(0)-u(0)-u_{xx}(0)].
\]

Here F_alpha(0)<0 because u(0)>=v(0)>1. By (2), D+R-F_alpha(0)>0.
The last bracket is greater than -1, since u(0)<1.903, v(0)>1 and
u_xx(0)<0. Therefore

\[
 H_\tau>1/25-1/3000^2>39/1000
\]

at every initial state, in particular at W_*. This proves (1).

At W_* the classical solution satisfies H(0)=0 and H_tau(0)>39/1000.
Choose a sufficiently small positive T so that H_tau remains positive
and the unique spatial signal maximum remains at zero on [0,T].
Then H(T)>0. Write H(tau;W)=v_tau(tau,0;u_sigma,W) for the
velocity along the trajectory with initial parameter W. Smooth dependence
of the local classical solution on its smooth initial-data parameter
implies H(T;W)>0 for W sufficiently close to W_*. For W>W_* in this
neighborhood, strict monotonicity of the initial velocity gives H(0;W)<0. Time continuity then supplies a crossing into H>0 between
0 and T. The interval can be reduced so that the positive acceleration
also persists for these nearby initial states.

The short interval depends on sigma and lambda. The theorem supplies
an actual transition, with a fixed positive floor and ceiling, rather
than a uniform quantitative return-time bound.

## Meaning for bad-state lifetime arguments

The sign condition H<=0 is not forward invariant within this bounded
positive state class. A proof that every growing episode eventually
ends will therefore need an additional quantity that accounts for
entries from the decreasing side. The present construction identifies
one concrete entry mechanism and retains the exact nonlinear PDE and
elliptic coupling throughout.
