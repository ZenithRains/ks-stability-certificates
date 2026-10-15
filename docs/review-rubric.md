# Review rubric

Review the stated claim and record its scope, proof chain and evidence.
Identify each finding with an equation, input or reproducible example.

| Check | Evidence |
| --- | --- |
| Scope | Exact rational endpoint, dimension, other parameters, initial-data class and added assumptions. Compare results within the same scope. |
| Analytic reduction | The PDE estimate corresponding to each finite inequality, including signs, normalization, localization errors, strict margins and limits. |
| Certificate | Fixed rational data, valid domains, complete subdivisions and every contract condition. Acceptance uses continuous-domain checks. |
| Reproduction | The base branch's checker accepts the candidate data from a clean checkout using committed inputs. |
| Failure search | The weakest margin, limiting cases, counterexamples and hypotheses relevant to the claim. |

## Verification and review records

**Machine check:** `not run`, `pass` or `fail`. Include checker and candidate
versions, command, outcome and implemented conditions.

**PDE review:** `pending`, `gap found` or `reviewed`. Include the claim,
reviewer, reviewer type (person or AI agent), record and material shared tools
or assumptions. Label an AI audit as an AI audit. Independent mathematical
review requires documented reviewer independence.

Assign the PDE-review state from its explicit analytic review record. For a gap,
identify affected claims before updating the selected bound. Review a repaired
argument against the same stated scope.

Infrastructure reviews describe changed acceptance rules and rerun retained
certificates. Coefficient candidates use the existing frozen checker;
acceptance-rule changes receive a separate infrastructure review.
