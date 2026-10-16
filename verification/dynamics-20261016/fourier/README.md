# Full PDE finite-time Fourier certificate

From the repository root, run:

```sh
python verification/dynamics-20261016/fourier/validate_lifetime.py
python verification/dynamics-20261016/fourier/independent_fourier_jets.py
```

Both programs use the Python standard library. The first rebuilds a rational
space-time approximation, encloses its complete PDE residual, propagates an
infinite-dimensional $L^2$ error bound, and checks the finite-time statements
in the [theorem](../../../theory/finite-time-fourier-recovery.md). The second
recomputes initial derivatives with the unsymmetrized physical-time Fourier
convolution. The JSON receipts contain exact rational bounds and display
decimals; runtime fields vary between executions.

The [derivation](research_note.md) and
[independent AI review](../../../docs/reviews/finite-time-fourier-20261016.md)
specify the analytic argument and its scope. The research certificate
records finite-time dynamics of the stated periodic initial datum.
