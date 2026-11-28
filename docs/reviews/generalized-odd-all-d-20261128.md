# Phase 1B independent audit

- `independent-stdlib-fraction-replayed: passed`
- `pde_reviewed: false`

The five witnesses passed all 1,027 checks on 2,289 archived leaves. The independent replay reconstructed the local power polynomials using shifted Rodrigues coefficients, integrated the pieces with common equilibrium anchors, and found vanishing order exactly two on each of the four cells adjoining equilibrium in every witness. On each leaf it computed all exact Bernstein coefficients by direct affine substitution, matched the archived `minimum`, and verified strict positivity. Exact length or area one and disjoint open interiors give complete coverage. All signal and rectangle comparisons passed, including full division by $W_D$ and the factorial moment for each odd calibration. [Replay script](../../verification/multidim-20261128/independent_replay.py), [independent receipt](../../verification/multidim-20261128/independent-review.json).

The replay matched the primary receipt field by field, including the ordered leaves, depths, exact radial comparison data, and input, source and contract hashes. A separate fresh run of the primary checker produced a byte-identical receipt in a temporary directory. Rejection controls covered duplicate keys, floats, nonfinite numbers, noncanonical or oversized inputs, overlapping or incomplete covers, false minima, zero Bernstein coefficients, and an origin-only radial cancellation in dimension five. The repository suite passed all 88 tests. [Primary receipt](../../verification/multidim-20261128/arithmetic.json), [contract](../contract-piecewise-multidim.md).

## Record table and scope

Every numerical field in the theory table matches the receipts and previous coefficient files, including $K$, $(a,V,M)$, $c$, $\delta$, the exact fractions and their displayed decimals. The gains are absolute differences in the certified endpoint. Each odd-dimensional dual bound $1-\alpha/2+1/J_D$ also exceeds its predecessor when both are evaluated at their respective recorded endpoints. These comparisons measure the combined changes in the archived calibrations. [Theory table](../../theory/generalized-odd-all-d-20261128.md#certified-general-data-records), [previous all-dimension record](../../theory/alpha-search-20261015.md), [previous dimension-three record](../../theory/radial-refinement-0845.md), [previous odd records](../../theory/odd-calibrations-20261015.md).

| Dimensions | Previous endpoint | New endpoint | Exact gain | Checks | Leaves | Max depth |
| --- | --- | --- | --- | --- | --- | --- |
| Every integer $d\ge1$ | $1563/2000$ | $783/1000$ | $3/2000$ | 201 | 583 | 10 |
| $1\le d\le3$ | $169/200$ | $1711/2000$ | $21/2000$ | 201 | 429 | 8 |
| $1\le d\le5$ | $33/40$ | $417/500$ | $9/1000$ | 201 | 397 | 8 |
| $1\le d\le7$ | $81/100$ | $411/500$ | $3/250$ | 201 | 388 | 8 |
| $1\le d\le9$ | $403/500$ | $1629/2000$ | $17/2000$ | 223 | 492 | 9 |

For each row the analytic claim concerns the normalized logistic Keller–Segel equation on $\mathbb R^d$, with $v=(I-\Delta)^{-1}u$, $\lambda>0$, $0<\alpha\le\alpha_{\max}$ and a global bounded classical solution from $u_0\in BUC(\mathbb R^d)$ with $\inf u_0>0$. It gives $\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}\le C e^{-\omega t}$ for $t\ge1$. The numeric dimension bounds descend by constant extension and the resolvent heat representation. Each smaller positive $\alpha$ keeps the eventual rectangle by affine descent of the signal comparison and monotonicity of the scalar carrying capacities. With $\theta=\alpha_{\rm actual}/\alpha_{\max}$, scaling $c$ and $G$ by $\theta$ retains the joint and signal gradient margins at least $\theta\delta$ and $\theta m_0$. [Model](../model.md), [contract](../contract-piecewise-multidim.md).

## Adversarial findings

1. In the theory note's third mechanism, the potential is $\tfrac c2\int\phi_y (u-1)(v-1)$. Its localized elliptic expression contains $|\nabla(v-1)|^2$ and a weight flux in addition to $(v-1)^2$. The combined signal gradient dissipation has the factor $\lambda[G'(v)-c\alpha u]$. The positive potential transport term contributes with a plus sign to the *energy derivative*. The theory note displays a plus sign in the absorption expression and gives an incomplete potential formula. The contract and checked inequalities use the formulas above. [Theory mechanism](../../theory/generalized-odd-all-d-20261128.md#new-analytic-mechanisms), [analytic bridge](../contract-piecewise-multidim.md#analytic-bridge-for-f0).
2. In the radial mechanism, $W_D$ is a polynomial. Its roots can create poles in $N/W_D$. The phrase “preserves exact polynomial divisibility” needs the independent constraint $W_D\mid N$, since $g_0(0)=1$ normalizes the boundary term alone. The claim about omitting Bochner trace terms applies to the $F=0$ entropy dissipation. The signal equation uses the flat Bochner identity, and the odd calibration retains the radial Hessian contribution. [Theory mechanism](../../theory/generalized-odd-all-d-20261128.md#new-analytic-mechanisms), [signal comparison](../contract-piecewise-multidim.md#signal-comparison).
3. In the scope, “yielding global bounded classical solutions” can imply an existence assertion. Global bounded classical solvability is an explicit hypothesis of this contract. The separate PDE review still covers whole-space comparison, the weak chain rule at knots, uniform control of localization and resolvent commutators, and the passage from localized energy to uniform decay. [Theory scope](../../theory/generalized-odd-all-d-20261128.md#scope-and-exact-claim), [contract scope](../contract-piecewise-multidim.md#model-and-scope), [analytic bridge](../contract-piecewise-multidim.md#analytic-bridge-for-f0).

*Resolution note (pre-commit):* All three prose clarifications in `theory/generalized-odd-all-d-20261128.md` were corrected prior to committing; `pde_reviewed: false` remains unchanged.
