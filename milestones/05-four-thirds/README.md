# History 05: optimize the scalar entropy to alpha <= 3/4

alpha <= 3/4, equivalently mu >= 4*chi/3.

**Scope.** Every d>=1 and lambda>0; same bounded classical BUC positive-infimum class.

**Mechanism.** Replace the fixed scalar KL entropy with a frozen piecewise optimized convex entropy; retain an exact gamma=751/1000 margin.

**Change from the preceding step.** Raises the all-dimension endpoint from the scalar-KL root near 0.7199969 to 0.75.

Original proof, scripts and receipts are preserved in `source/`. The manifest in `metadata.json` binds their bytes. Replay logs are under `verification/history/`.

Historical date: 2026-10-14T09:33:04.381108Z. Reconstruction date: 2026-10-15. PDE review remains pending.
