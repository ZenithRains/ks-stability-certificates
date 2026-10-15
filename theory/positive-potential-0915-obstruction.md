# Exact zero optimum on a positive-potential comparison rectangle

This result concerns the continuous one-dimensional positive-potential entropy criterion for the normalized logistic Keller–Segel model in [model.md](../docs/model.md). The underlying general-data problem has every positive growth rate, global bounded classical whole-space solutions and positive-infimum bounded uniformly continuous initial density. The theorem below determines the algebraic entropy optimum on a stated rectangle. The accepted general-data coefficient record remains `73/80`; external independent PDE review is pending.

## The fixed rectangle and exact optimum

Set

$$\alpha_0=\frac{183}{200},\qquad a=\frac{5187367273}{10000000000},\qquad V=\frac{5223537581}{5000000000},\qquad M=\frac{30903287963}{5000000000}.$$

For the regular, absolutely continuous and completed BV classes defined in [continuous entropy optimization](continuum-entropy-optimization.md),

$$\boxed{P_{\rm reg}(\alpha_0;R)=P_{\rm ac}(\alpha_0;R)=P_{\rm BV}(\alpha_0;R)=0.}$$

Consequently the full convex entropy family on this rectangle has no strictly positive uniform quadratic dissipation margin.

The proof is the fixed [180-state rational certificate](../counterexamples/positive-potential-0915/dual.json). Its normalized weights are strictly positive and sum to one exactly. The established research replay checks all 334 one-sided density-kernel endpoints, all 24 signal-kernel intervals and the scalar positive-potential coefficient. Every bound is at most zero; the scalar coefficient is exactly zero. A separate Fraction implementation verifies the same bounds by midpoint active sets.

## Why the certificate proves the claim

Let `W_i=(s_i-1)^2+(r_i-1)^2` and let `w_i` be the artifact's normalized `D_weight`. Define `y_i=w_i/W_i`. Every `W_i` and `y_i` is positive and

$$\sum_i y_iW_i=1.$$

For `k=h'' >= 0`, `m=G'-c*alpha_0*r >= 0` and `c>=0`, the exact curvature representation is

$$\sum_i y_iJ(s_i,r_i)=\int A_y(t)k(t)\,dt+\int B_y(t)m(t)\,dt+cC_y.$$

The certificate gives `A_y<=0`, `B_y<=0`, and `C_y=0` over the complete intervals. Hence the right side is at most zero. A joint inequality `J>=delta W` with `delta>0` would make the left side at least `delta`, proving the obstruction. The same calculation integrates against the nonnegative curvature measures in the completed BV class, since both one-sided kernel endpoints are checked. It also applies to convex C1 density entropies through their curvature measures.

The normalized regular supremum is at least zero by the lower-endpoint multiplier boundary-layer construction. In the completed BV problem, a unit multiplier atom at the lower endpoint attains zero. The three stated values therefore equal zero.

## The geometric correction that exposed zero

The earlier positive upper bound was dominated by its smallest-density state at `(a,V)`. Its density kernel started at

$$a[1-(1-\alpha_0)a-\alpha_0V]=\frac{8885960138649}{20000000000000000000000}>0.$$

Move that support point to the exact characteristic position

$$s_0=\frac{1-\alpha_0V}{1-\alpha_0}=\frac{44092622677}{85000000000},\qquad s_0-a=\frac{1713}{170000000000}>0.$$

This point belongs to the original rectangle. The density kernel vanishes on `[a,s0)` and begins at exactly zero on the right of `s0`. Rational reconstruction then produces the positive 180-state ray with zero upper. The retained [support control](../verification/continuum-20261015/zero-0915-support-control.json) restores that first state to `a`, preserves the normalized weights and confirms that a claimed zero upper is rejected.

## Support containment and coefficient monotonicity

The support lies in

$$\left[\frac{44092622677}{85000000000},\frac{185903287963}{160000000000}\right]\times\left[\frac{38395789091}{40000000000},\frac{5223537581}{5000000000}\right].$$

The same obstruction holds on every comparison rectangle containing these states and the equilibrium. Outside their coordinate ranges, the corresponding curvature kernels are zero.

It also extends to every `alpha_1` with `alpha_0<=alpha_1<1` on such a rectangle. Indeed, if a positive-margin witness existed at `alpha_1`, set `theta=alpha_0/alpha_1`, keep `h`, and set `G_0=theta G_1`, `c_0=theta c_1`. Then

$$J_{\alpha_0}=\theta J_{\alpha_1}+(1-\theta)s(s-1)h'(s),$$

$$G_0'-c_0\alpha_0r=\theta(G_1'-c_1\alpha_1r)+\theta c_1(\alpha_1-\alpha_0)r\ge0.$$

Convexity and the anchor `h'(1)=0` give `s(s-1)h'(s)>=0`, so this would produce a positive margin at `alpha_0`, a contradiction.

The support-containment hypothesis specifies the scope of this coefficient obstruction. Improvements to comparison bounds remain a separate optimization variable, as do stability arguments using additional trajectory or spatial information.

## Exact reproduction

From the repository root:

```sh
python verification/continuum-20261015/dual/replay_mass_dual.py counterexamples/positive-potential-0915/dual.json
python verification/continuum-20261015/reviews/independent_kernel_dual.py --mass-upper counterexamples/positive-potential-0915/dual.json
```

The [exact receipt](../verification/continuum-20261015/zero-0915-receipt.json) and [separate AI review](../verification/continuum-20261015/reviews/zero-0915-independent-review.json) bind the fixed data, original proposal, frozen replay sources and scope. Both arithmetic programs use standard-library rational arithmetic.
