# Independent review of the full-flow Jensen growth results

Review date: 2026-10-16. Reviewer: a separate AI research agent from the author. This review checks the mathematical argument and independently reproduces its finite algebra. External PDE review remains a separate project status.

Reviewed manuscript: `jensen_bad_state_lifetime.md`, SHA256
`a931243158424719ac887d0b8e93a671dcffdc54a51d5494681acc7fed54cb3d`.

**Conclusion:** the displayed identities, exact examples, arbitrarily long reaction-time growth theorem, and extension to every fixed $0<\alpha<1$ are valid with the manuscript's stated quantifiers. No numerical trajectory is needed for these conclusions.

## Full-PDE identities

The first variation of
$J(u)=\langle\log Bu-\log u\rangle$ is
$B(1/Bu)-1/u$. Testing the complete density equation gives

$$
J_t=-I_u+I_v+\lambda[\alpha T-A].
$$

Both taxis contributions have the stated positive sign inside $T$; in particular the second is $\langle u\nabla v\cdot\nabla B(1/v)\rangle$. The reaction contribution equals $-\lambda\langle[B(u^2)-v^2]/v\rangle$. The identity

$$
B(u^2)-v^2=B[(\Delta v)^2+2|\nabla v|^2]
$$

follows by expanding $u=v-\Delta v$. For the gap decomposition, integration by parts gives $\langle(u-v)/v\rangle=-I_v$, confirming the sign in the manuscript's formula (4). No assumption on the sign of $I_u-I_v$ is used.

## Independent finite algebra

The accompanying `review_exact.py` uses Laurent Fourier coefficients and exact quadratic convolution, followed by integration through residues inside the unit circle. It imports neither the author's scripts nor their numerical outputs. For the density denominator the interior pole is $-3/4$; for the signal denominator it is $-1/7$. The pole at zero from the Laurent representation is included. This provides an independent integration procedure from the cosine inverse-moment recurrence.

The complete first, second and third time jets reproduce every fraction in examples A and B. In particular, the low-mean example gives

$$
J_\tau=\frac{6290527}{35280000000}>0,
\quad
J_{\tau\tau}=\frac{36332033826840184481}{209105971200000000000000}>0,
$$

and a positive third derivative. The inviscid first derivative at mean one is independently
$D(f)=929611/50400000>0$. All generated Fourier modes of each finite jet are retained; this computation makes no Galerkin closure.

Consequently the stated obstruction to $J+cJ_\tau$, with constant $c\ge0$, follows directly. It concerns this particular correction and does not extend to arbitrary state-dependent coefficients without their extra derivative terms.

## Arbitrarily long prescribed reaction time

For $u=me^\tau w$, the complete PDE becomes

$$
w_\tau=\varepsilon w_{xx}+me^\tau N(w),\qquad
N(w)=-\alpha(Bw)_xw_x-(1-\alpha)w^2-\alpha wBw.
$$

The maximum and minimum comparisons in the manuscript hold for $0<\alpha<1$. They use the original transport term and retain $\varepsilon w_{xx}$. The periodic $H^r$ energy estimate is uniform as $\varepsilon\downarrow0$: diffusion is dissipative, the top transport derivative is integrated by parts, and the Bessel operator gains two derivatives. A small value of $m(e^T-1)$ therefore supplies a uniform smoothness bound over the prescribed interval.

The Duhamel estimate

$$
\sup_{[0,T]}\|w-f\|_{H^{r-1}}
\le C_f[\varepsilon T+m(e^T-1)]
$$

uses $f\in H^{r+1}$, available for the smooth chosen datum. For $r\ge4$ in one dimension this controls a positive $C^1$ neighborhood. In that neighborhood $D(w)\ge D(f)/2$ and $|H(w)|$ is bounded. Choosing $m$ first and then $\varepsilon$ proves the positive derivative on the entire interval, with all chosen parameters finite.

The quantifiers are

$$
\forall T>0\quad\exists m>0,\lambda>0
\quad\forall\tau\in[0,T]: J_\tau>0.
$$

The period and $\alpha=19/20$ stay fixed in the explicit version. Both the initial floor and the derivative margin can decrease with $T$, and $\lambda$ can increase. The original-time interval is $[0,T/\lambda]$. This proves no arbitrarily long original-time interval at fixed $\lambda$, and does not contradict a lifetime estimate using a fixed positive floor or a fixed derivative margin.

## Every fixed positive alpha in the project range

For a smooth $g\not\equiv0$, $0\le g\le1/2$, vanishing on an interval, the periodic Bessel signal has a strictly positive lower bound. With $f_\delta=g+\delta$, the reaction term $A$ and the second taxis term stay uniformly bounded. The first taxis term is

$$
\langle(f_\delta-Bf_\delta)\log f_\delta\rangle,
$$

and its contribution on the zero interval grows at least as a positive constant times $\log(1/\delta)$. All other contributions have a uniform lower bound because $f_\delta\le1$. This proves $D(f_\delta)>0$ for every fixed $\alpha>0$, after choosing $\delta$ sufficiently small. For $0<\alpha<1$, fixing that smooth positive profile allows the preceding lifetime proof to apply without changing its quantifiers.

The manuscript therefore establishes long reaction-time growth of this Jensen gap along the genuine PDE. It makes no claim of instability or of a lifetime obstruction for every possible entropy.

## Integrated file mapping

The manuscript hash in this review refers to the byte-preserved source at `verification/dynamics-20261016/jensen/jensen_bad_state_lifetime.md`. The corresponding theory page changes mathematical delimiters and adds navigation. Independent review programs are retained under `verification/dynamics-20261016/constraints-review/` and `verification/dynamics-20261016/jensen/`.
