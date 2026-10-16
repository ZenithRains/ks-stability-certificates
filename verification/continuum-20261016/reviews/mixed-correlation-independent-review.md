# Independent AI review of mixed-correlation absorption

Reviewed on 2026-10-16 by a separate collaborating AI derivation. Verdict:
the stated universal periodic sign criterion and fixed-rectangle
positive-feasibility theorem pass analytic review. External independent
mathematical review has status `pending`.

The review reconstructs the proof directly from $u=v-\Delta v$ and the
definition of the joint dissipation. It shares the model statement and
formal-polynomial replay with the author. The argument below supplies the
analytic checks in addition to rerunning the exact finite identities.

1. Substituting the elliptic relation gives
   $-[vF(v)-F(1)]\Delta v+F(v)(\Delta v)^2$.
   Periodic integration by parts yields the two coefficients $F+vF'$ and
   $F$ exactly. The compact range and $F\in C^1$ justify this operation.
2. For each fixed frequency $k>0$, take
   $v=r_0+\varepsilon\cos(kx_1)$ and
   $u=r_0+(1+k^2)\varepsilon\cos(kx_1)$.
   Sending $\varepsilon$ to zero first keeps both fields positive and in the
   allowed interval. The quadratic mean is
   $[(rF)'(r_0)+k^2F(r_0)]/2$ after division by
   $\varepsilon^2k^2$. The limits $k\downarrow0$ and $k\to\infty$ prove
   the two necessary conditions. Arbitrary periods are an explicit hypothesis.
3. The anchor of $G+\eta[rF(r)-F(1)]$ is zero at one. Its modified derivative
   increases by $\eta(rF)'$, preserving the gradient condition.
4. Expanding the joint dissipation after this substitution gives the
   proposed correction plus $\eta F(r)(s-r)^2$. This remainder is
   nonnegative, so every positive margin transfers to an admissible
   multiplier in the existing full function class.
5. The global mass increases by the finite nonnegative quantity
   $\eta[VF(V)-aF(a)]$. Normalization therefore preserves existence of a
   strictly positive margin. The theorem compares positive feasibility;
   it keeps the optimal normalized value as a separate question.
6. The two affine counterexamples satisfy their stated positive field
   ranges and show independent failure of the low- and high-frequency
   coefficients. Their exact volume-normalized values are $-7/640000$
   and $-3/10000$.
7. The one-dimensional entropy statement is pointwise on its fixed
   comparison rectangle. The periodic identity holds in every dimension.
   Any whole-space use of an integrated correlation retains its localization
   obligation, while the pointwise absorption theorem already resolves its
   possible enlargement of the full multiplier class.

The standard-library replay passes all nine displayed checks, including
two incorrect-identity controls. The accompanying JSON binds the final
theorem, replay, receipt and this review by SHA-256.
