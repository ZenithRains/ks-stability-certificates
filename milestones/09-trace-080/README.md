# History 09: retain the Hessian trace and reach alpha <= 0.80 in d <= 4

alpha <= 4/5, equivalently mu >= 5*chi/4, for 1<=d<=4.

**Scope.** Dimensions 1 through 4, every lambda>0; same general-data class. All-dimensional 0.78 remains unchanged.

**Mechanism.** Use |D^2 v|^2 >= (Delta v)^2/4 in the signal square; tighten the rectangle with density-floor feedback.

**Change from the preceding step.** Starts the separate low-dimension track. Its 0.80 endpoint cannot be compared as an all-dimension replacement.

Original proof, scripts and receipts are preserved in `source/`. The manifest in `metadata.json` binds their bytes. Replay logs are under `verification/history/`.

Historical date: 2026-10-14T15:51:09.562058Z. Reconstruction date: 2026-10-15. PDE review remains pending.
