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

## One-dimensional local-entropy mechanism

The [one-dimensional exact ceiling](one-dimensional-joint-entropy-ceiling/README.md) excludes endpoints `alpha>=91/100` for the established kernel-square comparison rectangle and local joint entropy across arbitrary convex density entropies and anchored signal multipliers. Its 72 rational dual terms and independent keyed-variable replay establish the full function-class obstruction. The [positive-potential mechanism](../theory/positive-potential-091.md) supplies a new reaction dissipation term and accepts `91/100`.

The [dimension-uniform signal theorem](../theory/dimension-uniform-signal-sharpness.md) proves that `(1+sqrt(1-alpha^2))/2` is the exact constant valid simultaneously in all dimensions and gives the corresponding scalar-comparison boundary `4/5`.
