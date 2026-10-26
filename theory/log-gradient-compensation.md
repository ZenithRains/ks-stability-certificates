# Exact log-gradient cancellation and the limit of fixed density weights

On the one-dimensional circle, set

$$
J=\langle\log v-\log u\rangle,\qquad
G_w=\frac12\langle w(u)|(\log u)_x|^2\rangle,
\qquad v=(I-\partial_{xx})^{-1}u.
$$

For $w=1$, the principal cross term in $J_\tau$ cancels exactly with
that in $(G_1)_\tau$. The complete remaining identity contains a local
gradient-production coefficient and a nonlocal correlation. The
[full proof](../verification/dynamics-20261026/entropy/log-gradient-compensation.md)
derives both expressions from the PDE and shows that the correlation is
nonpositive on the even monotone single-peak class. Its sign on general
positive states remains an open question in this note.

There is nevertheless a fixed-density-box obstruction to monotonicity.
For every fixed positive $C^2$ weight $w$ on a neighborhood of
$[0.53,2.25]$, independent of the growth rate, smooth positive initial
states and finite growth rates $\lambda_N=N^4$ satisfy

$$
0.53\le u_{\alpha,N}\le2.25,
\qquad (J+G_w)_\tau(0)>0
$$

for all sufficiently large $N$, uniformly for $\alpha\in[0.9,1]$.
The construction and the threshold on $N$ may depend on $w$.

The mechanism is visible in one exact coefficient. At a density--signal
pair satisfying the local reaction balance
$(1-\alpha)u+\alpha v=1$, the gradient-production coefficient becomes

$$
\frac12w(u)[(2\alpha-1)u-1].
$$

The derivative of $w$ drops out. This coefficient is positive at the
pair $u=2$, $v=2-1/\alpha$ in the stated coefficient interval. The proof
realizes that pair with an actual smooth elliptic background, then adds
small high-frequency oscillations locally. Positive production grows as
$N^2$, while the other terms stay bounded at $\lambda_N=N^4$.

This result addresses a single weight fixed across growth rates.
Weights depending on the growth rate, the signal, or further spatial
information require separate analysis. The derivative statement is at
the initial time and is distinct from a lifetime or convergence theorem.

The [finite algebra check](../verification/dynamics-20261026/entropy/check_log_gradient_constants.py)
and [independent general-jet reconstruction](../verification/dynamics-20261026/entropy/independent_log_gradient_checks.py)
accompany the [independent AI review](../docs/reviews/log-gradient-20261026.md).
The full proof records the relationship to existing Fisher-information
methods. External PDE review is pending. Completed on 2026-10-26.
