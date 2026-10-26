# Independent AI review: quartic growth after cubic cancellation

Review date: 2026-10-26. Scope: the complete one-dimensional PDE on the
circle of length pi, lambda=100, reaction time tau=100t, alpha in [0.9,1].

**Verdict: pass.** The canonical symmetric, translation-invariant cubic
Fourier form cancelling the entire cubic derivative is uniquely determined.
Its corrected energy is positive and between E2 and 1.7 E2 on every stated
initial state, while its full-PDE initial derivative exceeds 1/200 in
reaction time throughout the full alpha--theta rectangle.

This verdict concerns the stated canonical cancellation construction.
Other cubic corrections, higher-degree corrections, and integrated
quartic control remain separate questions. The reviewed energy comparison
is on the explicit initial-data family, not on the full positive state
space. This is an AI mathematical review; external PDE review is separate.

## Independent PDE derivation

For a Fourier expansion with frequencies 2n, directly expanding the
original density equation yields the quadratic coefficient

\[
N_{\rm raw}(j,k)=-1+\frac{4\alpha(j+k)k}{1+4k^2}.
\]

Symmetrizing j,k gives the manuscript's N(j,k). The complete linear decay
coefficient is
\(d_n=n^2/25+1-\alpha+\alpha/(1+4n^2)\).
Thus the displayed Fourier equation has the correct diffusion, reaction,
and chemotaxis signs and normalization.

Differentiating \(E_2=\frac12\sum|q_n|^2\) produces the ordered triple
coefficient N(a,b) on a+b+c=0. Averaging over the three pairs gives

\[
C(a,b,c)=-1+\frac{2\alpha}{3}
\sum_{n\in\{a,b,c\}}\frac{n^2}{1+4n^2}.
\]

For example, the coefficient of a/(1+4a^2) in the pair sum is
(a+b)+(a+c)=a. This verifies the sign in the cancellation coefficient.

For alpha<=1, \(d_n\ge s/100+1/(1+s)\ge19/100\), where s=4n^2.
The derivative under the linear flow of an ordered cubic monomial is its
negative coefficient times d_a+d_b+d_c. Consequently exact cancellation
forces
\(h=C/(d_a+d_b+d_c)\). These denominators are strictly positive, which
proves uniqueness in the symmetric cubic Fourier-form class.

Differentiating the cubic form in the quadratic part of the PDE gives

\[
R_4=3\sum_{j+k+b+c=0}h(j+k,b,c)N(j,k)q_jq_kq_bq_c.
\]

The three differentiated slots contribute equally because h is symmetric.
This proves the full energy identity and its time-integrated version.
The coefficient h is bounded, and all Fourier sums and differentiated
sums converge absolutely on smooth periodic states.

The initial state has Fourier support {0,-1,1}, but its PDE derivative
also has modes -2 and 2. Those modes contribute to the cubic differential
even though their initial amplitudes vanish. Both the manuscript's
quartic sum and the independent audit retain them. No Galerkin truncation
of the evolving PDE is used.

## Independent exact acceptance of the full rectangle

The three possible cubic denominator classes are

\[
3,\qquad 77/25-8\alpha/5,\qquad81/25-216\alpha/85.
\]

Their respective lower bounds on [0.9,1] are 3, 37/25 and 297/425. Direct
evaluation confirms the cubic energy formula and the rational endpoint
samples listed in the manuscript.

The audit additionally implements the original u PDE, rather than
importing the author's q-equation code or the grouped quartic numerators.
It calculates d(E2+E3)[F(u)] directly. After multiplication by the common
positive denominator, the derivative claim is a polynomial of alpha
degree at most 3 and theta degree at most 4. The two energy-comparison
polynomials have degrees at most (2,0) and (2,1). These degree bounds follow
because N and C are affine in alpha, each denominator is affine or
constant, and the full derivative contains only quadratic and quartic
homogeneous terms in theta.

At an unisolvent tensor grid, the audit compares this direct calculation
with the author's full Bernstein expansion. There are 34 exact rational
equalities across the three main claims and three denominator claims.
All equalities pass. Equality on the tensor grids, together with the
proved degree bounds, identifies the entire polynomials. Strict positivity
of every Bernstein coefficient therefore proves the full parameter
rectangle, rather than only the tested points.

The minimum derivative-certificate coefficient is

\[
6556769740535575157793/340000000000000000000000>0.
\]

At theta=1 the independently reproduced reaction-time derivatives are
22584614752777/1771200000000000 for alpha=0.9,
86098188114547/4039200000000000 for alpha=0.99, and
342070427657/15628800000000 for alpha=1.

The author's two replays and the independent audit replay all pass. Their
source bytes and the manuscript are bound in the accompanying hash record.

## Mathematical implication

The second-harmonic part of R4 has the helpful negative sign at this
family. The remaining quartic contributions exceed it and the linear
dissipation. Thus removing the complete cubic derivative does not by itself
create a globally decreasing energy. A time-window proof based on this
identity still needs control of the accumulated quartic remainder.

The result neither supplies a nonconvergent PDE trajectory nor rules out
such accumulated control. It precisely identifies an obstruction to the
canonical cubic cancellation strategy at fixed positive density bounds.
