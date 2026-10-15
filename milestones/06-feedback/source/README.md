# Keller–Segel: feedback plus scalar entropy, version 2

## Accepted result

For the whole-space logistic parabolic–elliptic Keller–Segel system, a global bounded classical solution with bounded uniformly continuous initial density and positive initial infimum converges uniformly and exponentially to the positive homogeneous equilibrium when chi/mu <= 753/1000. The signal converges in W^{1,infinity}. The coefficient restriction is independent of dimension and growth rate.

The new proof does not overwrite either earlier manuscript.

## Files

- `feedback_entropy_stabilization.tex` and `.pdf`: complete eight-page amsart argument.
- `certify_stabilization.py`: independent exact certificate; fixed integer coefficients, rational Bernstein subdivision, and rational comparison ladder.
- `new_certificate.json`: full rational witnesses emitted by that script.
- `certificate_log.txt`: verification output.
- `method_analysis.md`: derivation of the optimal scalar signal function, the extremal entropy ODE, the scope of the method obstruction, and the next unresolved joint estimate.
- `certify_ceiling.py`, `rational_intervals.py`, `ceiling_log.txt`: exact obstruction for the specified scalar closure at alpha=0.7533. These do not assert PDE instability.
- `scalar_endpoints.py`, `numerical_endpoints.txt`: numerical localization only; not used for acceptance.
- `crosscheck.py`, `crosscheck_log.txt`: periodic cross-check from the original PDE; not an acceptance certificate.
- `audit.md`: dependency and verification audit.

## Reproduction

The theorem certificate needs Python and sympy. The method-obstruction certificate uses only the Python standard library. The optional numerical checks need numpy and scipy.

```sh
python certify_stabilization.py
python certify_ceiling.py
python scalar_endpoints.py
python crosscheck.py
pdflatex -interaction=nonstopmode -halt-on-error feedback_entropy_stabilization.tex
pdflatex -interaction=nonstopmode -halt-on-error feedback_entropy_stabilization.tex
```

Floating-point optimization proposed the polynomial coefficients; the accepted proof uses only their frozen rational values. The approximately 0.753207 scalar endpoint is a numerical location. The certified theorem uses 753/1000, and the separately certified method exclusion uses 7533/10000.
