# Reproduction receipts

`baseline-report.json` is a fresh exact-arithmetic run of the two imported
witnesses. Each entry binds coefficient bytes, the checker source digest, and
the mathematical-contract hash. It records 11 continuous-domain checks per
track and generated complete subdivisions. Recompute with `python -m checker`.

`local-validation.txt` records the commands and outcomes from repository
assembly. These are local results; a GitHub Actions run has its own status.
PDE proof review is pending and is not supplied by either receipt.

The historical certificates in `archive/` and `certificates/` remain unchanged.
The new report independently reconstructs their polynomials and covers.
