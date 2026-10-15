# Upper-signal envelope replay

The proof is [continuum-upper-signal-envelope.md](../../../theory/continuum-upper-signal-envelope.md).

| File | Role |
|---|---|
| `verify_upper_signal.py` | Standard-library exact replay and hash verification |
| `boxes.json` | Five rational rectangles for conditional normalized-margin upper bounds |
| `maximum-brackets.json` | Frozen rational stationary-root brackets for three algebraic examples |
| `exact-receipt.json` | Rational identity, scalar maximum, and margin-bound acceptance |
| `provenance.json` | Primary mathematical source paths and the scope of each dependency |
| `sha256-manifest.json` | Proof, verifier, input, and receipt hashes |

Run from the repository root:

```sh
python3 -S verification/continuum-20261015/upper-signal/verify_upper_signal.py
python3 -S verification/continuum-20261015/upper-signal/verify_upper_signal.py --check-manifest
```

The replay uses paths relative to its file and runs from any working directory.
It checks eight multivariate polynomial identities by rational coefficient
comparison, three global scalar maxima through rational stationary brackets,
and five strengthened normalized-margin upper bounds through exact power
isolation. Every acceptance computation uses `Fraction` and integer arithmetic.

The three scalar examples illustrate both endpoint and interior maximizers.
Their constants describe algebraic test cases. The five margin bounds apply
to the displayed rectangles under the stated mass normalization. The independent
review at `../reviews/upper-signal-independent-review.json` binds the publication
manifest and reviews the positive-measure, singular endpoint, and convexity
arguments used by the proof.
