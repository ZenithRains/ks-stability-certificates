# A signal maximum that grows and accelerates

There is a smooth even density on the real line with
$0.526<u_0<1.901$ whose actual signal maximum satisfies, simultaneously
for every $\alpha\in[0.914,1]$ and $\lambda\ge3000$,

$$
v_\tau(0,0)>10^{-4},\qquad v_{\tau\tau}(0,0)>0.019,
\qquad \tau=\lambda t.
$$

The maximum remains at the origin, and both signs persist for a short
positive interval at each fixed parameter pair. The density range is
fixed throughout the initial-data family.

The construction uses a positive background and an even polygon with
shape values $1,2/5,0$ at $0,1/4,5/2$, followed by heat smoothing. Its
amplitude sets the unsmoothed signal peak to $1.001$. The
[full proof](../verification/dynamics-20261026/capacity/accelerating-signal-peak.md)
retains the exact signal velocity and every diffusion term in its second
time derivative. A common sufficiently small smoothing works for the
entire stated parameter range; its numerical size is an existence
threshold in the analytic proof.

This complements the [earlier capacity-state dynamics](capacity-state-dynamics.md),
whose specific smoother-shaped obstruction had an initially decreasing
reaction gap. Within positive density bounds, the initial direction of
signal growth depends on spatial shape. A general lifetime argument needs
to control that changing shape or its accumulated effect.

The [rational interval verifier](../verification/dynamics-20261026/capacity/verify_accelerating_peak.py)
certifies the complete coefficient interval. The
[independent AI review](../docs/reviews/capacity-20261026.md)
checks the full-PDE identities, smoothing limit and maximum persistence.
External independent PDE review is pending. The October 16 candidate was
reconstructed and checked on October 26.
