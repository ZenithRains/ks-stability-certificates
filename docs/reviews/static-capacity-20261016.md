# Independent AI review of the static-comparison entropy ceiling

The stated mechanism has parameter ceiling `alpha < 183/200` for positive
joint entropy margins. This conclusion is accepted for raw square
initialization, arbitrary universal density-floor capacity comparisons,
the standard scalar density comparisons, and the complete convex entropy
class on the resulting rectangles. Finite comparison chains and their
limits are covered.

## Independent capacity calculation

The explicit two-segment density profile is nonnegative, even, and
nonincreasing away from zero. Its distributional slope jumps reproduce
the stated resolvent formula exactly. Normalization gives the prescribed
signal maximum, while heat convolution provides smooth admissible fields
with the same floor and maximum.

The original signal quadratic reduces by integration by parts to
`Q=U2-alpha*UV/2+3*alpha*V2/4-alpha*V_star^2/4`.
The independent verifier performs the integrals symbolically as Laurent
polynomials in `E=exp(-9/5)`, yielding degree-six numerators over a positive
degree-four denominator. An 80th-order Taylor enclosure and unrounded
Fraction interval evaluation establish

$$
Q_{183/200}<1044607/1000000<V_*-1/40000,
\qquad \partial_\alpha Q_\alpha<-9/100.
$$

The enclosure widths are below `1e-70`. This calculation uses no proposer
code and agrees with the separate rounded-interval integration of both
the original quadratic and its reduced formula. The strict gap and negative
slope survive one common smoothing on the entire alpha interval.

## Closure of the comparison mechanism

The raw-square equations imply `P>207/1000`, hence
`K<957151/1000000`. The raw density floor is therefore below
`138200/266747<a_star`, and its initial signal ceiling exceeds `V_star`.
The derivative signs used in these comparisons were checked explicitly.

For every floor at most `a_star`, the same smooth trial defeats a universal
inward signal reaction at `V_star`. Varying its amplitude gives a whole
open neighborhood with the same obstruction. This step resolves endpoint
issues in scalar crossing arguments and requires no continuity of a
proposed lower-bound function. The scalar density update then preserves
the floor barrier. Induction and limits preserve the obstructing pair.

The standard upper-density comparison leaves every generated rectangle
large enough to contain all 197 states of the independently verified zero
dual. Scaling the signal multiplier and potential coefficient by
`alpha_0/alpha` preserves a positive joint margin when descending to
`alpha_0`. The corrected multiplier derivative remains nonnegative. This
contradicts the fixed dual and proves the ceiling. The completed BV claim
follows from the established no-gap regularization theorem.

## Global contact and the retained Laplacian

The same descent preserves weak feasibility with a positive potential
coefficient. Strict interior dual kernels force the C1 density entropy to
vanish across equilibrium, and the two stated density tests impose
`G/c>=-1/128` and `G/c<=-1/96`. Thus positive-potential local contact
branches have no weak global extension throughout the stated mechanism.

For the smooth trial, `v_xx(0)=V_star-u(0)` and `u(0)<63/50`.
The exact signal evolution therefore points outward at its global maximum
for every `lambda>=9000`, with lower bound
`96322749/10000000000>0`. This establishes the stated static-barrier
corollary with the bare Laplacian retained. It concerns the instantaneous
vector field on admissible profiles; the long-time trajectory question
uses additional information.

All three canonical replay scripts were rerun successfully. The
[review manifest](../../verification/continuum-20261016/static-capacity/independent-review.json)
binds both mathematical notes, the separate calculation programs, their
receipts, this review, and the exact zero-dual data. External independent
review of the PDE framework remains pending.
