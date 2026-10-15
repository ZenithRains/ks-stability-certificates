# Import audit

Date: 2026-10-15. This is a limited source and import-boundary review by a separate assistant agent. It does not establish independent human mathematical review, a formal proof, or a new PDE theorem.

Status: **AI-assisted local review; human review of the PDE argument is pending.** The uniform-convexity clarification is tracked in `docs/errata.md`; the imported TeX and PDF remain preserved together.

## Sources and scope

The reviewed source package is `ks_refinement_0781_0805`: `refined_stabilization.tex`, `verify_all.py`, `bernstein.py`, `research_audit.md`, and both pairs of coefficient/certificate JSON files. In this repository the manuscript belongs under `theory/`, the two witness records under `certificates/all-d-0781/` and `certificates/d-le-4-0805/`, and the original scripts under `archive/refinement-20261015/`. This audit describes the imported sources; changes to the replacement checker require their own validation.

The imported manuscript considers

\[
n_t=\Delta n-\chi\nabla\cdot(n\nabla c)+\lambda n-\mu n^2,
\qquad -\Delta c+c=n
\quad\text{on }\mathbb R^d.
\]

Its standing assumptions include a **global bounded classical solution**, `n0` in `BUC(R^d)`, and `inf n0 > 0`. Global existence and boundedness are assumed here; they are not conclusions of either finite certificate. No finite-mass or global perturbation-integrability assumption is imposed. Uniform convergence for data with zero spatial infimum is outside these imported statements.

The normalization is `u = mu*n/lambda`, `v = mu*c/lambda`, `alpha = chi/mu`, with the same space and time variables. It gives

\[
u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)
+\lambda u(1-u),\qquad v=(I-\Delta)^{-1}u.
\]

| Record | Dimensions | Parameter interval | Other parameters |
|---|---|---|---|
| `all-d-0781` | Every positive integer `d` | `0 < alpha <= 781/1000` | Every `lambda > 0` |
| `d-le-4-0805` | `1 <= d <= 4` | `0 < alpha <= 161/200` | Every `lambda > 0` |

The second record uses `|D²v|² >= (Delta v)²/4`; its dimension restriction is an analytical premise. The endpoint inequalities have strict positive margins, so equality at the displayed alpha endpoint is included. For a smaller positive alpha, the manuscript rescales the endpoint signal multiplier by `theta = alpha/alpha0`; the dissipation margin and multiplier derivative lower bound scale by theta, using `R(s) >= 0`. This extension is a written analytical argument, not an additional search or a uniform positive decay rate as alpha approaches zero. The asserted exponential rate and prefactor may depend on dimension, parameters, and initial data.

## Import consistency checks performed

- Parsed both TeX integer coefficient tables and compared every entry with `lo`, `hi`, and `G` in the corresponding JSON: exact agreement, with consecutive row indices.
- Checked that each stored certificate embeds exactly its companion coefficient JSON. The records contain 11 checks each, with 227 leaves/depth 13 and 163 leaves/depth 12, respectively.
- Used rational arithmetic to check that every stored leaf rectangle lies in the unit square, that leaf interiors are pairwise disjoint, and that their total area is one, separately for all 22 checks. Every stored minimum is nonnegative.
- Read the reconstruction, equilibrium matching, triangle substitution, Bernstein conversion, midpoint subdivision, square-identity check, and comparison-margin check in the original scripts. Their algebraic interfaces match the manuscript's stated construction.

The geometric checks above do **not** recompute the polynomial Bernstein coefficients on those leaves. The original full verifier was not rerun by this audit agent because it writes certificate files in place. Reproduction of its arithmetic and validation of the replacement checker must be recorded separately. The PDF coefficient tables were not visually compared; the exact comparison covered the TeX source.

## Findings

**A hypothesis in the general entropy proposition needs clarification.** Its proof says that C² strict convexity on the comparison interval implies `c_h*(s-1)^2 <= h(s) <= C_h*(s-1)^2`. Strict convexity alone does not imply the lower bound: `h(s)=(s-1)^4` is a counterexample to that inference. Requiring `h'' >= c0 > 0` repairs this proof directly; requiring `h''(1)>0` in addition to the stated strict convexity also gives the needed compact-interval comparison. The two actual witnesses already satisfy the stronger `h'' >= 1/50000` bound. Thus this finding concerns the general proposition's wording and does not identify a failure in the accepted witness argument.

**The original dimension metadata check is permissive.** It selects eta zero when `dimension_bound == 'all'`, and eta `1/4` for every other string. An unknown or accidentally changed string must be rejected by the replacement checker, with the dimension scope bound to the record ID. The imported metadata itself is correct.

No other immediate contradiction was found in this limited reading. This is not a conclusion that every analytical step has passed independent review. The passage from the finite inequalities to the PDE result still relies on the signal evolution identity, scalar comparison, positivity, uniform positive-time regularity, cutoff removal, exponentially weighted integrations, and the uniform Hölder-to-supremum argument. These remain written mathematical obligations.

## What the original verifier establishes and leaves outside its scope

On successful execution with the intended files and ordinary Python assertion checking enabled, `verify_all.py` reconstructs the rational polynomials and proves their nonnegativity by exact Bernstein subdivision. It also checks equilibrium matching, the endpoint square identity, and rational strict margins for the eventual comparison rectangle. Its acceptance uses no mesh sampling or optimization state.

It does not verify the following:

- Existence, boundedness, regularity, positivity, or uniqueness of the PDE solution; analytical integration by parts; convergence on the full space; or any complete PDE proof in a proof assistant.
- Correspondence between manuscript/PDF tables and JSON, or the mathematical faithfulness of the model, scope, and theorem statement.
- A frozen certificate file against reconstructed values: it regenerates and overwrites the certificate JSON instead of replaying the submitted leaves as an immutable input.
- Strict schema and dimension-scope validation, provenance of the coefficients, current-result selection, or the independence of the review.
- Optimality of either alpha endpoint, impossibility beyond the endpoints, arbitrary positive bounded data without the stated spatial lower bound, or the complete `alpha < 1` target.

The script relies on Python `assert`; running it with `python -O` removes checks. The replacement verifier should reject optimized execution or use explicit failures for acceptance conditions.

The nonlocal-entropy counterexample and the later finite-time-entry, oscillatory-basin, and Fourier research packages are outside this audit. Their conclusions must not be promoted by these two coefficient checks.
