# Infrastructure: freeze the checker after reconstructing the research history

Separate exact arithmetic acceptance, analytic proof review, historical provenance, and result scopes.

**Scope.** The frozen joint-entropy checker covers the two History 10 witnesses; earlier mechanisms retain their own archived checkers.

**Mechanism.** Exact checker, rejection controls, source hashes, CI, and the explicit uniform-convexity correction.

**Change from the preceding step.** Consolidates the previously uploaded bootstrap at the end of the chronology; introduces no new coefficient.

Original proof, scripts and receipts are preserved in `source/`. The manifest in `metadata.json` binds their bytes. Replay logs are under `verification/history/`.

Historical date: 2026-10-15. Reconstruction date: 2026-10-15. PDE review remains pending.
