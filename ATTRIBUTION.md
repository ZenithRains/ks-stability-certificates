# Attribution and AI assistance

The imported 2026-10-15 manuscript identifies Ruiyi Zhang as its author. The
original source and PDF retain that metadata. This import does not settle
authorship or contributor order for any future paper.

The source proof, rational witnesses, and entropy counterexample were produced
in earlier AI-assisted research. Their accompanying audit says the searches
used local Python processes; those processes were not independent language-model
reviewers. Preserve that distinction when citing the original work.

For this repository bootstrap, Codex organized the original material and used
three language-model agents to investigate the FFT collaboration example,
propose the verifier boundary, and draft collaboration rules. Follow-up tasks
implemented the checker and reviewed the import. These agents shared context
and source material; their agreement is not independent mathematical review.

The import review checked theorem scope, source/data consistency, stored
subdivision coverage, and the specific convexity correction in
`docs/errata.md`. A new exact checker and negative controls support the finite
arithmetic claims. Independent human review of the full PDE argument remains
pending.

Workflow inspiration:

- https://github.com/shea256/fourier-transform-below-nlogn
- https://github.com/shea256/fourier-transform-below-nlogn/pull/4
- https://github.com/CrocSwap/integer-mult-bounds

No code, Lean sources, or proof text from those repositories was imported.
