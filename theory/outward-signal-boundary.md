# A signal maximum can turn from decreasing to growing

For $\alpha=0.914$ and every $\lambda\ge3000$, there are smooth positive
even initial densities on the real line whose actual signal maximum is
above one and first decreases, then increases over a short positive
time interval. The densities lie in a common range
$0.526<u_0<1.903$.

Write $H=v_\tau(0)$, where $\tau=\lambda t$. A one-parameter family
contains an initial state with

$$
H=0,\qquad H_\tau=v_{\tau\tau}(0)>0.039.
$$

The PDE therefore points into positive signal growth at this boundary.
Nearby initial states on the $H<0$ side cross into $H>0$. This establishes
one actual change from decreasing to increasing, with the maximum
remaining at the origin for the interval used in the proof.

The [complete proof](../verification/dynamics-20261026/capacity/outward-signal-boundary.md)
varies the signal-height parameter of the preceding
[accelerating-peak family](accelerating-signal-peak.md). It fixes a common
small heat smoothing first, then fixes $\lambda$, then locates the unique
zero-velocity state. Rational Bernstein bounds certify the whole height
interval, and the complete second derivative includes all diffusion terms.

Thus $H\le0$ is not a forward-invariant region in this positive bounded
state class. A lifetime estimate for one growth episode needs an
additional budget for later entries into growth. The result concerns
signal-maximum growth and establishes one crossing.

The [exact replay](../verification/dynamics-20261026/capacity/verify_outward_boundary.py)
and [independent reconstruction](../verification/dynamics-20261026/capacity/check_outward_boundary_independently.py)
accompany the [independent AI review](../docs/reviews/outward-signal-boundary-20261026.md).
External PDE review is pending. Completed on 2026-10-26.
