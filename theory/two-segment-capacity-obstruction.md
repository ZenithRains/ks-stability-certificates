# A two-segment upper trial for the static signal capacity

Consider the one-dimensional normalized logistic Keller–Segel system on
$\mathbb R$, with $0<\alpha<1$ and $\lambda>0$. Write
$B=(I-\partial_x^2)^{-1}$, $v=Bu$, and

$$
\mathcal Q_\alpha[u,v]
=(1-\alpha)B(u^2)+\frac\alpha2\bigl(v^2+B(v^2)\bigr)
+\frac\alpha2(v')^2+\frac{3\alpha}{2}B((v')^2)
+\alpha B((v'')^2).
$$

This note gives an explicit admissible upper trial for the pointwise capacity
based on a density floor and a prescribed signal value. Set

$$
\alpha_0=\frac{183}{200},\qquad
 a_* =\frac{88322936933}{170000000000},\qquad
 V_* =\frac{10446322749}{10000000000}.
$$

These constants obey the exact scalar-comparison identity

$$
 a_* =\frac{1-\alpha_0V_*}{1-\alpha_0}.
$$

**Claim.** There is an even, bounded, uniformly continuous density $u\ge a_*$,
whose signal has its global maximum $V_*$ at zero, such that

$$
\mathcal Q_{\alpha_0}[u,Bu](0)<\frac{1044607}{1000000}
<V_*-\frac1{40000}.
$$

For this fixed profile, $\mathcal Q_\alpha(0)$ is strictly decreasing in
$\alpha$. The same strict bound holds for every $\alpha\in[\alpha_0,1]$.
Smooth bounded densities with the same floor, the same signal maximum, and the
same strict inequalities are obtained by convolution and normalization.

## The explicit density

Let $L=9/5$ and define the even, continuous, piecewise linear function

$$
 f(s)=
 \begin{cases}
 1-11s/36,&0\le s\le L,\\
 9/10-s/4,&L\le s\le2L,\\
 0,&s\ge2L.
 \end{cases}
$$

Its three knot values are $1,9/20,0$. In particular $f\ge0$ and $f$ is
nonincreasing on the positive half-line. Put

$$
 E=e^{-L},\qquad
 D=\frac{25}{36}+\frac E{18}+\frac{E^2}{4},\qquad
 t=\frac{V_*-a_*}{D},\qquad
 u=a_*+tf,\qquad v=a_*+tBf.
$$

All defining parameters except the explicitly displayed exponential are
rational. The exact audit gives $t>0$ and $a_*+t<63/50$.

To calculate $Bf$, the initial slope and the two slope jumps are

$$
 m_0=-\frac{11}{36},\qquad j_1=\frac1{18},\qquad j_2=\frac14.
$$

The distributional identity

$$
 f''=2m_0\delta_0+j_1(\delta_L+\delta_{-L})
                     +j_2(\delta_{2L}+\delta_{-2L})
$$

and the kernel $B(x)=e^{-|x|}/2$ give

$$
 F(s):=Bf(s)=f(s)+m_0e^{-s}
 +\frac{j_1}{2}\bigl(e^{-|s-L|}+e^{-s-L}\bigr)
 +\frac{j_2}{2}\bigl(e^{-|s-2L|}+e^{-s-2L}\bigr),\quad s\ge0.
$$

Therefore $F(0)=D$ and $v(0)=V_*$. Equivalently, on the three consecutive
intervals one has $F=f+A e^s+C e^{-s}$, with coefficients

| Interval | $A$ | $C$ |
|---|---|---|
| $[0,L]$ | $E/36+E^2/8$ | $-11/36+E/36+E^2/8$ |
| $[L,2L]$ | $E^2/8$ | $-11/36+(E^{-1}+E)/36+E^2/8$ |
| $[2L,\infty)$ | $0$ | $-11/36+(E^{-1}+E)/36+(E^{-2}+E^2)/8$ |

The identities $F-F''=f$ and continuity of $F,F'$ follow directly from the
kernel formula. Since $f$ is continuous, $F$ belongs to $C^2(\mathbb R)$.
Convolution by a nonnegative even decreasing kernel preserves evenness and
monotonicity. Thus $v'(0)=0$ and $v$ has its global maximum at zero.

## The actual signal quadratic

Use the half-line weighted integrals

$$
 U_2=\int_0^\infty e^{-s}u(s)^2\,ds,\qquad
 U_V=\int_0^\infty e^{-s}u(s)v(s)\,ds,\qquad
 V_2=\int_0^\infty e^{-s}v(s)^2\,ds.
