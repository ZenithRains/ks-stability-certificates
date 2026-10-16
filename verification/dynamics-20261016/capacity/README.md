# Capacity-state dynamics replay

This package separates exact first-jet calculations from exploratory PDE
trajectories for the explicit alpha 0.914 capacity obstruction.

Run from this directory:

```sh
python initial_derivatives.py
python interval_signs.py
```

These use the Python standard library and the interval arithmetic primitives
in the archived `static-ceiling-0914/replay_capacity.py`. The repository root
is located from the script's ancestors; an external working directory can
set `KS_CERT_REPO` to the repository root. Output files have the prefix
`exact-` and contain outward rational interval endpoints.

The first script verifies both formulas for the initial signal velocity,
the resolvent equation for that velocity, seam conditions and evenness. The
second proves the whole-alpha-interval derivative sign using quadratic
Bernstein coefficients and checks the nearby zero-gap boundary.

The numerical script requires NumPy and SciPy:

```sh
python trajectory_probe.py --alpha .914 --N 8192 --T .001
python trajectory_probe.py --alpha .914 --N 16384 --T .001
python trajectory_probe.py --alpha .95 --N 8192 --T 1
python trajectory_probe.py --alpha .99 --N 4096 --T 2
python trajectory_probe.py --alpha .99 --N 8192 --T 2
python trajectory_probe.py --alpha .99 --N 16384 --period 80 --T 1
python trajectory_probe.py --alpha 1 --N 8192 --T 2
```

It evolves the explicitly heat-smoothed periodic profile and writes files
with prefix `numerical-`. The two event functions detect the first downward
crossings of `R=v(0)-Q(0)` and `H=v_tau(0)`. The heat time, period, grid,
growth rate and solver evaluation count are included in each receipt.

The accompanying [theory note](../../../theory/capacity-state-dynamics.md) gives the formulas, the
neighborhood finite-exit argument and the precise interpretation of the
trajectory checks. Numerical event times have no interval acceptance role.
