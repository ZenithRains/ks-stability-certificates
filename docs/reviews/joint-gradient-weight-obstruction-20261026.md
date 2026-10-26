# Independent review: fixed joint density–signal gradient weights

Date: 2026-10-26. Reviewer: a separate AI agent, working from the complete
PDE and the proposed statement. External independent PDE review remains
separate.

## Result

**Passed.** The argument proves, for every fixed alpha in [0.9,1), that
every positive C2 weight W(u,v), fixed independently of the growth rate
and defined on a neighborhood of the stated density–signal rectangle,
admits smooth whole-line data on which J plus the weighted logarithmic
gradient energy initially increases at some finite growth rates.

The conclusion is an obstruction for this family of instantaneous
functionals. It asserts neither a nonconvergent solution nor a lower
bound on the duration of entropy growth.

## Independent checks

1. I rederived the complete weighted identity before integration by parts.
   The signal derivative in its principal coefficient is the **full**
   derivative, including epsilon(v-u). With that convention, the remaining
   diffusion expression has precisely one half of W_v(v-u)z^2. Treating
   the signal derivative as its zero-diffusion part while retaining this
   expression would lose a term; the manuscript uses the correct convention.

2. I reconstructed the step-profile signal velocity directly from the
   split Green-kernel integrals of u^2 and u v_x. Its exact expression
   agrees with the manuscript. The negative sign at L=1/4 follows from
   a decreasing rational quadratic on [0.9,1]. The positive small-L sign
   requires alpha<1, and the statement makes that restriction explicit.

3. The smoothing is valid in the order specified. A fixed smooth cutoff
   is first selected to retain the negative sign at L=1/4. Varying its
   scale then produces a positive sign near zero. The adjustable constant
   floor enforces v(0)=2-1/alpha exactly throughout. The cutoff preserves
   an open density plateau and even monotonicity. The intermediate value
   theorem therefore supplies a genuine smooth background satisfying both
   local reaction balance and zero signal velocity at its center.

4. At that center, both weight-derivative contributions vanish and the
   surviving coefficient is (4 alpha-3)W(2,2-1/alpha)>0. Continuity makes
   it positive on a small fixed interval. The oscillatory amplitude is
   then fixed sufficiently small **before** sending the frequency to
   infinity. The nonlocal signal velocity changes by O(amplitude), with
   no unjustified claim that the quadratic oscillatory average vanishes.

5. The positive gradient contribution has order N^2. With epsilon=N^-4,
   every diffusion term is O(1). The primitive in equation (14) gives a
   frequency-independent bound on the transport cross term. All remaining
   whole-line integrals are controlled by the common compact support of
   the density excess and the exponential tails of its signal. These
   tail bounds also justify the whole-line Jensen identity and its finite
   initial derivative.

6. The fixed density–signal rectangle, positivity, and nonnegativity of
   the obstructed functional are all preserved. The frequency threshold
   may depend on alpha and W. A uniform threshold up to alpha=1 is not
   claimed or implied.

## Reproduction

`independent_corrector_checks.py --joint-only` performs seven independent
exact checks using rational Laurent polynomials and formal spatial jets.
It starts from the full differentiated functional and verifies the complete
identity modulo an explicitly reconstructed spatial derivative. It also
checks the step-profile integral and the rational strict-sign bounds.

The receipt binds the reviewed source bytes by SHA256. These finite checks
verify the algebra; the analytic construction and PDE interpretation are
covered by the review above.
