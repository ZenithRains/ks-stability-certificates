# Result records

`registry.json` selects one result per hypothesis track. Each record binds
coefficient bytes, exact endpoint, mathematical contract, arithmetic evidence
and PDE-review state. The README result table is generated from this registry.

Update with `python tools/project_status.py` and check consistency with
`python tools/project_status.py --check`.

Each coefficient contribution adds a new certificate ID and preserves earlier
data. Select an improved result after its evidence passes the same contract.
Results for short periods, slow variation and other data conditions retain
their corresponding hypothesis tracks. An explicit analytic review record
supports each PDE-review state.
