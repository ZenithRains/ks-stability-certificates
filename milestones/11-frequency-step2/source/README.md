# Keller–Segel Fourier research: step 2

- `research_note.md`: self-contained theorem/proof for nonlinear short-period stabilization, an exact two-scale counterexample, and the status of the inverse-power identity.
- `verify_cone.py`: pure-Python rigorous rational certificate for the counterexample. Run `python verify_cone.py`; it writes `cone_certificate.json`.
- `cone_certificate.json`: the certified interval and supporting quantities.

The theorem is a restricted periodic result. No proof for arbitrary bounded whole-space initial data is claimed. The counterexample rejects a proposed monotonicity mechanism, not global asymptotic stability of the PDE.
