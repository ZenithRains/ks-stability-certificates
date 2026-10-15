# Proof and artifact audit

Date: 2026-10-14
Result: uniform exponential stabilization for chi/mu <= 3/4, in arbitrary spatial dimension and for every positive growth rate, for the bounded positive classical solution class specified in the note.

## Analytic checks

1. The signal equation and the original square identity are reproduced and used without changing kappa(alpha).
2. L(alpha) is decreasing on (0,4/5). L(3/4)>31/80 reduces to the exact integer inequality 7*289^2-764^2=951.
3. The entropy identities use H(s)=s*h'(s)-h(s). Differentiation gives H'(s)=s*h''(s); all localization flux terms combine into h(u), with the stated sign.
4. The weighted elliptic bound is derived directly from z-Delta z=q. It does not assume that B is self-adjoint in weighted L2.
5. The constructed entropy is C2 at equilibrium and strictly convex throughout the density range. The finite certificate proves the pointwise reaction inequality; positivity of a nonlinear pairing is never assumed.
6. The negative coefficient in the weighted energy inequality is retained through epsilon selection. Constants are uniform in the center, so deviations escaping to infinity are excluded.
7. Quadratic equivalence of entropy and deviation on the eventual compact density range, plus uniform Holder regularity, yields uniform exponential convergence.
8. The theorem uses the existing bounded positive classical solution setting; no new local or global existence theorem is asserted.

## Exact arithmetic checks

`certify_entropy.py` reconstructs eleven fixed rational Legendre coefficients. It verifies:

- F(y)>=1/2000 on [0,1], by exact rational Bernstein subdivision.
- C(y)>=1/1000 on [0,1], which ensures convexity.
- Uniform witnesses on 16 and 4 intervals respectively, fully exported to `bernstein_witness.json`.
- Exact C2 matching at s=1.
- The reaction inequality for the upper density branch, by a positive rational margin.
- The rational density floor and strict gamma-alpha gap.

The certificate is reproducible without the floating-point search code. SymPy is used to reconstruct polynomial expressions; polynomial positivity is accepted using only Python Fraction operations.

## Numerical checks

The independent periodic Fourier calculation tests the full nonlinear entropy identity against the original PDE in dimensions one and two. Reported residuals are finite-resolution quadrature errors, with the maximum around 5.97e-6. These checks supplement the proof; they are not treated as exact verification.

## Research status

The bound mu>=4chi/3 is the established conclusion of the new note. Neither a sharp PDE threshold nor a best possible entropy threshold is asserted. Exploratory scalar-ODE thresholds are separated in research notes and excluded from the theorem.

No independent LLM subagent was launched. Multiple mathematical avenues and numerical tasks were separated, with process-level parallelism for exploratory computations. The analytic proof and its audit were performed in this session.

## Document checks

- English amsart source; author spelling follows the existing manuscript.
- Defined subjects and terms; no unexplained terminology.
- Full paragraphs are not manually wrapped at fixed width.
- Source compiles to seven pages using pdfLaTeX.
- No overfull boxes, underfull boxes, or undefined references in the final build log.
- PDF rendered and inspected, including main statement, entropy construction, and certificate pages.
- Earlier manuscript and its files remain unchanged.
