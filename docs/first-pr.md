## Import exact Keller–Segel stability witnesses and establish reviewable checks

This bootstrap imports the existing all-dimension alpha=781/1000 and d<=4
alpha=161/200 witnesses, the analytic manuscript, and a nonlocal-entropy
counterexample. It establishes an exact checker, scoped result records, and
templates so later mathematical advances can be reviewed one PR at a time.

The imported proof and data are preserved, with source hashes. The mathematical
contract states the global bounded solution and positive-infimum assumptions.
Machine arithmetic and PDE review are recorded separately. `docs/errata.md`
repairs the general entropy proposition's strict-convexity assumption to
uniform convexity, which both imported witnesses already satisfy.

This is an infrastructure and baseline-import PR, not a new coefficient record.
The initial base branch has no frozen checker, so trusted-base CI cannot yet
certify this bootstrap. Review the checker, contract, and provenance before
merging; subsequent coefficient PRs use that frozen base checker.

Local validation: both witnesses passed all 22 continuous-domain checks (390
subrectangles), all 20 tests passed, 20 imported file hashes and both source-TeX
coefficient tables matched, and the counterexample's rational moments were
reproduced. Validation is recorded in `verification/` and the import audit. Full independent
human review of the PDE argument remains pending. AI assistance is disclosed
in `ATTRIBUTION.md`; no publication license or new author list is selected.
