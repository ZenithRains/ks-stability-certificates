# Quartic growth after exact cubic cancellation

Reconstructed and checked on 2026-10-26 from the candidate recorded on
2026-10-16. This is a negative result for one precisely specified energy
construction. It concerns the complete one-dimensional periodic PDE.

## Statement

Let the spatial period be pi, let lambda=100, and use reaction time tau=100t:

\[
 u_\tau=\frac1{100}u_{xx}-\alpha(uv_x)_x+u(1-u),
 \qquad v=(I-\partial_{xx})^{-1}u.
\]

For every alpha in [9/10,1], there is a unique symmetric,
translation-invariant homogeneous cubic correction of the quadratic energy
that cancels its entire cubic derivative. Denote the resulting functional
by E_NF. For every theta in [99/100,1], the positive smooth initial state

\[
 u_\theta(x)=1+\theta\left[-\frac3{10}
                          +\frac{133}{200}\cos(2x)\right]
\]

satisfies

\[
 \frac7{200}\le u_\theta\le\frac{273}{200},\qquad
 E_2(u_\theta)<E_{\rm NF}(u_\theta)<\frac{17}{10}E_2(u_\theta),
 \qquad
 \left.\frac{dE_{\rm NF}}{d\tau}\right|_{u=u_\theta}>\frac1{200},
                                                        \tag{1}
\]

where E_2=< (u-1)^2 >/2 and averages are normalized by the period. Thus the
canonical correction remains positive and comparable to E_2 on this
family, while its full-PDE derivative is strictly positive. The physical
time derivative in (1) is greater than 1/2.

## The complete Fourier calculation

Write q=u-1 and q(x)=sum_n q_n exp(2inx), with q_(-n)=conjugate(q_n).
The complete mode equations are

\[
 (q_n)_\tau=-d_nq_n+\sum_{j+k=n}N(j,k)q_jq_k,
\]

\[
 d_n=\frac{n^2}{25}+1-\alpha+\frac{\alpha}{1+4n^2},
 \qquad
 N(j,k)=-1+2\alpha(j+k)
 \left[\frac{j}{1+4j^2}+\frac{k}{1+4k^2}\right].            \tag{2}
\]

The quadratic energy derivative is

\[
 (E_2)_\tau=-\sum_n d_n|q_n|^2
             +\sum_{a+b+c=0}C(a,b,c)q_aq_bq_c,
\]

where all sums use ordered indices and

\[
 C(a,b,c)=\frac{N(a,b)+N(b,c)+N(c,a)}3
       =-1+\frac{2\alpha}{3}
           \left[\frac{a^2}{1+4a^2}+
                 \frac{b^2}{1+4b^2}+
                 \frac{c^2}{1+4c^2}\right].               \tag{3}
\]

Define

\[
 h(a,b,c)=\frac{C(a,b,c)}{d_a+d_b+d_c},\qquad
 E_3(q)=\sum_{a+b+c=0}h(a,b,c)q_aq_bq_c,
 \qquad E_{\rm NF}=E_2+E_3.                              \tag{4}
\]

For alpha<=1, all d_n are strictly positive. In fact their continuous
frequency lower bound is 19/100: if s=4n^2, then
d_n>=s/100+1/(1+s)>=19/100. Thus the denominators in (4) never vanish.
The linear derivative of each ordered cubic monomial is
-(d_a+d_b+d_c)q_aq_bq_c. Equating each cubic coefficient to the negative
of (3) therefore determines h uniquely in the stated symmetric class.

The resulting identity for the full PDE is

\[
 \frac{dE_{\rm NF}}{d\tau}
 =-\sum_n d_n|q_n|^2+R_4(q),                             \tag{5}
\]

\[
 R_4(q)=3\sum_{j+k+b+c=0}
 h(j+k,b,c)N(j,k)q_jq_kq_bq_c.                           \tag{6}
\]

