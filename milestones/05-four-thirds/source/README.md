# Keller–Segel stabilization: mu >= 4 chi / 3

Read `scalar_entropy_stabilization.pdf` for the complete proof. The editable source is `scalar_entropy_stabilization.tex` (amsart).

## Exact certificate

Run:

```sh
python certify_entropy.py
```

Requires Python 3 and SymPy. The verifier reconstructs all polynomials from fixed rational coefficients. It writes `entropy_certificate.json` and `bernstein_witness.json` in its own directory. No optimizer or PDE solver is used to accept the certificate.

## Optional numerical crosscheck

```sh
python crosscheck_periodic.py
```

Requires NumPy and SciPy as well. This checks periodic entropy identities independently from the polynomial proof and reports finite-grid errors.

## Compile

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error scalar_entropy_stabilization.tex
```

`research_notes.md` records the additional positive-floor correction for the signal and separates exploration from proved results. `audit.md` records mathematical and document checks.
