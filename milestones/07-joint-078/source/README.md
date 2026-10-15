# Nonlinear elliptic multiplier: chi/mu <= 39/50

The main proof is `nonlinear_elliptic_multiplier.tex`; its compiled PDF is included. It assumes a global bounded classical solution on R^d with BUC initial density and positive initial infimum, as in the preceding research notes. The theorem proves exponential stabilization under mu >= 50 chi / 39, independently of space dimension and growth rate. Decay constants may depend on both.

## Reproduce the exact proof certificate

Run `python certify_joint.py` in this directory. The only nonstandard dependency is SymPy. The verifier reads the fixed integers in `joint_coefficients.json`, reconstructs h and G using rational arithmetic, checks the C^2 join and the comparison bounds, and verifies all polynomial inequalities by rational Bernstein subdivision. It writes `joint_certificate.json`. No floating-point optimizer, numerical PDE solver, or mesh sampling is used for acceptance.

The coefficients describe a degree-20 polynomial entropy below equilibrium, a degree-14 polynomial entropy above equilibrium, and a degree-13 signal multiplier. Their domains are u in [183/1000,23/5] and v in [183/1000,1231/1000]. The certified inequalities are h'' >= 1/100, G' >= 1/200, and the joint coercivity inequality with coefficient 1/20000.

The equilibrium zero in the joint polynomial is handled by dividing by the exact squared radial factor on two triangles in each of four rectangles. Eleven polynomial checks use 137 certified rational subrectangles/subintervals. Maximum subdivision depth is 9.

## Separate diagnostics

`independent_crosscheck.py` evaluates one- and two-dimensional periodic fields and independently differentiates the weighted density entropy and elliptic pairing. It uses NumPy and is a diagnostic, separate from the exact proof. `check_piecewise_join.py` uses split quadrature across u=1 to check the C^2 join and the entropy identity; it additionally uses SciPy. Logs are included.

`audit.md` records the mathematical audit, execution method, and artifact checks. No claim is made that 39/50 is the optimal endpoint of the new joint criterion. Earlier scalar-method exclusion certificates have different hypotheses and remain separate.
