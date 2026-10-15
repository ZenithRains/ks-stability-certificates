# Keller–Segel stabilization in dimensions at most four

## Accepted statement

For 1≤d≤4 and μ≥5χ/4, a global bounded classical solution of

n_t=Δn−χ div(n∇c)+λn−μn²,  (I−Δ)c=n,

with n0 in BUC(R^d) and inf n0>0 converges exponentially to (λ/μ,λ/μ) in
L∞ × W1,∞, for every λ>0. The decay constants may depend on the dimension,
parameters, and datum. The new restriction 1≤d≤4 is essential to the displayed
trace estimate. The previous dimension-independent α≤39/50 result is unchanged.

## Contents

- `trace_multiplier_stabilization.tex`, `.pdf`: complete proof, coefficients and certificate construction.
- `joint_coefficients.json`: 39 fixed integers and all rational parameters.
- `certify_joint.py`: exact acceptance, independent of candidate optimization.
- `joint_certificate.json`: accepted rational subregions and Bernstein lower bounds.
- `certificate_log.txt`: successful verification log.
- `check_identities.py`, `identity_checks.json`, `identity_log.txt`: independent numerical identity diagnostics.
- `research_audit.md`: mathematical, computational and scope audit.
- `nonlocal_entropy_notes.md`: a separate exploratory entropy calculation, not used in the theorem.

## Reproduce

Use Python 3 with SymPy for the exact certificate, and NumPy for the optional
Fourier diagnostics. From this directory run:

```sh
python certify_joint.py
python check_identities.py
pdflatex -interaction=nonstopmode -halt-on-error trace_multiplier_stabilization.tex
pdflatex -interaction=nonstopmode -halt-on-error trace_multiplier_stabilization.tex
```

The exact verifier regenerates `joint_certificate.json`. The diagnostics test
identities and do not establish interval positivity. No optimization is required
to verify the accepted theorem's fixed scalar inequalities.
