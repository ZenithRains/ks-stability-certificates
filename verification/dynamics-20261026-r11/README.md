# Time-window entry and material-coordinate damping

Date: 2026-10-26. These five increments were researched in parallel.
Their PR numbers record review and integration order.

| Increment | Established result | PR |
| --- | --- | --- |
| [Periodic total-mass windows](../../theory/periodic-mass-window-entry.md) | Two total-mass observations give an exact weighted squared-error average. A small value yields entry on every fixed rectangular flat torus. Nonconvergence requires a persistent mean deficit. | [#74](https://github.com/ZenithRains/ks-stability-certificates/pull/74) |
| [Whole-line local mass windows](../../theory/localized-mass-window.md) | An exact taxis stress identity gives an R^-2 localization error. Two coarse mass observations control terminal signal error and certify entry. | [#75](https://github.com/ZenithRains/ks-stability-certificates/pull/75) |
| [Mismatch windows and entire trajectories](../../theory/mismatch-window-and-entire-reduction.md) | A small time integral of the density–signal mismatch gives entry in any dimension. Exact logistic relaxation gives a waiting time independent of the density ceiling. Nonconvergence forces positive occupation time and a nonconstant entire-trajectory witness. | [#76](https://github.com/ZenithRains/ks-stability-certificates/pull/76) |
| [Fixed joint gradient weights](../../theory/joint-gradient-weight-obstruction.md) | For each fixed alpha in [0.9,1), every fixed positive C2 weight W(u,v) admits smooth positive data with growing Jensen plus weighted log-gradient energy at some finite growth rates. | [#77](https://github.com/ZenithRains/ks-stability-certificates/pull/77) |
| [Material-coordinate damping](../../theory/material-coordinate-damping.md) | The flow Jacobian gives exact (1-alpha)u gradient damping. The history weight, signal cross term, and full finite-diffusion corrections are explicit. | [#78](https://github.com/ZenithRains/ks-stability-certificates/pull/78) |

The first three results are trajectory entry criteria. They quantify the
budget that a nonconvergent solution must maintain; establishing a
contradictory upper budget remains the general-data problem. The fourth
result constrains a specified family of fixed weights. The fifth gives
an exact history-dependent alternative and identifies its remaining terms.
The general-data coefficient record remains 0.9128 in dimension one.

## The shortest entry criterion

Use physical time, a fixed growth rate lambda, a trajectory lower bound
0<a<=1, and the previously proved local-basin radius delta. Put

\[
T=\lambda^{-1}\log\left(2+\frac1{a(\sqrt{1+\delta}-1)}\right).
\]

If one window satisfies

\[
\int_s^{s+T}\|u(t)-v(t)\|_\infty\,dt
\le\frac{\log(1+\delta)}{2\lambda},
\]

the density enters that basin and converges exponentially. The criterion
is uniform over alpha in [0,1] under the stated positive bounded trajectory
hypotheses. Its waiting time is independent of the finite density ceiling.
Spatially constant logistic solutions show that its logarithmic dependence
on 1/a has the necessary order.

## Replay

All programs use the Python standard library. Run from the repository root:

```sh
python verification/dynamics-20261026-r11/window/check_mass_window.py
python verification/dynamics-20261026-r11/reviews/check_windows_independently.py --scope periodic
python verification/dynamics-20261026-r11/localized-window/check_window_algebra.py
python verification/dynamics-20261026-r11/reviews/check_windows_independently.py --scope localized
python verification/dynamics-20261026-r11/entire/verify_mismatch_identities.py
python verification/dynamics-20261026-r11/corrector/verify_joint_weight.py --joint-only
python verification/dynamics-20261026-r11/reviews/independent_corrector_checks.py --joint-only
python verification/dynamics-20261026-r11/corrector/verify_joint_weight.py --material-only
python verification/dynamics-20261026-r11/reviews/independent_corrector_checks.py --material-only
python verification/dynamics-20261026-r11/check_bundle_hashes.py
```

The finite replays check exact algebra, rational Fourier identities and
complete series-tail bounds. Separate independent AI reviews cover the
analytic PDE implications, smoothing, comparison, parameter quantifiers,
whole-space kernel tails and preservation of the nonconstant witness.
External independent PDE review remains pending. Source hashes bind the
reviewed files to this package.

## Method comparison and next proof target

The [primary-source audit](literature/time-window-literature-audit.md)
compares six relevant works, including entire-solution theory, unbalanced
transport splitting, and extended dissipative systems. It records each
model and parameter range. The extended-dissipation framework suggests
seeking a local energy balance that controls time-integrated flux and
dissipation uniformly over spatial centers.

The next concrete targets are the sustained mismatch budget, the moving
centers in the whole-line local-mass alternative, and the signal/weight
terms in the material energy. The proofs display each quantity explicitly.

The [preceding round](../dynamics-20261026/README.md) contains the local
basin, signal entry, growth crossings, stationary rigidity and earlier
gradient-weight obstruction used here.
