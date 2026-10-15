# Verification receipts

`baseline-report.json` records exact-arithmetic reconstruction of the two
accepted witnesses. Each entry binds coefficient bytes, checker digest and
contract hash. Each track has eleven continuous-domain checks and a generated
complete subdivision. Recompute with `python -m checker`.

`local-validation.txt` records repository assembly checks. GitHub Actions runs
record CI outcomes for their own commits. Historical certificates remain in
`archive/` and `certificates/`, with original source provenance in the import
and history manifests.

The [AI analytic review](../docs/reviews/pde-20261015.md) connects the finite
conditions to the PDE proof. Its [evidence directory](ai-pde-review-20261015/)
contains fresh replay logs, arithmetic reconstruction and additional symbolic
identities. External independent mathematical review has status `pending`.
