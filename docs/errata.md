# Proof corrections

## E001 — uniform convexity in the general entropy proposition

The imported `theory/refined_stabilization.tex`, Proposition 3.1
(`prop:entropy`), assumes that $h$ is strictly convex and later uses two-sided
quadratic comparison with $(s-1)^2$. Strict convexity alone does not imply its
quadratic lower bound: $h(s)=(s-1)^4$ is a counterexample.

Read the proposition with the strengthened assumption

$$
h''(s)\ge c_0>0\quad\text{on }[a,M].
$$

On a compact interval, this gives
$\frac{c_0}{2}(s-1)^2\le h(s)\le\frac{\max h''}{2}(s-1)^2$.
The accepted witnesses already require $h''\ge1/50000$, so this correction
preserves their hypotheses and coefficient endpoints. It narrows the general
proposition's stated assumptions to those actually used in its proof.

The imported TeX and PDF remain unchanged for source provenance. The repository
contract incorporates this correction. A future manuscript revision should
update both source and rendered PDF in one proof-repair PR.

Discovered during AI-assisted import review on 2026-10-15. This local repair
does not constitute independent review of the complete PDE theorem.
