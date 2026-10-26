# A whole-line entry certificate from two localized mass observations

Date: 2026-10-26. This is a new dynamic criterion in the ongoing research
sequence. It uses the previously proved local basin and signal-entry
theorems; it does not change the general-data coefficient record.

## Model and hypotheses

On the whole line, in reaction time, let

\[
 u_\tau=\varepsilon u_{xx}-\alpha(uv_x)_x+u(1-u),
 \qquad v=Bu,\quad B=(I-\partial_{xx})^{-1},
 \quad \varepsilon=1/\lambda>0.
\]

Fix \(\alpha\in[0,1]\), \(M\ge1\), and a global positive classical
solution with \(0<u\le M\). The initial class can be positive BUC data;
the identities below apply at positive times and extend to the initial
time by continuity. Global boundedness is a hypothesis, including when
\(\alpha=1\). All conclusions concern uniform spatial convergence.

For \(R\ge1\), define the coarse observation

\[
 B_R=(I-R^2\partial_{xx})^{-1},\qquad
 W_R=B_Ru,\qquad h_R=1-W_R.
\]

The constants

\[
 C=\varepsilon M+\frac{M^2}{2},\qquad
 K=\varepsilon M+M+2M^2
\]

work simultaneously for every \(\alpha\in[0,1]\).

## 1. The exact localized balance

Set \(q=u-1\) and \(D=v^2-v_x^2\). Since \(v_{xx}=v-u\),

\[
 D_x=2uv_x.
\]

The one-dimensional Green kernel is \(e^{-|x|}/2\). Its derivative
has absolute value equal to the kernel almost everywhere. Positivity
therefore gives \(|v_x|\le v\) and

\[
 0\le D\le M^2.
\]

Consequently the complete density equation has the exact form

\[
 u_\tau=\varepsilon u_{xx}-\frac\alpha2 D_{xx}-q-q^2.
\]

Applying \(B_R\), with \(B_Rf_{xx}=(B_Rf-f)/R^2\), yields

\[
 (h_R)_\tau+h_R=B_R(q^2)-F_R,\qquad
 F_R=\frac{\varepsilon(W_R-u)-\frac\alpha2(B_RD-D)}{R^2}.
 \tag{1}
\]

The ranges \(u,W_R\in[0,M]\), \(D,B_RD\in[0,M^2]\) imply

\[
 |F_R|\le C/R^2.                                             \tag{2}
\]

Thus localization produces a second-order scale error without requiring
a density-gradient bound. The cancellation in \(D_x=2uv_x\) is what
makes this possible.

For any window \([s,t]\), \(T=t-s>0\), integration of (1) gives

\[
 \int_0^T e^{-r}B_R(q(t-r)^2)(x)\,dr
 =h_R(t,x)-e^{-T}h_R(s,x)
   +\int_0^T e^{-r}F_R(t-r,x)\,dr.                \tag{3}
\]

The kernels satisfy \(B_R(x)\ge B(x)/R\). Hence the endpoint quantity

\[
 \mathcal E_R(s,t)=
 R\sup_x\{h_R(t,x)-e^{-T}h_R(s,x)\}
 +\frac C R(1-e^{-T})                                      \tag{4}
\]

satisfies

\[
 0\le\sup_x\int_0^T e^{-r}B(q(t-r)^2)(x)\,dr
 \le\mathcal E_R(s,t).                                    \tag{5}
\]

No exchange of a spatial supremum and a time integral is made in (5).
The same spatial point is used throughout each integral.

## 2. A terminal signal deviation has a positive time cost

The equation for the signal is

\[
 v_\tau=\varepsilon(v-u)-\alpha B\partial_x(uv_x)
                         +v-B(u^2).
\]

Since \(\|\partial_x B\|_{L^\infty\to L^\infty}=1\),

\[
 \|v_\tau\|_\infty\le K.                                  \tag{6}
\]

Define the increasing function

\[
 \Psi_{K,T}(a)=\int_0^T e^{-r}(a-Kr)_+^2\,dr,
 \qquad a\ge0.
\]

At any fixed spatial point, (6) and positivity of the probability
kernel B give

\[
 B(q(t-r)^2)(x)\ge |v(t-r,x)-1|^2
 \ge (|v(t,x)-1|-Kr)_+^2.
\]

Taking a sequence of points approaching the terminal supremum in (5)
proves

\[
 \Psi_{K,T}(\|v(t)-1\|_\infty)\le\mathcal E_R(s,t).          \tag{7}
\]

For \(0<a\le1\) and \(T\ge a/(2K)\), a convenient rational bound is

\[
 \Psi_{K,T}(a)\ge\frac{a^3}{16K}.                           \tag{8}
\]

Indeed, on \(0\le r\le a/(2K)\), the squared factor is at least
\(a^2/4\), and \(e^{-r}\ge1/2\), because \(K\ge3\).
For \(T\ge a/K\), an exact expression is

\[
 \Psi_{K,T}(a)=a^2-2Ka+2K^2(1-e^{-a/K}).                    \tag{9}
\]

The integral definition is preferable for numerical evaluation when
\(a/K\) is small.

## 3. Quantitative entry theorem

Let \(\delta(1,\lambda)>0\) be the alpha-uniform density basin radius
from `theory/endpoint-local-basin.md`. Let \(D_{\rm entry}(M,\lambda)\)
be the constant in `theory/square-root-signal-entry.md`, and set

\[
 \eta=\min\{1,(\delta/D_{\rm entry})^2\}.
\]

**Theorem.** If a window and a scale satisfy

\[
 \mathcal E_R(s,t)<\Psi_{K,T}(\eta),                         \tag{10}
\]

then the solution stabilizes exponentially to one in the uniform norm.
A sufficient condition, when \(T\ge\eta/(2K)\), is

\[
 \mathcal E_R(s,t)<\eta^3/(16K).                            \tag{11}
\]

**Proof.** Equation (7) implies \(\|v(t)-1\|_\infty<\eta\).
In physical time the signal-entry theorem then places u inside its
local attraction ball after at most \(\sqrt\eta\). Equivalently, this
takes at most \(\lambda\sqrt\eta\) additional reaction time. The
global upper bound supplies the required bound during that waiting
interval. The local basin theorem supplies exponential convergence.

Thus two coarse spatial observations, together with a known ceiling M,
give a sufficient full-PDE convergence certificate. No derivative of
the observed density is needed.

## 4. What non-entry must sustain

For a trajectory that does not stabilize, (7) and the entry theorem give,
for every unit reaction-time window ending at \(t\ge1\),

\[
 \sup_x\{h_R(t,x)-e^{-1}h_R(t-1,x)\}
 \ge\frac{\eta^3}{16KR}-\frac{C(1-e^{-1})}{R^2}.            \tag{12}
\]

For example, every \(R\ge\max\{1,32KC/\eta^3\}\) makes the
right-hand side at least \(\eta^3/(32KR)>0\).
Non-entry therefore requires a positive local mass-deficit increment
in every window, with a quantitative cost.

The spatial center witnessing (12) can depend on the window. The estimate
does not telescope along one fixed center without an additional argument.
It identifies the transport and recurrence problem that a global theorem
must resolve. No upper bound on the total number of returns to signal
growth is asserted.

## Verification scope

The companion standard-library program checks the stress and reaction
algebra and the exact formula (9). The proof supplies the resolvent scaling,
kernel domination, the PDE identity and the continuation argument.
Independent AI proof review is recorded separately from external PDE review.