$$

Evenness identifies these with the corresponding full resolvent values at
zero. Integration by parts, using $v'(0)=0$ and boundedness at infinity, gives

$$
 U_V=\frac{V_*^2}{2}+\frac{V_2}{2}
     +\int_0^\infty e^{-s}v'(s)^2\,ds.
$$

Also $v''=v-u$, so

$$
 \int_0^\infty e^{-s}v''(s)^2\,ds=U_2-2U_V+V_2.
$$

Substitution into the defining quadratic yields the exact formula

$$
 \boxed{\quad \mathcal Q_\alpha(0)
 =U_2-\frac\alpha2U_V+\frac{3\alpha}{4}V_2
       -\frac\alpha4V_*^2.\quad}
$$

The quadratic is affine in $\alpha$. The exact interval audit establishes

$$
 \mathcal Q_{\alpha_0}(0)<\frac{1044607}{1000000},\qquad
 \frac{d}{d\alpha}\mathcal Q_\alpha(0)<-\frac9{100}.
$$

The decimal values locate the exact enclosures:

$$
 \mathcal Q_{\alpha_0}(0)=1.044606422498717516\ldots,\qquad
 V_*-\mathcal Q_{\alpha_0}(0)=0.00002585240128248\ldots,
$$

$$
 \frac{d}{d\alpha}\mathcal Q_\alpha(0)
 =-0.090093081947836199\ldots.
$$

Every required integral is elementary: the above expressions for $u,v$ produce
finite sums of $s^d e^{ks}$, with $d\le2$ and integer $k$. The endpoints
$0,L,2L$ turn every exponential into an integer power of $E$. The tail terms
have negative exponents after multiplying by $e^{-s}$.

## Exact replay and smooth approximation

Run `python verification/continuum-20261016/static-capacity/audit_two_segment_trial.py`
from the repository root. The program uses only `fractions`,
`math`, `json`, and `pathlib`. To enclose $e^L$, it sums the positive Taylor
series through degree $64$ and bounds the remaining terms by a geometric
series with ratio $L/66<1$. It takes the reciprocal to enclose $E=e^{-L}$.
All later operations use rational interval endpoints, rounded outward to the
rational grid $10^{-60}\mathbb Z$.

The program evaluates both the boxed identity and the original positive
resolvent expression for $\mathcal Q_\alpha$. Both enclosures overlap and
have width below $10^{-40}$. It checks the rational strict inequalities
above; decimal displays take no part in acceptance.

Let $T_\varepsilon$ be the heat semigroup and set

$$
 f_\varepsilon=T_\varepsilon f,\qquad
 F_\varepsilon=Bf_\varepsilon=T_\varepsilon F,\qquad
 t_\varepsilon=\frac{V_*-a_*}{F_\varepsilon(0)},
$$

$$
 u_\varepsilon=a_*+t_\varepsilon f_\varepsilon,\qquad
 v_\varepsilon=a_*+t_\varepsilon F_\varepsilon.
$$

These fields are smooth and bounded, $u_\varepsilon\ge a_*$,
$v_\varepsilon=Bu_\varepsilon$, and $v_\varepsilon(0)=V_*$. The Gaussian and
resolvent kernels preserve even decreasing functions, so zero remains a global
signal maximum. Uniform convergence of $f_\varepsilon,F_\varepsilon$ and
$v_\varepsilon''=v_\varepsilon-u_\varepsilon$, or the boxed quadratic formula,
proves convergence of $\mathcal Q_\alpha(0)$. The strict gap and the negative
slope persist for small $\varepsilon$. Since the quadratic is affine in
$\alpha$, one sufficiently small $\varepsilon$ works on the whole compact
interval $[\alpha_0,1]$.

Consequently, for every floor $a\le a_*$ and every
$\alpha\in[\alpha_0,1]$, the smooth pointwise capacity at signal value $V_*$
satisfies

$$
 \mathfrak C_{\alpha,a}(V_*)<V_*,
$$

even with the additional requirement that the signal attain its global
maximum at the tested point. This supplies a strict obstruction to a scalar
signal reaction barrier at $V_*$ based solely on the density floor. The
conversion to a complete feedback-chain statement requires the separate
initialization and scalar-comparison hypotheses.

The [comparison and entropy ceiling theorem](static-comparison-entropy-ceiling.md)
uses this trial to control every stage of the specified proof mechanism.
The [independent review](../docs/reviews/static-capacity-20261016.md) records
separate symbolic integration and rational interval verification.
