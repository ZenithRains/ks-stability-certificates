# Result records

`registry.json` selects one imported baseline per hypothesis track. Each record
binds a coefficient file to its SHA-256, mathematical contract, and separate
arithmetic and PDE-review states. The README table is generated from it.

Update with `python tools/project_status.py`, and check consistency with
`python tools/project_status.py --check`.

A coefficient PR adds a new certificate ID; keep earlier data unchanged.
Update a selected result only after its evidence passes the same contract.
Never promote a restricted-data theorem into an unrestricted coefficient track.
Setting a JSON status does not itself constitute a proof or review.
