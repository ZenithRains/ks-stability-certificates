# Keller--Segel: signal entry and oscillatory initial densities

- `oscillatory_stabilization.tex` / `.pdf`: analytic proofs, amsart.
- `verify.py`: two-process algebra and scalar diagnostic verification.
- `verification.json` / `.log`: output of the successful run.
- `research_audit.md`: scope, proof checks, discarded implementation issue, and unresolved step.

Compile: `pdflatex oscillatory_stabilization.tex` twice.
Verify: `python verify.py` (SymPy and mpmath required).

The proof extends sufficient initial-data classes throughout chi/mu<1. It does not enlarge the previously certified unrestricted-data coefficient ranges. Constants and scale restrictions may depend on dimension, growth rate, normalized attraction, and a density upper bound. The new data can have zeros and need not be globally periodic.
