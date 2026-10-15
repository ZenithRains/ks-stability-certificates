# Continuous entropy limit research: verification

The theory is in [continuous optimization](../../theory/continuum-entropy-optimization.md), [contact equations](../../theory/continuum-contact-equations.md), [global obstacles](../../theory/continuum-global-obstacles.md) and [exact margin bounds](../../theory/continuum-margin-bounds.md). The [research interface](../../docs/contract-continuum-research.md) fixes the meaning of each bound.

From the repository root:

```sh
python verification/continuum-20261015/continuum/verify_continuum_identities.py
python verification/continuum-20261015/contact/verify_contact_algebra.py
python verification/continuum-20261015/analytic/verify_global_obstacles.py --exact-only
python verification/continuum-20261015/dual/check_controls.py
python tests/test_continuum_primal.py
python verification/continuum-20261015/dual/replay_mass_dual.py research/continuum-20261015/dual/alpha-09125.json
python verification/continuum-20261015/dual/replay_mass_dual.py research/continuum-20261015/dual/alpha-0915.json
python research/continuum-20261015/primal/exact_primal.py research/continuum-20261015/primal/one-d-09125-p1-mesh4.json --repo . --output /tmp/fresh-continuum-primal.json
python -m checker_piecewise_1d certificates-piecewise-1d/one-d-09125-mass --output /tmp/fresh-continuum-piecewise.json
```

The contact script uses the established SymPy dependency. Continuum identities, exact analytic obstacles, continuous dual replay and Bernstein research replay use standard-library rational arithmetic. Optional SciPy quadrature is separately labeled diagnostic in the analytic folder.

`reviews/` contains hash-bound independent AI reviews and separate Fraction implementations. Shared model equations, archived polynomial primitives and tool dependencies are stated in those records. Source hashes bind the scripts used to the fixed artifacts. Review status concerns the algebra, stated analytic arguments and scopes; external independent PDE review is pending.
