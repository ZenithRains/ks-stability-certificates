# Dynamic entry, changing signal growth, and method constraints

This research round reconstructs the interrupted October 16 candidates
and extends them on October 26. The full proofs state their domains,
parameters and initial-data classes. Each result has a separate AI
mathematical review. External independent PDE review remains pending.

| Increment | Mathematical conclusion | PR |
| --- | --- | --- |
| [Endpoint local basin](../../theory/endpoint-local-basin.md) | One local uniform-norm attraction ball for all alpha in [0,1], at fixed growth rate and dimension; whole space and arbitrary flat tori. | [#66](https://github.com/ZenithRains/ks-stability-certificates/pull/66) |
| [Square-root signal entry](../../theory/square-root-signal-entry.md) | Signal error eta yields density error at most D sqrt(eta) after time sqrt(eta), under a common density ceiling. | [#67](https://github.com/ZenithRains/ks-stability-certificates/pull/67) |
| [Cubic normal-form obstruction](../../theory/cubic-normal-form-obstruction.md) | Exact cancellation of all cubic energy terms leaves a quartic remainder that can produce growth on a fixed positive family. | [#68](https://github.com/ZenithRains/ks-stability-certificates/pull/68) |
| [Accelerating signal maximum](../../theory/accelerating-signal-peak.md) | The same smooth positive profile has positive signal velocity and acceleration for alpha in [0.914,1] and lambda >= 3000. | [#69](https://github.com/ZenithRains/ks-stability-certificates/pull/69) |
| [Stationary rigidity and curvature](../../theory/steady-rigidity-and-curvature.md) | Zero-diffusion stationary rigidity; a finite-growth periodic nonconstant state must pay a relative-Laplacian cost at least lambda(1-alpha)^2/alpha. | [#70](https://github.com/ZenithRains/ks-stability-certificates/pull/70) |
| [A turn into signal growth](../../theory/outward-signal-boundary.md) | For alpha=0.914 and every lambda >= 3000, an actual signal maximum can first decrease and then increase. | [#71](https://github.com/ZenithRains/ks-stability-certificates/pull/71) |
| [Log-gradient compensation](../../theory/log-gradient-compensation.md) | Exact Jensen/gradient cancellation and a real fixed-box obstruction for every positive density-only gradient weight fixed independently of the growth rate. | [#72](https://github.com/ZenithRains/ks-stability-certificates/pull/72) |

The local attraction ball and signal-entry estimate give a common target
through alpha one. The signal constructions show that the decreasing side
of the signal-velocity boundary can lead back into growth. The stationary
results constrain possible persistent spatial profiles. These statements
retain their individual scopes; the general-data coefficient record is
unchanged.

## Reproduce the finite checks

All programs below use the Python standard library. From the repository
root, run:

```sh
python verification/dynamics-20261026/local-basin/verify_explicit_basin.py
python verification/dynamics-20261026/local-basin/check_endpoint_constants_independently.py
python verification/dynamics-20261026/phase/verify_cubic_obstruction.py
python verification/dynamics-20261026/phase/check_cubic_certificate_independently.py
python verification/dynamics-20261026/capacity/verify_accelerating_peak.py
python verification/dynamics-20261026/capacity/check_capacity_receipt_independently.py
python verification/dynamics-20261026/steady/verify_steady_algebra.py
python verification/dynamics-20261026/steady/check_steady_receipt_independently.py
python verification/dynamics-20261026/capacity/verify_outward_boundary.py
python verification/dynamics-20261026/capacity/check_outward_boundary_independently.py
python verification/dynamics-20261026/entropy/check_log_gradient_constants.py
python verification/dynamics-20261026/entropy/independent_log_gradient_checks.py
python verification/dynamics-20261026/check_bundle_hashes.py
```

The constant checks validate finite rational inequalities. The cubic
checks certify whole parameter rectangles. The capacity checks use
outward rational interval integration and Bernstein coefficients.
The stationary checks validate exact algebra. The separate analytic
reviews cover full-PDE interpretation, kernel estimates, smooth transfer,
continuation and extrema arguments. Hash verification checks that the
reviewed source bytes are present; it is not a substitute for those proofs.

The [preceding dynamics package](../dynamics-20261016/README.md) contains
the finite-time trajectory certificates and the original lifetime and
moment obstructions. Historical files and frozen checker contracts are
preserved.
