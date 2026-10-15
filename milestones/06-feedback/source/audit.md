# Mathematical and artifact audit

## Proof dependencies

1. The model, scaling, positive equilibrium, and all coefficients agree with the previous whole-space manuscript.
2. The initial cap kappa and density floor L are reproduced from the elliptic square identity.
3. The new signal comparison follows by applying B to a pointwise completed square with a convex function F_m. No weighted self-adjointness is assumed in this step.
4. The comparison for alpha<alpha_0 uses the affine dependence of Q_alpha on alpha, Jensen's inequality B(u^2)>=v^2, and the certified bound f<=alpha_0/2.
5. The scalar signal quotient is strictly increasing. Each rational trial cap lies strictly above its comparison equilibrium. This strictness propagates eventual density lower bounds in three finite stages.
6. Density comparison for all alpha<=alpha_0 uses V_j'>1, which makes (1-alpha V_j')/(1-alpha) decreasing in alpha. Positivity of finite-time spatial infima supplies the comparison initial values.
7. The entropy is C^2 at the join u=1. Its second derivative is positive; third derivatives need not match and are not used.
8. The elliptic quadratic estimate is proved directly with exponential weights. Its error is O(epsilon^2), and the flux localization error contains h(u).
9. The coefficient gap 1-alpha/gamma>=1/7531 absorbs the localization errors for each fixed positive growth rate.
10. Uniformly translated weighted entropy decay and positive-time spatial Hölder bounds give uniform exponential convergence. Bessel-kernel L1 bounds give the signal W^{1,infinity} norm.

## Exact acceptance checks

- Signal polynomial: degree 14. The Hamilton–Jacobi residual has degree 28.
- Density entropy: degree 18 below equilibrium. The factored scalar dissipation residual has degree 34.
- All seven polynomial inequalities passed independent rational Bernstein subdivision.
- All three feedback margins exceed 1/100000 in exact arithmetic.
- The initial floor comparison was reduced to a strict rational square inequality.
- The high-density entropy branch was verified exactly using log(s)<=s-1.
- No discretized PDE solution or floating-point optimization state is an input to the proof certificate.

## Separate method-obstruction checks

- At alpha=7533/10000, the pair m=969/2500 and V=(1-beta m)/alpha satisfies the optimal static signal and density comparison restrictions.
- The elementary feedback expression is enclosed between -0.0056 and -0.0055 by rational interval arithmetic.
- A forward-supporting-line recursion valid for every convex candidate entropy violates its necessary discriminant condition at x=61197/100000, before the required endpoint 0.6124.
- This excludes the specified static comparison plus scalar resolvent-entropy closure there. It does not produce an unstable PDE solution or exclude coupled/time-integrated energies.

## Exploratory numerics

The two-scalar crossing is approximately alpha=0.753207044466, reciprocal approximately 1.327656196722. These are numerical locations, separate from the rational theorem and exclusion certificates.

Periodic checks in one and two dimensions, at lambda=1 and 10000, compare the original PDE entropy derivative against the derived identity. The largest relative discrepancy was about 1.21e-6 at the stated resolutions. All sampled signal margins were positive. These tests check algebra and conventions; they do not replace the exact proof.

## Build and presentation

- Native amsart, 11 pt, English mathematical exposition, author Ruiyi Zhang.
- Eight pages; no unresolved references and no overfull/underfull boxes in the final log.
- All eight pages rendered through pdftoppm and inspected as a contact sheet; the coefficient page was inspected separately at full rendered size.
- Original manuscripts retained unchanged.

## Execution

No independent language-model subagent was available or launched. Candidate searches ran in four Python worker processes. Exact proof certificates were run separately with frozen coefficients. The artifact is a research proof with reproducible checks; it has not undergone an external referee review.
