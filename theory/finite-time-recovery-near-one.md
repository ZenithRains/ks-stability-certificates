# Finite-time recovery for coefficients arbitrarily close to one

Date: 2026-10-16. This theorem extends the
[first Fourier recovery certificate](finite-time-fourier-recovery.md) to
an explicit family of positive initial data and coefficients approaching one.
The domain is the one-dimensional circle of length $\pi$, and $\lambda=100$.
All spatial norms and averages use normalized periodic measure.

## Theorem

Set

$$
u_{\mathrm{ref}}(x)=\frac7{10}+\frac{133}{200}\cos(2x),\qquad r=10^{-16}.
$$

For each

$$
\alpha\in\left\{\frac{99}{100},\frac{999}{1000}\right\}
\ \cup\ [1-10^{-16},1],
$$

consider the complete PDE

$$
u_t=u_{xx}-100\alpha(uv_x)_x+100u(1-u),\qquad
v=(I-\partial_{xx})^{-1}u.
$$

Every smooth real initial datum with
$\|u_0-u_{\mathrm{ref}}\|_{H^1}<r$ is strictly positive and generates a
classical solution satisfying, for
$E=\frac12\langle(u-1)^2\rangle$ and $A=2\langle u\cos(2x)\rangle$,

$$
\boxed{
\begin{aligned}
E'(0)&>1,\\
A'(t)&<-1 &&(0.01\le t\le0.03),\\
E'(t)&<-1 &&(0.02\le t\le0.03),\\
E(0.05)&<\frac12E(0).
\end{aligned}}
$$

Consequently the initial connected episode of energy growth ends before
$t=0.02$, or before two reaction-time units $\tau=100t$.
Net contraction is established by five reaction-time units.
The theorem includes a finite-time conclusion at $\alpha=1$.

The later derivative bounds and net contraction also hold for the larger
class $0<u_0\le2$, $\|u_0-u_{\mathrm{ref}}\|_2\le r$.
The $H^1$ assumption additionally gives the positive initial derivative.

| Coefficient | Certified upper bound for $E(0.05)$ |
| --- | ---: |
| $0.99$ | $0.066464$ |
| $0.999$ | $0.068035$ |
| Every $\alpha\in[1-10^{-16},1]$ | $0.068376$ |

The reference initial energy is $24889/160000=0.15555625$.
The contraction comparison uses each perturbed datum's own initial energy.

## Proof and parameter dependence

The residual argument from the preceding theorem applies with 48 retained
spatial indices and complete residual support through 96. For
$\tau\le5$, positivity and the maximum principle give the uniform bound

$$
0<u\le2e^5<512\qquad(0<\alpha\le1).
$$

Thus the proof uses a finite-time density bound uniform at the parameter
endpoint. An error $|\alpha-\alpha_0|\le\delta$ adds at most

$$
\delta\left(\frac12\|p\|_\infty\|p_x\|_\infty
+2\|p\|_\infty^2\right)
$$

to the $L^2$ residual of the polynomial path $p$. The same scalar error
recurrence starts from the initial rounding error plus $r$. The derivative
transfer estimates retain both parameter and initial-data errors on every
time interval. Exact rational bounds give the table and displayed signs.

For initial growth, the periodic embedding gives
$\|u_0-u_{\mathrm{ref}}\|_\infty<2r$. The reference energy derivative
is increasing in $\alpha$ on $[0.9,1]$. Integration by parts in the gradient
error and bounds on the cubic terms yield

$$
\frac{dE}{d\tau}(0)\ge
\frac{349699}{20000000}-28r-\frac{r^2}{100}>\frac1{100}.
$$

Finally, $E(u_0)\ge E(u_{\mathrm{ref}})-r$. The verifier compares the
upper bound for $E(0.05)$ against half this lower bound, completing the
proof for every datum in the stated neighborhood.

The [full parameter derivation](../verification/dynamics-20261016/fourier/parameter_neighborhood.md)
and [independent AI review](../docs/reviews/finite-time-near-one-20261016.md)
specify all estimates and hashes. The neighborhood radius records the
explicit accuracy achieved by the current conservative error estimates.

## Reproduction

From `verification/dynamics-20261016/fourier/`, run:

```sh
python validate_lifetime_parameters.py --alpha 99/100 --initial-radius 1/10000000000000000
python validate_lifetime_parameters.py --alpha 999/1000 --initial-radius 1/10000000000000000
python validate_lifetime_parameters.py --alpha 1 --initial-radius 1/10000000000000000 --parameter-radius 1/10000000000000000
python check_certificates.py
```

The standard-library programs reconstruct the space-time residuals and
check exact rational inequalities. The independent review separately
rederives the infinite-dimensional PDE error argument.

This result establishes finite-time recovery for the specified initial-data
family. Extending that estimate to all bounded positive trajectories is the
general-data research target. External independent PDE review is pending.
