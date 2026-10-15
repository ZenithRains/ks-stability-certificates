# Finite-time entry and reaction-adapted Jensen gaps

Main proof: `finite_time_entry.pdf` and `.tex` (six pages).
Separate calculation: `reaction_jensen_notes.pdf` and `.tex` (two pages).

The main paper treats slowly varying positive bounded data and sufficiently short-period data under the full coefficient condition chi/mu < 1. These are additional assumptions on the initial spatial scale; the unrestricted-data parameter range has not been enlarged.

Compile each TeX source twice with `pdflatex -interaction=nonstopmode -halt-on-error FILE.tex`.
Run `python check_identities.py` for exact algebra and floating-point diagnostics. Dependencies: numpy, scipy, sympy, mpmath.

The analytic proofs do not depend on optimizer output. See `research_audit.md` for scope, assumptions, and checks. `baseline.log` records re-verification of the two previous rational coefficient witnesses; their complete sources remain in the previous archive.
