# Dimension-independent stabilization for Keller--Segel

Author: Ruiyi Zhang  
Date: October 14, 2026

- `dimension_independent_stabilization.tex`: standalone English `amsart` mathematical note.
- `dimension_independent_stabilization.pdf`: compiled PDF.
- `audit.md`: proof dependency, analytic scope, methodological endpoint, writing and mathematical audit.
- `verify.py`: reproducible symbolic, Fourier, and exact rational threshold checks.
- `verification.txt`: recorded output of `python verify.py`.

Run `python verify.py` to check the algebra and threshold. Run `latexmk -pdf dimension_independent_stabilization.tex` to compile the paper. The theorem covers arbitrary growth rate and dimension with `chi/mu<alpha_*`; `alpha_*` is uniquely defined by the scalar equation in the paper. The clean rational sufficient condition is `mu>=7*chi/5`.

The number `alpha_*` is the endpoint of the particular comparison and entropy proof chain; the stability problem under only `mu>chi` remains open to further argument in this note.
