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
