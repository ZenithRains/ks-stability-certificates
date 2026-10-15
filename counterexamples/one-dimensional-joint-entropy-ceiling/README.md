# One-dimensional joint-entropy ceiling at alpha = 91/100

Research date: 2026-10-15. The model is the normalized parabolic–elliptic logistic Keller–Segel system on the whole line. This is an exact obstruction to the comparison-square and joint-entropy recipe `ks-joint-entropy-1d-v1`. Its algebraic scope includes every convex C1 density entropy h and every signal multiplier G anchored by h(1)=h'(1)=G(1)=0; it includes arbitrary polynomial degrees and arbitrary function families.

## Uniform square bound

For any alpha in [alpha0,1), where alpha0 = 91/100, write the square parameters S,P>0 and

K=1-alpha/2+P(1+S),
c0=alpha/2-P(P+S+1),
c1=2-alpha/2-(S²+S-2P).

Assume c0,c1>=0. Then K<=1-P². Set the exact rational constants

Kbar=957/1000, Pbar=41473/200000, Sbar=24663/25000.

They satisfy

Pbar²>1-Kbar,
Sbar²+Sbar-2Pbar>2-alpha0/2,
1-alpha0/2+Pbar(1+Sbar)<Kbar.

If K>Kbar, the first inequality and K<=1-P² imply P<Pbar. The c1 inequality and S>0 imply S<Sbar. Consequently K<=1-alpha0/2+P(1+S)<1-alpha0/2+Pbar(1+Sbar)<Kbar, a contradiction. Thus K<=957/1000 throughout alpha in [91/100,1).

## Forced rectangle

For alpha0=91/100, the largest possible density lower capacity under this bound is

a_cap=(1-alpha0/Kbar)/(1-alpha0)=4700/8613.

The smallest possible signal upper capacity is 1/Kbar=1000/957. The density upper comparison capacity is at least

(1-alpha0*a_cap)/(1-alpha0)=433600/77517.

The rational inner rectangle

[a*,M*] × [a*,V*]
= [5457/10000,3496/625] × [5457/10000,104493/100000]

lies strictly inside every admissible comparison rectangle at alpha0. The same inclusion holds at larger alpha, because the density lower capacity decreases with alpha for fixed Kbar, and the density upper capacity increases.

## Finite convex-function obstruction

The [fixed artifact](one-d-alpha-091.json) supplies rational density nodes s_i, signal nodes r_j, 72 inequality labels and nonnegative exact rational weights y. Set h_i=h(s_i), p_i=h'(s_i), g_j=G(r_j). Eliminate the three anchored equilibrium variables. For each joint label use

-alpha0(s_i-r_j) h_i
-s_i[(s_i-1)-alpha0(s_i-r_j)] p_i
+(s_i-r_j) g_j
<= -delta[(s_i-1)²+(r_j-1)²].

For each `convex_up` label use the convex supporting-line inequality

-h_i+h_{i+1}-(s_{i+1}-s_i)p_{i+1}<=0.

Divide each row by its largest absolute nonzero free-variable coefficient. The exact weights satisfy A^T y=0 and b^T y=-1. Their nonnegative weighted sum gives 0<=-delta<0 for every delta>0. Neither strict convexity nor monotonicity of G is used by this obstruction.

For an entropy witness at alpha>=alpha0, put theta=alpha0/alpha and replace G by theta G. The identity

R-[alpha0 H+theta G](s-r)
=(1-theta)R+theta{R-[alpha H+G](s-r)}

preserves a strictly positive joint margin, because convexity and the anchors imply R=s(s-1)h'(s)>=0. This produces an excluded alpha0 witness on the forced inner rectangle. Hence the exact obstruction excludes every endpoint alpha in [91/100,1) for this recipe.

## Replay and provenance

The separate [AI review](independent-review.json) reconstructs the dual rows with keyed variables and checks every rational comparison gap. The [positive-potential criterion](../../theory/positive-potential-091.md) adds a nonlocal energy contribution and closes the endpoint `91/100` under its own contract.


`python verify_obstruction_1d.py one-d-alpha-091.json`

uses Python's standard library and exact Fraction arithmetic. The output is `exact-infeasibility-certified`, with 72 dual terms, 174 free variables, A^T y=0 and b^T y=-1. Floating-point linear programming located the support; an exact rational nullspace reconstructed the weights. The clean artifact contains only rational nodes, labels and rational weights. The construction files remain research provenance. The conclusion concerns the stated entropy mechanism; stability of the PDE at these parameters remains the research target.
