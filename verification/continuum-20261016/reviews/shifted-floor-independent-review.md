# Independent review of shifted positive density-floor tests

Review type: independent collaborating-AI mathematical and arithmetic audit.
Scope: the one-dimensional normalized Keller–Segel model on the whole line, every positive growth rate, and global bounded classical solutions whose initial density belongs to BUC and has positive infimum. The conclusions are a pointwise signal lower bound and an eventual comparison rectangle. Entropy-coefficient acceptance and external mathematical review retain their own records.

## Verdict

The shifted adjoint formula, pointwise calibration, conservative interval evaluation, strict finite comparison chains, and smaller-parameter preservation pass this audit. The two fixed descriptors establish their stated scalar comparison rectangles. The free-boundary discussion describes equality conditions and a candidate construction; exact capacity attainment requires the stated matching and admissibility checks.

## Independent analytic reconstruction

Let L = D² + S D + P. On the shifted tail y = s − R, the nonnegative test is f = A y exp(−y) + B[exp(−y) − exp(−2y)]. Its mass is I = A + B/2. It is continuous at R, with derivative jump A + B. Thus f − f″ has smooth tail 2 A exp(−y) + 3 B exp(−2y) and Dirac mass −(A + B) at R. The proposed adjoint has the same continuity and derivative jump −(A + B), so (D² − S D + P)ψ = f − f″ holds distributionally.

Solving the two interface equations independently gives X + Y = t₁ + t₂ and p X + q Y = A + B − t₁ − 2t₂. Their unique solution is the displayed X, Y because q − p > 0. The coefficients t₁ and t₂ satisfy (1 + S + P)t₁ = 2A and (4 + 2S + P)t₂ = 3B. These identities, the jump, the origin coefficient C = −q X exp(−pR) − p Y exp(−qR), and the constant-profile identity below also reduced to exact zero in an independent symbolic calculation.

Integration by parts gives ∫ψLv = ∫f(v − v″) + Cv(0) − ψ(0)v′(0). The two outward derivatives have opposite signs, so averaging the two half-lines cancels the last term. The direct-sum Cauchy–Schwarz inequality uses the averaged squared norm N and therefore produces exactly [aI + Cv]₊²/N, with no missing factor of two. The independently integrated norm has the three interior terms and tail t₁² + t₁t₂ + t₂²/3 stated in the proof. Since the forcing is nonzero, N > 0.

For positive v, replacing C by a lower bound decreases the positive-part numerator, and replacing N by an upper bound decreases the quotient. Consequently the conservative interval calibration follows with the stated inequality direction even when C is negative.

Applying the adjoint identity to the constant profile gives I + C = P∫ψ. Weighted Cauchy–Schwarz yields (I + C)₊² ≤ P²N. The square remainder identity gives 1 − K = P² + c₀ ≥ P². Thus compatibility follows for the exact constants, and then for C₋ and N₊ by monotonicity. The replay additionally checks its exact rational margin.

## Scalar feedback and parameter interval

The function Fₐ(z) = Kz² + [aI + C₋z]₊²/N₊ is continuously differentiable and convex. The strict inequalities Fₐ(V) > V and Fₐ′(V) > 1 persist for a slightly smaller signal barrier. Scalar parabolic comparison therefore gives finite entry below V. The expanded density equation has carrying floor (1 − αV)/(1 − α); every strictly smaller positive proposed floor is reached after finite time. Positive infimum at finite starting times follows from the positive initial infimum and bounded reaction coefficients. The initial raw-square inequality and final upper-density inequality have the same strict-comparison interpretation. Each of the seven stages raises the established floor.

Compatibility implies Fₐ(v) ≤ v² whenever v ≥ a. The affine identity for the signal quadratic at α = θα₀, together with B(u²) ≥ v², preserves the same pointwise bound throughout 0 < α ≤ α₀. The lower density carrying value increases as α decreases when V > 1, while the upper density carrying value decreases when a < 1. The initial raw bound is preserved as well. Thus the complete endpoint rectangle is valid on the stated smaller-parameter interval.

Equality in the positive gain forces the density onto its floor on the positive-test tail and forces a common nonnegative Cauchy–Schwarz proportionality factor. For exact capacity equality, the discarded pointwise gradient term also requires v′(0) = 0. The four interior modes follow from the homogeneous operator and the two adjoint forcing modes. Matching, interior floor feasibility, tail boundedness, and all remaining equality conditions must hold for a capacity-attaining candidate. The lower-bound theorem requires no such equality construction.

## Arithmetic replay audit

The square-root bounds follow from integer square roots on the fixed dyadic grid. Each interval operation rounds outward. Positive Taylor terms enclose exp(x); after the retained term, successive tail ratios are bounded by x_upper/(n + 2), so the geometric-tail upper bound is valid. Reciprocal evaluation of negative exponentials preserves inclusion. Signed cross terms in N are handled by full interval multiplication. Both C and N are regenerated from descriptor parameters.

Both descriptors were independently replayed with all ten rejection controls. All seven stages, the initial strict comparison, compatibility, and terminal upper-density comparison pass. The minimum signal margins exceed 10⁻⁹ and the minimum density margins exceed 10⁻⁸. The computed C interval widths are below 2.81 × 10⁻⁴⁷ and the N widths below 4.94 × 10⁻⁴⁵. These decimal summaries describe exact positive rational margins stored in the receipts.

The archived zero-dual support audit was independently rerun and reproduced byte-identical output. Exactly two positive support points fall outside the new alpha = 183/200 rectangle. This establishes the geometric scope change recorded in the theorem.

The source's interval-containment diagnostics for the interface and constant-profile identities are supported by the exact analytic identities derived above. They are diagnostic checks, while the directed interval formulas supply the certified numerical inequalities.

## Provenance

The companion JSON binds the reviewed proof, replay source, fixed descriptors, and independently regenerated receipts by SHA-256. External independent mathematical review has status pending.