Equations (2)--(6) hold for smooth periodic solutions. For instance,
smooth Fourier coefficients decay sufficiently fast to justify every
sum and differentiation. The cubic form itself is absolutely convergent
on the Wiener algebra because h is bounded. The factor N has at most
polynomial growth, so (6) is absolutely convergent on smooth states.

Although u_theta has only the modes 0 and +/-1, the derivative (6)
includes j+k=+/-2. These are the second harmonics created immediately by
the complete PDE. They are essential to the result and are retained in
the verifier.

## Exact acceptance on a full parameter rectangle

At theta=1, the nonzero coefficients are q_0=-3/10 and
q_1=q_(-1)=133/400. Therefore

\[
 E_2=\frac{24889}{160000},\qquad
 E_3=\frac9{1000}
 -\frac{159201}{800000}
       \frac{-1+4\alpha/15}{77/25-8\alpha/5}.            \tag{7}
\]

Only the following denominator classes occur in the evaluation of E_3
and R_4:

| Triple | Cubic coefficient C | Denominator d_a+d_b+d_c |
| --- | --- | --- |
| (0,0,0) | -1 | 3 |
| (0,1,-1) | -1+4alpha/15 | 77/25-8alpha/5 |
| (2,-1,-1), or its negative | -1+36alpha/85 | 81/25-216alpha/85 |

The denominator lower bounds on alpha in [9/10,1] are respectively
3, 37/25, and 297/425. Multiply each claim in (1) by their positive
product. The result is an explicit bivariate polynomial in alpha and
theta. Map alpha=9/10+x/10 and theta=99/100+y/100, then convert the
polynomials to the tensor-product Bernstein basis on [0,1]^2.
Every coefficient is strictly positive. The certificate stores the
complete coefficient lists and all intermediate rational polynomials.

The minimum Bernstein coefficient of the polynomial for
E_NF,tau-1/200, after multiplication by the common denominator, is

\[
 \frac{6556769740535575157793}
      {340000000000000000000000}>0.
\]

Selected exact evaluations at theta=1 are:

| alpha | E_NF,tau | Decimal display |
| --- | --- | --- |
| 9/10 | 22584614752777/1771200000000000 | 0.0127510245894 |
| 99/100 | 86098188114547/4039200000000000 | 0.0213156536231 |
| 1 | 342070427657/15628800000000 | 0.0218871844068 |

Grouping the quartic sum by the three denominator classes at theta=1 gives
the following mechanism. The second harmonic contributes with the helpful
negative sign, while the other quartic terms are larger:

| alpha | (0,0,0) class | (0,1,-1) class | (2,-1,-1) class and its negative | Linear dissipation |
| --- | ---: | ---: | ---: | ---: |
| 9/10 | 0.028000125 | 0.166461108 | -0.020954208 | 0.160756 |
| 1 | 0.028000125 | 0.173251728 | -0.036297669 | 0.143067 |

Each quartic column includes all ordered interactions in that class.
In particular, the phase feedback identified earlier survives the
normal-form construction; the displayed imbalance quantifies why this
feedback does not make the canonical corrected energy decrease at these
initial states.

Reproduce with `python verify_cubic_obstruction.py`. It uses only the
Python standard library. The output `cubic_obstruction_certificate.json`
contains the rational certificate. Arithmetic acceptance establishes
the finite inequalities; review of (2)--(6) establishes their connection
to the complete PDE.

## Consequence for a time-window proof

Integrating the exact identity gives

\[
 E_{\rm NF}(T)-E_{\rm NF}(0)
 =-\int_0^T\sum_n d_n|q_n|^2\,d\tau
    +\int_0^T R_4(q(\tau))\,d\tau.                       \tag{8}
\]

A successful time-window argument must compare the accumulated quartic
feedback to the accumulated linear dissipation. Instantaneous positivity
of (6) at the stated data is compatible with later decay. The result
specifies why exact cancellation of the cubic term alone does not produce
a globally decreasing energy. It does not exclude other cubic corrections
that retain cubic terms, quartic or higher corrections, or a suitable
time-integrated estimate for (8).
