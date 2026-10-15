# Coefficient search and AI review: 15 October 2026

## Result and scope

The endpoints are $\alpha\le1563/2000$ in every dimension and $\alpha\le403/500$ in dimensions 1–4. Both use every $\lambda>0$, global bounded classical solutions on $\mathbb R^d$, bounded uniformly continuous initial density and positive spatial infimum. The [proof supplement](../../theory/alpha-search-20261015.md) gives the parameters and analytic bridge.

## Search

An initial rectangle-and-multiplier retuning produced an exact $d\le4$ witness at $8051/10000$. The final search reoptimized the entropy and multiplier through degree-26 derivative Legendre bases for the all-dimension witness and degree-22 bases for the dimension-at-most-four witness. Linear programming minimized coefficient size at a fixed joint margin. Separator cuts included all real one-variable critical points, dense radial/angular meshes in each of eight triangles and local minimization from the mesh minima.

The fixed witnesses use denominator $10^{15}$. Integer corrections give $h''_-(1)=h''_+(1)=1$ exactly. The final multiplier includes the monotonicity correction $(r-1)/1000$.

Earlier sampled candidates exhibited narrow derivative or joint-dissipation violations; the separation loop inserted those points before export. Attempts at $0.782$ on the all-dimension line and $0.8065$ on the dimension-at-most-four line retained unresolved violations or infeasible finite LPs. These records identify the finite families searched.

## Exact verification

The unchanged `ks-joint-entropy-v1` checker rebuilt both witnesses. The all-dimension witness passed 11 checks over 190 rectangles, to depth 12. The dimension-at-most-four witness passed 11 checks over 202 rectangles, to depth 13. The [machine receipt](../../verification/alpha-search-20261015/arithmetic.json) records the complete covers, exact lower bounds and hashes.

## AI review and independence

Codex coordinated separate AI search agents for the two dimension tracks, an analytic-structure agent and an AI candidate reviewer. The reviewers shared the project statement, archived proof and contract. The candidate reviewer implemented polynomial reconstruction and Bernstein-cover validation independently with Python `Fraction` and the Legendre recurrence, and imported neither the project checker nor SymPy.

That implementation checked the coefficient, source and contract hashes; both normalizations; strict comparison margins; every leaf lower bound; and complete coverage with disjoint interiors. The analytic review rederived the square comparisons, rectangle bounds and smaller-parameter identities. Changing the rectangle changes the physical entropy polynomials through their affine maps, and the new exact receipts cover every resulting polynomial.

Arithmetic status: `algebra-certified`. AI analytic and rational receipt review: completed. External independent mathematical review: `pending`.
