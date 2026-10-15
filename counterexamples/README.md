# Counterexamples

`nonlocal-entropy-growth/` preserves a proof and exact moment calculation for
the initial growth of a proposed nonlocal entropy and its mass-normalized
version on long periodic domains. It rules out a proposed Lyapunov property;
it does not disprove stabilization of the PDE.

Reproduce its rational moments with:

```sh
python counterexamples/nonlocal-entropy-growth/verify_shape_moments.py
```

For a new contribution, name the precise claim being refuted, state all
hypotheses, give the construction and proof, and distinguish numerical evidence
from an analytic counterexample.
