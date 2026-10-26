# Material-coordinate damping and the accumulated logistic surplus

Date: 2026-10-26.

Consider the one-dimensional zero-density-diffusion equation

\[
 u_\tau=-\alpha(uv_x)_x+u(1-u),\qquad v-v_{xx}=u,\qquad 0\le\alpha\le1.
\]

Assume a smooth solution on a finite time interval with
\(0<m\le u\le M<\infty\). The elliptic resolvent then bounds the velocity
and its spatial derivative; its characteristic flow is a complete
\(C^1\) diffeomorphism of the line. Let \(z=(\log u)_x\). The statements
about spatial energies below additionally assume their integrability,
or periodicity. The pointwise flow identities need no spatial integrability.

## An exact time-dependent gradient weight

Let its material coordinate be

\[
X_\tau(a,\tau)=\alpha v_x(X(a,\tau),\tau),\qquad X(a,0)=a,
\]

with \(Q=X_a>0\), \(U=u\circ X\), \(V=v\circ X\). The elliptic
relation gives the exact equations

\[
U_\tau=U[1-(1-\alpha)U-\alpha V],\qquad
Q_\tau=\alpha(V-U)Q. \tag{1}
\]

Differentiating the logarithm of the first equation in the label a,
and setting \(Y=\partial_a\log U=Qz\circ X\), gives

\[
Y_\tau=-(1-\alpha)U Y-\alpha V_a. \tag{2}
\]

Thus the local gradient coefficient in material coordinates is
dissipative for every \(\alpha\le1\). With sufficient integrability,

\[
\frac12\frac{d}{d\tau}\int Y^2\,da
=-(1-\alpha)\int UY^2\,da-\alpha\int YV_a\,da. \tag{3}
\]

Equivalently, define the Eulerian weight
\(q(x,\tau)=Q(X^{-1}(x,\tau),\tau)\). Then

\[
\frac12\frac{d}{d\tau}\int qz^2\,dx
=-(1-\alpha)\int quz^2\,dx-\alpha\int qzv_x\,dx. \tag{4}
\]

This weight depends on the full past deformation, rather than only the
instantaneous pair \((u,v)\). Adding the two logarithmic equations in
(1) yields

\[
Q(a,\tau)=\frac{u(a,0)}{U(a,\tau)}
 \exp\left(-\int_0^\tau[U(a,s)-1]\,ds\right). \tag{5}
\]

More generally the ratio between any two times s and t has the same
formula, with \(U(a,s)/U(a,t)\) and the integral from s to t. If
\(0<m\le U\le M\), the weight q has uniform positive lower and finite
upper bounds precisely when the accumulated surplus in (5) has uniform
upper and lower bounds, up to the bounded endpoint factor
\(U(a,s)/U(a,t)\). These pointwise bounds on q imply uniform equivalence
of the material energy and the Eulerian logarithmic-gradient energy.

Equations (2)–(5) identify two quantities for a temporal completion: the
cross correlation in (3), and the trajectory integral of \(U-1\) that
controls coordinate compression.

## Complete identities at finite density diffusion

For the full equation
\(u_\tau=\varepsilon u_{xx}-\alpha(uv_x)_x+u(1-u)\), use the same
flow definition, with its actual full-PDE signal. Then

\[
q_\tau+\alpha v_xq_x=\alpha(v-u)q,
\qquad
Y_\tau=\varepsilon\partial_a[(u_{xx}/u)\circ X]
 -(1-\alpha)UY-\alpha V_a. \tag{6}
\]

Consequently the complete energy identity is

\[
\begin{split}
\frac12\frac d{d\tau}\int qz^2
={}&-(1-\alpha)\int quz^2-\alpha\int qzv_x\\
&+\varepsilon\left[-\int qz_x^2+\frac12\int q_{xx}z^2
                         -\frac23\int q_xz^3\right]. \tag{7}
\end{split}
\]

The diffusion part follows directly from
\(\int qz(z_{xx}+2zz_x)\) by two integrations by parts. The last two
terms in (7) record spatial variation of the history-dependent weight;
their signs are not fixed by its positivity.

The finite-diffusion Jacobian is

\[
Q(a,\tau)=\frac{u(a,0)}{U(a,\tau)}
 \exp\left(\int_0^\tau
 \left[1-U(a,s)+\varepsilon\frac{u_{xx}}u(X(a,s),s)\right]\,ds\right). \tag{8}
\]

Thus the surplus-only representation (5) applies at zero density
diffusion. Formula (8) displays its full curvature correction.

## What the identity determines

The Eulerian gradient equation contains a production coefficient that can be positive when density is high relative to the signal. Multiplication by the deformation Jacobian cancels that coefficient exactly and leaves the damping in (2). A uniform comparison with Eulerian energy requires a bound on the accumulated density surplus in (5). The signal cross term in (3) remains to be controlled. These are separate tasks; no global stabilization conclusion is asserted by this identity alone.

`verify_joint_weight.py --material-only` checks the finite algebraic
identities that lead to (1)–(8). This is a structural calculation for
the existing model, with no literature priority claim.
