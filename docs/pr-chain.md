# Pull request history

PR #1–#15 were merged into `main` in order on 2026-10-15 with merge commits.
They were initially stacked on the preceding historical branch; each was then
retargeted to `main` before merging. The original per-step sources and PRs remain
available. The ordering policy is in [history/README.md](../history/README.md).

| Step | Pull request | Research increment |
| --- | --- | --- |
| 00 | [PR #1](https://github.com/ZenithRains/ks-stability-certificates/pull/1) | known small-growth stability under mu > chi |
| 01 | [PR #2](https://github.com/ZenithRains/ks-stability-certificates/pull/2) | test six KL entropies against an explicit positive state |
| 02 | [PR #3](https://github.com/ZenithRains/ks-stability-certificates/pull/3) | discover the signal square and dimension-sensitive comparison |
| 03 | [PR #4](https://github.com/ZenithRains/ks-stability-certificates/pull/4) | retain the negative-power pairing and reject ratio monotonicity |
| 04 | [PR #5](https://github.com/ZenithRains/ks-stability-certificates/pull/5) | arbitrary-growth stabilization below alpha_* = 0.7199968667... |
| 05 | [PR #6](https://github.com/ZenithRains/ks-stability-certificates/pull/6) | optimize the scalar entropy to alpha <= 3/4 |
| 06 | [PR #7](https://github.com/ZenithRains/ks-stability-certificates/pull/7) | feed the density floor back into the signal and reach 0.753 |
| 07 | [PR #8](https://github.com/ZenithRains/ks-stability-certificates/pull/8) | introduce a nonlinear elliptic multiplier and reach 0.78 |
| 08 | [PR #9](https://github.com/ZenithRains/ks-stability-certificates/pull/9) | certify Fourier obstructions and second-harmonic feedback |
| 09 | [PR #10](https://github.com/ZenithRains/ks-stability-certificates/pull/10) | retain the Hessian trace and reach alpha <= 0.80 in d <= 4 |
| 10 | [PR #11](https://github.com/ZenithRains/ks-stability-certificates/pull/11) | refine the joint certificates to 0.781 and 0.805 |
| 11 | [PR #12](https://github.com/ZenithRains/ks-stability-certificates/pull/12) | prove short-period contraction and disprove density-signal cone invariance |
| 12 | [PR #13](https://github.com/ZenithRains/ks-stability-certificates/pull/13) | prove finite-time entry for arbitrary-amplitude slowly varying data |
| 13 | [PR #14](https://github.com/ZenithRains/ks-stability-certificates/pull/14) | enter from a small signal and admit large fine oscillations |
| 14 | [PR #15](https://github.com/ZenithRains/ks-stability-certificates/pull/15) | freeze the checker after reconstructing the research history |

The Fourier branch is interleaved by preserved artifact time. The core coefficient
thread is alpha_* near 0.7199969 -> 0.75 -> 0.753 -> 0.78 -> 0.781. The separate
d<=4 track is 0.80 -> 0.805. Later alpha<1 results have scale or entry hypotheses.

The original bulk-upload commit 10bbe3b7a06a94237e08dab4961daef0679485e7 is
retained in ancestry. PR #1's current diff contains the literature starting point.
Git author dates record the actual reconstruction and merge times.

## Verification status

The 16 historical replay checks and 22 tests passed locally. The consolidated
checker certifies 22 continuous-domain inequalities on 390 subrectangles for
the two strongest coefficient witnesses. All 112 original source hashes match.
The [AI analytic review](reviews/pde-20261015.md) completes the per-PR
rederivation. External independent mathematical review has status `pending`.

PR #15 established the initial consolidated checker. The
[first main-branch self-check](https://github.com/ZenithRains/ks-stability-certificates/actions/runs/38696438151)
passed at commit `98afcca15b2700bdbf246c75986ef2a64877a963` and verified the
implementation and witnesses. Coefficient PRs use the checker frozen in their
base commit. [PR #17](https://github.com/ZenithRains/ks-stability-certificates/pull/17)
records the AI analytic review; [PR #18](https://github.com/ZenithRains/ks-stability-certificates/pull/18)
provides the project introduction and contribution entry points.

## Kernel research continuation

[PR #25](https://github.com/ZenithRains/ks-stability-certificates/pull/25) refines the one-dimensional endpoint from `9/10` to `4501/5000` under the established one-dimensional contract. The new coefficient record preserves the earlier witness and supplies a fresh exact cover and a separate standard-library `Fraction` replay.

[PR #26](https://github.com/ZenithRains/ks-stability-certificates/pull/26) establishes the separately reviewed radial Bessel calibration contract, exact moment/integral verifier and trusted-base workflow. [PR #27](https://github.com/ZenithRains/ks-stability-certificates/pull/27) adds fixed witnesses at `83/100` for dimensions at most three and `409/500` for dimensions at most four. The research paths ran in parallel; these PR numbers record the actual review and integration order.

[PR #28](https://github.com/ZenithRains/ks-stability-certificates/pull/28) advances the same frozen one-dimensional kernel-square contract to `901/1000`, preserving the `9/10` and `4501/5000` witnesses. Exact Bernstein verification and separate Fraction reconstruction pass all 277 covering leaves.

[PR #29](https://github.com/ZenithRains/ks-stability-certificates/pull/29) establishes the positive-potential contract and verifier with a complete localized-energy proof and separate AI reviews. [PR #30](https://github.com/ZenithRains/ks-stability-certificates/pull/30) supplies the one-dimensional `91/100` C² witness: eleven conditions, 196 exact covering leaves and a separate Fraction reconstruction.

[PR #31](https://github.com/ZenithRains/ks-stability-certificates/pull/31) records the old one-dimensional entropy mechanism's exact `91/100` ceiling, the sharp dimension-uniform signal constant, and primary-source attribution for the radial and positive-potential methods.

## Project and verification continuation, PRs 16–24

| PR | Increment |
| --- | --- |
| [#16](https://github.com/ZenithRains/ks-stability-certificates/pull/16) | Publish the verified v0.1.0 reconstruction snapshot |
| [#17](https://github.com/ZenithRains/ks-stability-certificates/pull/17) | AI analytic audit of research PRs 1–15 |
| [#18](https://github.com/ZenithRains/ks-stability-certificates/pull/18) | Explain the project, goal, provenance and contribution path |
| [#19](https://github.com/ZenithRains/ks-stability-certificates/pull/19) | State project information directly and add citation metadata |
| [#20](https://github.com/ZenithRains/ks-stability-certificates/pull/20) | Default English README with a complete Chinese edition |
| [#21](https://github.com/ZenithRains/ks-stability-certificates/pull/21) | Exact joint-entropy endpoints 0.7815 and 0.806 |
| [#22](https://github.com/ZenithRains/ks-stability-certificates/pull/22) | Separate one-dimensional kernel-square contract and verifier |
| [#23](https://github.com/ZenithRains/ks-stability-certificates/pull/23) | One-dimensional fixed witness at 0.9 |
| [#24](https://github.com/ZenithRains/ks-stability-certificates/pull/24) | Exact function-class ceilings for the original comparison rectangles |

## Further kernel and density-floor research

[PR #32](https://github.com/ZenithRains/ks-stability-certificates/pull/32) refines the established three-dimensional radial calibration and joint entropy to `21/25=0.84`. The degree-sixteen rational calibration uses the existing contract, and all 199 exact cover leaves pass a separate Fraction reconstruction.

[PR #33](https://github.com/ZenithRains/ks-stability-certificates/pull/33) establishes the separately reviewed odd-dimensional Bessel kernel contract, exact verifier, eight controls and trusted-base workflow. [PR #34](https://github.com/ZenithRains/ks-stability-certificates/pull/34) adds its fixed records at `33/40` through dimension five, `81/100` through dimension seven and `403/500` through dimension nine. All three complete covers and exact kernel moments pass separate Fraction reconstruction.

[PR #35](https://github.com/ZenithRains/ks-stability-certificates/pull/35) establishes the separately reviewed positive-floor and C1 piecewise entropy contract, verifier and ten controls. [PR #36](https://github.com/ZenithRains/ks-stability-certificates/pull/36) supplies the one-dimensional `73/80=0.9125` witness: seven strict floor stages, 303 complete-domain conditions and 846 exact covering leaves. Independent Fraction reconstruction verifies the aggregate adjoint, every stage, all piecewise primitives and the complete cover.

[PR #37](https://github.com/ZenithRains/ks-stability-certificates/pull/37) advances the established three-dimensional radial track from `21/25` to `169/200=0.845`. The fixed degree-sixteen calibration and C2 entropy use the unchanged radial contract; all eleven conditions and 228 exact leaves pass separate Fraction reconstruction.

[PR #38](https://github.com/ZenithRains/ks-stability-certificates/pull/38) attributes the density-floor and piecewise entropy construction to its precise primary precedents and proves the exact static-floor feedback barrier near `0.95315084229844`. An explicit positive-density trial, smooth approximation and exact cubic isolation establish its scope; the bound concerns that static scalar comparison mechanism.

[PR #39](https://github.com/ZenithRains/ks-stability-certificates/pull/39) proves a conditional dimension-dependent positive-potential criterion using a nonnegative concave signal weight and the Bochner trace estimate. It also proves a nonnegative-curvature entropy extension with whole-space localization, records exact Fourier identity checks and preserves the corrected constant-shift diagnostic. The accepted coefficient endpoints retain their values.

## Continuous entropy limit research

[PR #40](https://github.com/ZenithRains/ks-stability-certificates/pull/40) formulates globally normalized continuous entropy optimization, proves compact completed-BV existence and strong value duality, and gives a two-sided convergent hierarchy under explicit regularity caps. It introduces exact continuous-kernel and Bernstein-mesh research replay with rejection controls and separate AI review. The established coefficient acceptance programs retain their contracts.

[PR #41](https://github.com/ZenithRains/ks-stability-certificates/pull/41) proves global negative-power and adjoint entropy obstacles, eliminates the multiplier by ordered envelopes, and derives contact ODEs with genuine local Puiseux branches. Whole affine-tail conditions provide endpoint data for global shooting. Symbolic and exact rational checks accompany separately hash-bound AI analytic reviews.

[PR #42](https://github.com/ZenithRains/ks-stability-certificates/pull/42) adds fixed normalized primal and continuous-kernel dual bounds. On the established `73/80` rectangle, `0.0000595277 <= P_reg <= 0.000346185406203`; the selected `183/200` rectangle has upper `2.4635e-11`. A new degree-four `73/80` witness passes the established piecewise contract; finer meshes use the research replay established in PR #40. Separate Fraction implementations verify every full cover, normalization and kernel bound.

[PR #43](https://github.com/ZenithRains/ks-stability-certificates/pull/43) turns the selected `183/200` positive-potential rectangle upper into an exact zero optimum. Correcting its smallest-density support to the characteristic line yields a 180-state rational certificate, accepted by both established continuous-kernel replays. The proof identifies support-containment scope and extends the obstruction to larger coefficients on the same containing rectangles.

[PR #44](https://github.com/ZenithRains/ks-stability-certificates/pull/44) closes the continuous regular-to-BV value gap on every fixed rectangle for every `0<alpha<1`. Coupling the density resolvent at `alpha*epsilon` with the signal resolvent at `epsilon` creates a positive quadratic buffer. Explicit full-joint estimates, a repaired potential coefficient and normalization control preserve every positive margin under regularization. The finite atomic upper hierarchy consequently converges to the original regular optimum.

[PR #45](https://github.com/ZenithRains/ks-stability-certificates/pull/45) advances the established one-dimensional piecewise-entropy endpoint to `4563/5000=0.9126`. The new seven-stage floor descriptor and nineteen/fourteen degree-four intervals pass the unchanged checker: 303 conditions, 609 complete leaves, depth 11. Separate Fraction programs reconstruct every floor stage, polynomial and cover, together with the exact normalized margin `5541/400000000`.

[PR #46](https://github.com/ZenithRains/ks-stability-certificates/pull/46) constructs a complete weak central-density strip by following an explicit upper-signal contact envelope and detaching into a quadratic zero-modified-gradient continuation. A linear lower multiplier satisfies the adjoint necessary bound. The note also proves a sharper necessary junction cut and negative-power hinge test; fifteen symbolic identities and a separate AI proof review accompany the formulas.

[PR #47](https://github.com/ZenithRains/ks-stability-certificates/pull/47) classifies every finite positive single-upper-fiber entropy annihilator and explains the singular adjoint normalization limit. Combining the axis obstacle with that fiber yields a stronger entropy-free signal envelope, a finite scalar-maximum reduction and improved analytic normalized-margin bounds. Eight exact coefficient identities, three scalar-maximum examples and five rational margin bounds accompany the independent review. These analytic paths were researched in parallel; PR order records integration.

[PR #48](https://github.com/ZenithRains/ks-stability-certificates/pull/48) advances the established one-dimensional piecewise-entropy endpoint to `9127/10000=0.9127`. The nineteen/fourteen degree-four witness passes the unchanged checker: 303 conditions, 678 complete leaves and depth 13. Independent Fraction reconstruction verifies the seven-stage floor, every primitive and cover, the normalized margin `41813/5000000000`, and nine rejection controls.

[PR #49](https://github.com/ZenithRains/ks-stability-certificates/pull/49) advances the established one-dimensional piecewise-entropy endpoint to `1141/1250=0.9128`. The nineteen/fourteen degree-four witness passes the unchanged checker: 303 conditions, 905 complete leaves and depth 14. Independent Fraction reconstruction verifies the seven-stage floor, every primitive and cover, the normalized margin `12651/5000000000`, and nine rejection controls.

[PR #50](https://github.com/ZenithRains/ks-stability-certificates/pull/50) derives a shifted positive-test adjoint calibration and certifies sharper scalar comparison rectangles at `913/1000` and `183/200`. Rational interval arithmetic encloses the algebraic and exponential constants, verifies seven strict feedback stages and ten rejection controls for each endpoint, and proves smaller-parameter compatibility. A separate analytic audit checks the distributional interface and two-half-line identity. The archived `183/200` zero dual has two positive support states outside the new rectangle. This research increment establishes comparison bounds for subsequent entropy certificates.

[PR #51](https://github.com/ZenithRains/ks-stability-certificates/pull/51) proves a sharp all-period sign criterion for mixed elliptic correlations in every dimension and a pointwise absorption theorem for the one-dimensional positive-potential criterion. The transformation preserves positive-margin feasibility in the full multiplier class; its normalization increment is explicit. Two exact frequency counterexamples, nine rational identity checks and an independent analytic review establish the result and its scope.

[PR #52](https://github.com/ZenithRains/ks-stability-certificates/pull/52) proves finite-piece completeness for the full fixed-rectangle entropy problem. Shared logarithmic tangent slopes, a slow cutoff and monotone interpolation preserve every positive regular margin up to arbitrarily small loss. Piecewise constant density curvature and piecewise affine corrected signal derivative suffice. Rationalization preserves exact normalization. The result completes the equality of finite-piece, regular, absolutely continuous and BV supremal values; exact algebra checks and a separate AI proof review accompany it.

[PR #53](https://github.com/ZenithRains/ks-stability-certificates/pull/53) settles the shifted `183/200` rectangle with an exact 197-state zero dual. Strict density-kernel signs force every weak C1 global entropy to be flat across equilibrium; two rational test states force the potential coefficient to zero. A fiber inequality and Gronwall continuation extend the flat interval almost to both density boundaries. A two-piece quadratic entropy attains the zero optimum. Frozen dual replays, a separate hinge reconstruction and a hash-bound AI analytic review establish the result.

[PR #54](https://github.com/ZenithRains/ks-stability-certificates/pull/54) proves a universal `183/200` ceiling for the specified static comparison and full entropy pipeline. A two-segment nonnegative density yields a strict signal-capacity gap at the dual barrier; exact rational interval integration and a separate symbolic-integral implementation verify it. A rational raw-floor bound and scalar-feedback induction keep every generated rectangle above the dual support threshold. Parameter descent extends the entropy obstruction to every larger coefficient below one. The proof states the initialization and comparison rules explicitly.

[PR #55](https://github.com/ZenithRains/ks-stability-certificates/pull/55) establishes exact positive full-rectangle entropy margins on shifted comparison rectangles at `0.9129` and `0.91295`. The normalized margins are respectively `70001/10000000000` and `21113/10000000000`, with 1,025 and 1,138 complete Bernstein leaves. Independent polynomial reconstruction verifies every cover and the separately certified comparison descriptors. These research bounds narrow the static-comparison entropy limit to `[0.91295,0.915]`; the frozen PDE coefficient record remains `0.9128`.

[PR #56](https://github.com/ZenithRains/ks-stability-certificates/pull/56) settles positive feasibility on the specified shifted `913/1000` rectangle. A fixed degree-twelve entropy has normalized margin `2047/2500000000`, positive potential coefficient and strictly positive density and multiplier shape controls. All 270 chart conditions pass on 1,129 complete Bernstein leaves at depth 18. The preceding research replay and independent direct-joint reconstruction verify the witness, twelve malformed-input controls pass, and the existing PR50 floor descriptor matches exactly. Combined with the 461-state upper bound, this brackets the continuum optimum between `0.0000008188` and `0.000173943405665`. The static-comparison method boundary is now in `[0.913,0.915]`.

[PR #57](https://github.com/ZenithRains/ks-stability-certificates/pull/57) proves quantitative positive-margin stability under coefficient and comparison-rectangle perturbations. A mass-preserving affine transport and explicit derivative bounds yield relative openness. Finite strict shifted-calibration chains, with their proved smaller-coefficient reuse, have a single open upper endpoint. If a strict comparison chain survives at that endpoint, its entropy optimum is zero. An exact continuation to `0.91300000001` retains margin `1/1250000`; seven comparison stages, ten rejection controls and 1,120 complete entropy leaves pass independent replay.

[PR #58](https://github.com/ZenithRains/ks-stability-certificates/pull/58) lowers the specified static-comparison and unrestricted entropy ceiling from `0.915` to `0.914`. A two-segment density has a rigorously positive capacity gap exceeding `9/100000000`, uniformly for larger coefficients. A new 269-state exact zero dual lies in every generated rectangle. Strict density-kernel signs and two rational test states force every weak global C1 entropy to have zero potential coefficient. Independent interval integration, direct joint-kernel reconstruction and scalar feedback checks verify the obstruction.

[PR #59](https://github.com/ZenithRains/ks-stability-certificates/pull/59) constructs a strict global entropy at `alpha=0.91301` on a newly certified shifted rectangle. The exact normalized margin is `611/250000000`, with positive potential coefficient and strictly positive shape controls. Degree-twelve polynomials on 21 density pieces and 15 signal pieces pass 319 full-domain chart conditions on 1,241 complete leaves at depth 12. Independent direct-joint reconstruction, seven comparison stages, ten floor rejection controls and twelve structure controls pass. Parameter openness and the preceding ceiling place the finite strict-chain endpoint in `(0.91301,0.914]`.

## Dynamics of states that defeat static criteria

[PR #62](https://github.com/ZenithRains/ks-stability-certificates/pull/62), the [finite-time Fourier recovery](../theory/finite-time-fourier-recovery.md)
follows the explicit positive periodic state from milestone 08 under the full
PDE at `alpha=0.9`, `lambda=100`. Its initially increasing unweighted
quadratic energy decreases throughout `[0.015,0.05]` and falls below half its
initial value by `t=0.05`. Rational space-time residual bounds and an analytic
PDE error inequality control the entire Fourier series. A separate AI review
rederives the estimates and independently reconstructs the initial derivatives.

[PR #63](https://github.com/ZenithRains/ks-stability-certificates/pull/63) extends the finite-time certificate to `alpha=0.99`, `0.999`, and every coefficient in `[1-10^-16,1]`, with `lambda=100` on the circle of length pi. A normalized H1 neighborhood starts with increasing quadratic energy, has a certified decreasing interval by `t=0.02`, and has net contraction by one half at `t=0.05`. Uniform finite-time bounds, parameter forcing and initial errors are included in the exact full-PDE replay.

[PR #64](https://github.com/ZenithRains/ks-stability-certificates/pull/64) differentiates the actual static-capacity obstruction along the PDE. Exact interval integration establishes a negative initial reaction-gap derivative throughout `[0.914,1]` at large growth rates. A corrected nonlocal cross term identifies a transverse zero-gap boundary and a local finite-exit theorem. Separately labeled smoothed periodic simulations explore fixed-profile stopping times.

[PR #65](https://github.com/ZenithRains/ks-stability-certificates/pull/65) adds the [Jensen lifetime theorem](../theory/jensen-bad-state-lifetime.md), [moment-generator obstruction](../theory/mean-variance-generator-obstruction.md), and [time-scale constraints](../theory/dynamic-lifetime-constraints.md). Jensen growth can last any prescribed reaction-time interval when the lower bound and growth rate vary. Reverse-KL growth can coexist with stationary mean and variance at the initial time, including a fixed-floor construction. Separate AI reviews and exact independent programs verify the constructions. These branches were researched in parallel; PR order records integration.

## Uniform local entry and changing growth episodes

The interrupted October 16 candidates were reconstructed and extended on
October 26. These branches were researched in parallel; the following
order records their reviewed integration.

[PR #66](https://github.com/ZenithRains/ks-stability-certificates/pull/66)
proves a [local uniform-norm attraction ball](../theory/endpoint-local-basin.md)
on the whole space and arbitrary flat tori, with constants uniform for
alpha in [0,1] at each fixed growth rate and dimension. The proof estimates
the actual convolution kernel and closes the full nonlinear equation.
An explicit one-dimensional specialization has two exact scalar replays.

[PR #67](https://github.com/ZenithRains/ks-stability-certificates/pull/67)
improves [signal-to-density entry](../theory/square-root-signal-entry.md)
to D sqrt(eta) after time sqrt(eta). Bounded signal velocity keeps its
gradient small during the waiting interval. Together with #66, zero
liminf signal deviation implies exponential stabilization for bounded
trajectories through alpha one.

[PR #68](https://github.com/ZenithRains/ks-stability-certificates/pull/68)
derives the unique symmetric cubic correction that cancels the entire
cubic energy derivative. Its [complete quartic remainder](../theory/cubic-normal-form-obstruction.md)
still gives strict growth on a fixed positive family throughout a
two-parameter rectangle. Rational Bernstein checks and an independent
original-PDE reconstruction include all generated harmonics.

[PR #69](https://github.com/ZenithRains/ks-stability-certificates/pull/69)
constructs a [growing and accelerating signal maximum](../theory/accelerating-signal-peak.md)
using one smooth positive whole-line initial profile for all
alpha in [0.914,1] and lambda >= 3000. Exact interval signs and an
analytic heat-smoothing argument retain the complete diffusion terms.

[PR #70](https://github.com/ZenithRains/ks-stability-certificates/pull/70)
proves [zero-diffusion stationary rigidity and a finite-growth curvature cost](../theory/steady-rigidity-and-curvature.md).
A nonconstant positive periodic steady state at alpha<1 must have
relative Laplacian at least lambda(1-alpha)^2/alpha. Shared density and
signal maxima and minima force a constant stationary state.

[PR #71](https://github.com/ZenithRains/ks-stability-certificates/pull/71)
locates a true [zero-velocity signal boundary with positive acceleration](../theory/outward-signal-boundary.md).
For alpha=0.914 and every lambda >= 3000, nearby smooth initial states
have signal maxima that first decrease and then increase. This is one
actual entry into growth in a common positive bounded state class.

[PR #72](https://github.com/ZenithRains/ks-stability-certificates/pull/72)
derives [exact Jensen/log-gradient cancellation](../theory/log-gradient-compensation.md)
and a fixed-weight obstruction. At local reaction balance the derivative
of a density-only gradient weight vanishes from the production coefficient.
A real elliptic background and high-frequency perturbations then give
growth for every positive weight fixed independently of the growth rate.
Independent jet algebra and an analytic review verify the construction.

Each increment has a separate AI mathematical review. The general-data
coefficient record and external independent PDE review status retain
their previously stated scopes. The [research package](../verification/dynamics-20261026/README.md)
provides reproduction commands and source-byte checks.


## Time-window and material-coordinate increments, 2026-10-26

The following branches were researched in parallel. PR numbers record the review and integration order.

[PR #74](https://github.com/ZenithRains/ks-stability-certificates/pull/74) turns the exact logistic total-mass balance into a periodic time-window entry certificate in every dimension. It proves equivalence with recurrence of mean density to one and quantifies the persistent mean deficit required by nonconvergence.

[PR #75](https://github.com/ZenithRains/ks-stability-certificates/pull/75) proves a whole-line counterpart using two coarse mass observations. An exact taxis stress identity gives an R^-2 localization error; temporal signal control synchronizes the estimate at one terminal time.

[PR #76](https://github.com/ZenithRains/ks-stability-certificates/pull/76) derives exact two-branch logistic barriers with density–signal mismatch as input. Its window-entry waiting time is independent of the upper bound and has the necessary logarithmic order in the inverse lower bound. Positive mismatch occupation and a spatially witnessed entire-trajectory reduction identify the remaining global obstacle.

[PR #77](https://github.com/ZenithRains/ks-stability-certificates/pull/77) extends the fixed-gradient-weight obstruction to every positive C2 joint density–signal weight. A smooth background fixes both the local density reaction and signal velocity at zero, preserving positive gradient production for each fixed alpha in [0.9,1).

[PR #78](https://github.com/ZenithRains/ks-stability-certificates/pull/78) derives exact gradient damping in material coordinates. The flow Jacobian gives a history weight; the logistic-surplus representation at zero density diffusion and all finite-diffusion corrections are stated separately.

Each mathematical increment has an independent AI review and exact algebraic replay. External PDE review remains a separate stage. The [research index](../verification/dynamics-20261026-r11/README.md) gives the full scope and commands; its primary-source audit compares the relevant existing methods.
