# Mathematical and writing audit

Date: 2026-10-14  
Manuscript: `dimension_independent_stabilization.tex`  
Scope: arbitrary spatial dimension, arbitrary growth rate, bounded uniformly positive initial density.

## Proof-dependency graph

1. Normalize to `alpha=chi/mu`, `beta=1-alpha` and `v=(I-Delta)^{-1}u`.
2. Derive `B(uv)=(v^2+B(v^2))/2+B(|grad v|^2)`.
3. Derive the exact signal equation by applying `B` to the parabolic equation and using the Bochner identity.
4. Complete the quadratic signal expression into a positive resolvent square, with `kappa(alpha)=(1+sqrt(1-alpha^2))/2`.
5. Compare `v` with the scalar logistic ODE; for `alpha<4/5`, compare the density from below using the eventual signal upper bound. This establishes the explicit guaranteed lower bound `L(alpha)`.
6. Use the density relative entropy `h(u)=u log u-u+1` with translated exponential weights. Keep the weighted elliptic pairing `int phi (u-1)B(u-1)` and show it is nonnegative for sufficiently small weight slope.
7. Establish uniform decay of the translated entropy and transfer it to the uniform norm by translation-independent Hölder regularity.
8. Prove monotonicity of `Theta(L(alpha))-alpha` and isolate its unique root `alpha_*`.
9. Identify the boundary of the specified `r`-square completion and scalar comparison/KL route.

## Independent checks

- **Analytic derivation A:** the product identity follows by applying `I-Delta` to `v^2`. The signal equation follows from `u=v-Delta v`, `grad u.grad v=|grad v|^2-(1/2)Delta|grad v|^2+|Hess v|^2`, and `B Delta f=B f-f`.
- **Symbolic derivation B:** `verify.py` uses independent symbolic placeholders for `B(u^2)`, `B(v^2)`, `B(uv)`, and derivative terms; confirms the general `r`-completion and defining relation for `kappa`.
- **Spectral cross-check:** `verify.py` constructs smooth periodic profiles independently in 1D and 2D, compares the decomposed and undecomposed signal nonlinearities and compares `B(u_t)` from the original PDE with the signal equation. Maximal absolute residuals are below `4e-15`.
- **Exact endpoint bracket:** rational arithmetic, integer square-root bounds, and a finite rational power-series enclosure for the logarithm show that the unique root lies strictly in `(0.719996866730983, 0.719996866730985)`. High precision numerical output gives `0.719996866730983970070086...`.
- **Rational sufficient condition:** the exact inequalities at `alpha=5/7`, based on `kappa(5/7)>45/53`, `L(5/7)>5/9`, and `Theta(5/9)>755/1029>5/7`, are independently verified.
- **Linearization sanity check:** linearizing the normalized PDE at `u=v=1` gives Fourier damping `-|xi|^2-lambda(1-alpha)-alpha*lambda/(1+|xi|^2)`. The relative entropy identity linearizes to the same quadratic dissipation.

## Three distinct parameter boundaries

- **Certified theorem of this proof chain:** `0<alpha<alpha_*`, with `alpha_*=0.719996866730983...`, i.e. `mu/chi>1.388894933029805...`.
- **Endpoint of the scalar KL closure:** at `alpha=alpha_*`, the guaranteed density floor `L(alpha)` satisfies exactly `Theta(L(alpha))=alpha`. Beyond this endpoint the scalar lower bound fails to meet the strict entropy criterion. This is a limit of the *specified estimate chain*, not a counterexample to stability.
- **Endpoint of positivity obtained solely from the signal cap:** `kappa(alpha)>alpha` precisely for `0<alpha<4/5`. At `alpha>=4/5` the signal upper bound `V<=1/kappa` alone cannot force a positive density lower bound through the basic logistic subsolution. Other proofs of persistence may still apply.

The identity `beta*(1-r)^2=1-kappa(alpha)` shows that the nonnegative square discarded in the signal upper comparison remains nonzero at the spatially homogeneous equilibrium. This is one identifiable loss to target when seeking stability in the entire `alpha<1` regime.

## Adversarial review and limitations

- The endpoint is **not claimed to be optimal for the PDE**, for all Lyapunov functionals, or for all pointwise signal bounds. It is optimal for the stated one-parameter square family under nonnegative coefficient disposal and the ensuing scalar comparison/KL criterion.
- Pointwise estimates involving the Bessel resolvent are justified for smooth functions with bounded derivatives at positive times. Approximation or standard smoothing justifies their use for bounded `BUC` data.
- The maximum principle on `R^d` is applied to spatial constants with bounded drift and coefficients. Its hypotheses hold after the uniform upper comparison.
- The entropy of a bounded nondecaying perturbation can be infinite globally. The manuscript uses integrable exponential weights and estimates uniform in the center.
- The nonnegative weighted `q Bq` pairing depends on the weight slope. The cross term is absorbed explicitly for `epsilon<2`.
- The standard positive-time parabolic Hölder estimate and classical existence/continuation theory are used as established PDE input; the note supplies the special computations that determine the new coefficient range.
- The computed threshold and numerical checks do not verify every analytic passage. No general-`alpha<1` stability theorem is claimed.

## Writing review

- Uses `amsart`, an English abstract, named author, and a single reference whose bibliographic data were checked against the published JDE article.
- Preliminaries begin with **Notations and conventions**; function spaces, kernel, parameters, equilibrium, constant dependencies and scalar auxiliary functions appear before their use.
- Mathematical objects `u,v,alpha,kappa,L,Theta` are distinguished from proof-only variables `r,s,a,T,epsilon,y`; abbreviations are introduced only where needed.
- Each use of nonnegativity, comparison, and strictness has a named function or operator as its subject.
- No undefined `admissible`, `compensated` or generic coercivity terminology; no unnecessary notation macros; prose paragraphs have no manual fixed-width line breaks.
- Principal assertions and proof dependency ordering have been audited; numerics are labeled approximations to an analytically defined unique root.

## Compilation

Command:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error -output-directory=build dimension_independent_stabilization.tex
```

Engine: pdfLaTeX (TeX Live installed). Final manuscript is 8 pages. Automated log scan checks duplicate/undefined labels, citations and overfull boxes. The PDF is rendered and visually inspected on page samples.
