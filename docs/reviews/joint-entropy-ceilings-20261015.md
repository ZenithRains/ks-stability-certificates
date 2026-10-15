# AI review of finite obstructions to the frozen rectangle method

Reviewer: Codex AI subagent, sharing the project model and collaborating with
the proposing AI agent. Necessary inequalities and containment directions
were derived separately. A separate Python `Fraction` program reconstructs
the finite rows from their labels and checks the weighted sum without an LP
solver or the proposing agent's verifier. External review remains pending.

The two exact dual certificates are correct. Their scope covers every convex
$C^1$ density entropy $h$ and every signal function $G$, with
$h(1)=h'(1)=G(1)=0$, that would satisfy the strict quadratic joint
inequality on a comparison rectangle admitted by the frozen signal square.
The node constraints apply directly to the values of arbitrary functions.

## Necessary finite rows

At a density node $s_i$ and signal node $r_j$, set
$h_i=h(s_i)$, $p_i=h'(s_i)$, $g_j=G(r_j)$. Taking the negative of
the joint inequality gives
$$
 -\alpha(s_i-r_j)h_i
 -s_i[(s_i-1)-\alpha(s_i-r_j)]p_i
 +(s_i-r_j)g_j
 \le-\delta[(s_i-1)^2+(r_j-1)^2].
$$

Convexity supplies the supporting-line inequality between adjacent density
nodes:
$$
 -h_i+h_{i+1}-(s_{i+1}-s_i)p_{i+1}\le0.
$$
These are exactly the two row types with positive dual weights. The original
search used stronger curvature-normalized right-hand sides, but the same
weighted coefficient cancellation persists with the ordinary convexity
right-hand side zero. Equilibrium variables are removed through their exact
zero normalizations. Each row is divided by the positive maximum absolute
coefficient after that removal.

For the first certificate, 68 joint rows and 46 convexity rows have positive
weights. For the second, the counts are 137 and 93. Independently summing the
scaled rows with their nonnegative rational weights gives an identically zero
coefficient on every remaining $h_i,p_i,g_j$. The right-hand side is
$-\delta J$, where
$$
 J=\sum_{\text{joint rows}}\frac{y_{ij}}{c_{ij}}
       [(s_i-1)^2+(r_j-1)^2]>0.
$$
Thus any such functions would imply $0\le-\delta J<0$. This argument
holds for every $\delta>0$. It uses the ordinary supporting-line property
of convex functions and imposes no condition on the derivative of $G$.

## Containment in every frozen comparison rectangle

The frozen signal constant is
$$
 \kappa=\frac{1-\alpha\eta+
 \sqrt{(1+\alpha\eta)^2-\alpha^2}}2.
$$
At $(\alpha,\eta)=(79/100,0)$, the rational inner rectangle has
$(a_*,V_*,M_*)=(49/500,1239/1000,439/100)$. At
$(81/100,1/4)$, it has $(207/1000,593/500,219/50)$.

Direct rational square comparisons show in each case
$$
 \kappa<1/V_*,\qquad
 \kappa<\frac{\alpha}{1-(1-\alpha)a_*},\qquad
 M_*<\frac{1-\alpha a_*}{1-\alpha}.
$$
The quantities compared with the square root are positive, so the squared
comparisons preserve their directions. Any accepted frozen rectangle
$[a,M]\times[a,V]$ satisfies the opposite strict comparisons with
$a,V,M$. Since $a\mapsto\alpha/[1-(1-\alpha)a]$ increases,
these inequalities force $a<a_*$, $V>V_*$, and then $M>M_*$.
Hence every such comparison rectangle contains the finite obstruction nodes.
The exact containment gaps are recorded in [the independent replay](../../counterexamples/joint-entropy-ceilings/independent-review.json).

The exclusion also applies to higher endpoints of the same frozen track.
On the relevant intervals $\kappa_\eta(\alpha)$ decreases. The density
lower capacity $L(\alpha,\kappa)=(1-\alpha/\kappa)/(1-\alpha)$
decreases in $\alpha$ and increases in $\kappa$, while the density
upper capacity increases in $\alpha$. Thus a higher-endpoint comparison
rectangle also contains the stated inner rectangle. Scale its multiplier by
$\theta=\alpha_*/\alpha$, where $\alpha_*$ is the relevant obstruction
endpoint. Convexity gives $R\ge0$, so the exact affine entropy identity
retains the positive joint margin $\theta\delta$ at $\alpha_*$.
The same finite dual contradiction then applies.

The clean certificates use the ordinary convexity right-hand side zero and
normalize the weights to $A^Ty=0$, $b^Ty=-1$, and $J=1$ exactly.
The obstruction concerns the frozen signal-square and
rectangle family at the stated coefficients. Stronger comparison mechanisms,
including the new one-dimensional resolvent square, provide a distinct route
for larger coefficients.

The reviewed clean artifact SHA-256 values are:

| Artifact | SHA-256 |
| --- | --- |
| `all-alpha-079.json` | `937495fccd625698131302326ab0555d3b552db1d5e966191f994ce587980115` |
| `four-alpha-081.json` | `be75bf112804748ee1b39a7a2338293a0388442e6aa7ed7c03d45c584285036e` |

The exact dual sums and independently regenerated containment margins are
preserved in [the independent replay](../../counterexamples/joint-entropy-ceilings/independent-review.json). Optimizer
outputs and floating-point weights play no role in this verification.
