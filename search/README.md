# Candidate search

Search proposes fixed rational witnesses for exact acceptance. Implementations
can use optimization, sampling, symbolic ansatzes or other methods. The archived
research packages provide accepted witnesses and verification programs; this
directory defines the interface for new search implementations.

Export integer Legendre coefficients and rational comparison parameters as
`coefficients.json`, following [the contract](../docs/contract.md). Place a
candidate in a new `certificates/<id>/` directory and run the base commit's
frozen checker against it.

Record the proposed improvement and search provenance in its PR. Preserve
accepted witnesses. Label search outcomes by their evidence: numerical
candidate, exact accepted witness, or proved obstruction to a specified class.

## Integrated derivative search

[`derivative_legendre.py`](derivative_legendre.py) represents $h''$ and $G'$ in
Legendre bases, integrates their normalized primitives, and solves a sequence
of finite LPs. Real critical points, dense triangle grids and local minimizers
supply additional constraints. The driver exports fixed integer coefficients
for the frozen checker. Search uses NumPy and SciPy; `--help` lists the endpoint,
dimension track, degree, margin, rectangle and export options.

For example:

```sh
python search/derivative_legendre.py --track all --alpha 1563/2000 --degree 26 --target 1/1000 --G-repair 1/1000 --output search/candidate
python -m checker search/candidate
```

The [15 October search record](../docs/reviews/alpha-search-20261015.md) gives
the accepted coefficients and exact receipts.
