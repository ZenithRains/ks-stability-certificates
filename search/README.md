# Candidate search

Search is replaceable and outside the acceptance boundary. No original
optimizer was included in the imported proof package, so this directory
documents the interface rather than claiming to reproduce that search.

Use optimization, sampling, symbolic ansatzes, or other methods to propose
fixed integer Legendre coefficients and rational comparison parameters. Export
`coefficients.json` in the format described by `docs/contract.md`, place it in a
new `certificates/<id>/` directory, and run the frozen checker against it.

Include the exact proposed improvement and search provenance in its PR.
Retain old witnesses. A failed search is not an impossibility theorem. A
sampled candidate remains a candidate until continuous-domain checks pass.
