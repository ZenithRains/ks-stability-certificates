# Counterexamples

`nonlocal-entropy-growth/` contains the proof and exact moment calculation for
initial growth of a nonlocal entropy and its mass-normalized version on long
periodic domains. The refuted claim is instantaneous Lyapunov monotonicity on
the full class of smooth positive states.

Reproduce the rational moments with:

```sh
python counterexamples/nonlocal-entropy-growth/verify_shape_moments.py
```

Each new counterexample states the precise refuted claim, hypotheses,
construction and reproducible calculation or proof. Label numerical
exploration and analytic conclusions by their evidence type. Other
counterexamples remain with their corresponding historical milestones.

[`joint-entropy-ceilings/`](joint-entropy-ceilings/) contains exact finite dual
proofs for the frozen comparison-rectangle mechanism. At $\alpha=79/100$ in
all dimensions and $81/100$ in dimensions at most four, the necessary convexity
and joint-dissipation inequalities give the rational contradiction $0\le-\delta$.
The result covers arbitrary convex $C^1$ density entropies and arbitrary signal
multipliers. A standard-library verifier and a separate Fraction implementation
reconstruct both proofs.
