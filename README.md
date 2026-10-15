# Keller–Segel stability certificates

A versioned research project for improving sufficient coefficient bounds for
uniform exponential stabilization of the parabolic–elliptic logistic
Keller–Segel system. Each mathematical advance is proposed in a pull request
with its precise statement, proof changes, and reproducible evidence.

本项目把系数改进、证明修补和反例分别保存；每个 PR 都说明改进了什么，以及哪些步骤已经核验。

## Problem and scope

We use the normalization

$$
u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)
       +\lambda u(1-u),\qquad (I-\Delta)v=u,
\qquad \alpha=\chi/\mu.
$$

The coefficient tracks assume a **global bounded classical solution** on
$\mathbb R^d$, with initial density in $BUC(\mathbb R^d)$ and positive spatial
infimum. They allow every $\lambda>0$. The target conclusion is uniform
exponential convergence of $u$ to $1$ and of $v$ to $1$ in $W^{1,\infty}$.
Global existence is an assumption of this contract. See the complete
[mathematical contract](docs/contract.md).

## Imported baseline

<!-- RESULTS:BEGIN -->
| Track | Exact endpoint | Decimal | Arithmetic | PDE review |
| --- | --- | --- | --- | --- |
| All dimensions | 781/1000 | 0.781 | algebra-certified | pending |
| Dimensions 1–4 | 161/200 | 0.805 | algebra-certified | pending |
<!-- RESULTS:END -->

These are imported research results, with the original proof and rational data
preserved. Arithmetic acceptance and review of the PDE argument are recorded
separately. The [import audit](docs/import-audit.md) and
[proof correction](docs/errata.md) describe the checks and their limits.
No assertion of optimality is made. General data throughout $0<\alpha<1$
remain the research target.

## Reproduce

Use Python 3.11 or later, from this directory:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m checker --output verification/local-report.json
python -m unittest discover -s tests -v
python tools/project_status.py --check
python tools/check_import.py
python counterexamples/nonlocal-entropy-growth/verify_shape_moments.py
```

The checker reads rational coefficient data, reconstructs the prescribed
polynomials, and generates a complete Bernstein subdivision using exact
arithmetic. It runs no optimizer and executes no candidate-supplied Python.
See [verification scope](docs/verification.md). A stored certificate or a passing
CI check does not by itself establish the analytic PDE reduction.

## Project map

| Path | Purpose |
| --- | --- |
| `theory/` | Imported analytic proof and PDF |
| `certificates/<id>/` | Fixed rational witnesses and historical subdivisions |
| `checker/` | Exact acceptance rules and continuous-domain verification |
| `results/registry.json` | Separate result tracks, provenance, and review states |
| `search/` | Candidate-generation interface, outside the trusted checker |
| `counterexamples/` | Explicit failure mechanisms with proofs and calculations |
| `archive/` | Unmodified prior checks, receipts, and import hashes |
| `.github/` | Pull request and issue templates; verification workflow |

## Contribute

Open an issue for a proposed mechanism, a proof gap, or a counterexample. Submit
one mathematical change per PR. A coefficient improvement supplies a new
certificate directory and compares against the same assumptions; checker and
contract changes receive a separate infrastructure PR. Previous witnesses
remain available. Proof repairs and useful negative results are contributions.

Start with [contributing](docs/contributing.md), the
[review rubric](docs/review-rubric.md), [next contributions](docs/roadmap.md),
and [AGENTS.md](AGENTS.md).

This workflow draws on the separation of reusable proofs, result records, and
reproduction evidence in
[the exact-DFT project](https://github.com/shea256/fourier-transform-below-nlogn)
and its [improvement PR #4](https://github.com/shea256/fourier-transform-below-nlogn/pull/4).
Its code and mathematics have not been copied here.

## Attribution and publication

The imported manuscript names Ruiyi Zhang. That metadata is preserved without
deciding the authorship of a future joint publication. Material AI assistance
and the work actually checked are described in [ATTRIBUTION.md](ATTRIBUTION.md).
No open-source or text license has been selected. The owner decides publication
and licensing; see [NOTICE.md](NOTICE.md).
