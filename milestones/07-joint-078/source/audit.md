# Research and verification record

## Result

The accepted theorem is chi/mu <= 39/50, equivalently mu >= 50 chi/39 = 1.282051282051... chi. It holds in arbitrary dimension and for every positive growth rate, in the already specified bounded classical solution class. The simple condition mu >= 1.3 chi is sufficient. The range 39/50 < chi/mu < 1 is not settled here.

## New mathematical input

The nonlinear signal multiplier is not a time-dependent auxiliary energy. Multiplying u-v=-Delta v by an increasing G(v), with G(1)=0, gives the nonnegative integrated term int G'(v)|grad v|^2. A joint pointwise inequality couples it to a convex density entropy. The former scalar operator inequality corresponds to the linear choice G(v)=alpha(v-1) followed by a supremum over all signal values. The new certificate permits nonlinear G and uses the actual signal interval.

## Proof audit

1. The model and scaling agree with the earlier notes.
2. The original signal square identity is reproduced directly; no new claim about its optimality is used.
3. Both signal and density comparison margins are strict rational square inequalities. The upper density carrying capacity is strictly below 23/5.
4. h(1)=h'(1)=0 and the second derivative equals one on both sides. No third-derivative matching is required.
5. h'' >= 1/100 and G' >= 1/200 hold on the complete continuous domains, certified rationally.
6. The density identity uses H=s h'-h and H'=s h''. The weight-flux error is exactly h(u) grad(phi).grad(v), vanishing quadratically at equilibrium.
7. The sign in int phi G(v)(u-v) is positive after integration by parts, with the additional boundary-weight term explicitly included.
8. G(1)=0 bounds the elliptic weight error by a small multiple of signal-gradient dissipation plus O(epsilon^2) times (v-1)^2. No weighted self-adjointness is assumed.
9. For smaller alpha the signal multiplier is multiplied by alpha/alpha_0. The joint polynomial is then a positive combination of the alpha_0 witness and R(s)>=0.
10. Uniform translated weighted entropy decay precedes the Hölder-ball conversion to uniform norm decay. No total mass or global L2 assumption is introduced.
11. All threshold calculations use exact rationals; the decimal 1.282051... is explanatory only.

## Exact certificate audit

The fixed coefficient file contains 45 integers with common denominator 10^10. The two density polynomials and G are reconstructed independently of any optimizer state. All eight triangular joint polynomials have nonnegative rational Bernstein coefficients after subdivision. The exact quadratic factor at equilibrium is removed algebraically. Combined with the three one-variable tests, there are eleven tests, 137 accepted pieces, and maximum depth 9.

The previous alpha=0.753 certificate was rerun successfully in a separate baseline directory before the new search. The new theorem does not depend on the previous optimized feedback polynomials or the previous scalar entropy.

## Numerical diagnostics and discarded proposals

Several floating-point proposals were rejected or reworked. In particular, a coarse-grid optimizer could exploit rapid variation near equilibrium; explicit local quadratic-form constraints were added. Another proposal failed convexity between mesh points. Neither proposal was accepted. The final fixed rational witness was accepted only after the full interval certificates passed.

A preliminary trapezoidal test crossing the C^2 join had a quadrature discrepancy of about 1e-6. Splitting the integral at all crossings u=1 reduced the independent weighted-identity discrepancy to about 2.1e-16. Separate one- and two-dimensional tests on each polynomial branch gave discrepancies below 2.1e-16. These checks are diagnostics, not substitutes for the rational certificate and analytic proof.

## Execution

No independent language-model subagents were invoked. Candidate coefficient searches used up to three local worker processes. Algebraic derivation, whole-space localization, rational certificate verification, and diagnostic Fourier tests were performed separately. No claim of external or multi-agent referee approval is made.

## Artifact checks

The amsart PDF compiles to seven pages. The final LaTeX log has no undefined references, overfull boxes, underfull boxes, or warnings. All pages were rendered with Poppler and inspected as a contact sheet, including the coefficient and certificate tables. The prior manuscripts were left unchanged.
