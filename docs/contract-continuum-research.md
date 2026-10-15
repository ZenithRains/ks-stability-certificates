# Continuous entropy research bounds

This research interface certifies bounds for a fixed continuous-function optimization problem. The PDE model, initial-data class and one-dimensional positive-potential dissipation are those in [model.md](model.md) and the [piecewise contract](contract-piecewise-1d.md). The strongest accepted coefficient endpoint remains `73/80` in dimension one. External independent PDE review is pending.

Fix `0 < alpha < 1` and `0 < a < 1 < V <= M`. Write `k=h'' >= 0`, `m=G'-c*alpha*r >= 0`, `c >= 0`, with `h(1)=h'(1)=G(1)=0`. The research normalization is

$$N=\int_a^M k(t)\,dt+\int_a^V m(t)\,dt+c=1.$$

The objective is the largest `delta` for which `J(s,r) >= delta*((s-1)^2+(r-1)^2)` on the full rectangle. The [continuous framework](../theory/continuum-entropy-optimization.md) defines the regular and completed BV classes separately and proves their stated compactness and duality results.

## Exact continuous upper bounds

The standard-library program [replay_mass_dual.py](../verification/continuum-20261015/dual/replay_mass_dual.py) reads schema `continuous-entropy-mass-dual-v1`. Every parameter, state, normalized weight and proposed upper bound is a rational string. It checks:

- the parameter rectangle and every state;
- positive weights with exact sum one;
- a positive denominator `W=(s-1)^2+(r-1)^2` at every state;
- all one-sided endpoint bounds for the piecewise affine density kernel;
- every interval of the piecewise constant signal kernel;
- the scalar positive-potential kernel.

For `y_i=D_weight_i/W_i`, these conditions bound every nonnegative curvature and multiplier derivative of total mass one. They prove `delta <= delta_upper` throughout the continuous regular class. A positive upper bounds the available margin; a zero upper excludes strictly positive margin on that fixed rectangle. Parameter rectangles have their own comparison provenance. Their optimization forms a further mathematical problem.

Run the eight rejection controls with:

```sh
python verification/continuum-20261015/dual/check_controls.py
python verification/continuum-20261015/dual/replay_mass_dual.py path/to/fixed-dual.json
```

The optional `--from-proposal --artifact OUTPUT` command converts numerical proposal weights to exact rationals, normalizes their mass and rounds the computed exact kernel maximum upward to a grid of `10^-15`. Replay of the resulting artifact performs exact arithmetic alone.

## Fixed primal bounds

The established `checker_piecewise_1d` continues to accept witnesses under its frozen segment, degree and product budgets. A separately named research replay checks finer Bernstein meshes with complete rational subdivision covers. Those research meshes certify lower bounds for the continuous optimization problem. The fixed coefficient witnesses retain their original acceptance program and historical records.

Source hashes, fixed artifacts, replay receipts and separate AI reviews accompany each bound. The independent review programs reconstruct the relevant algebra and cover through a different implementation. The review records state shared mathematical inputs and the remaining external PDE review status.
