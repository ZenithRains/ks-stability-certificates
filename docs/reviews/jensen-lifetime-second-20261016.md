# Independent AI review of the Jensen identities, jets, and lifetime theorem

Date: 2026-10-16. The claims concern smooth positive periodic solutions of the
one-dimensional logistic parabolic-elliptic Keller–Segel system. Norms and
integrals are normalized periodic averages. The exact derivative identities
also hold in the stated higher-dimensional periodic setting. This review is
an AI mathematical and arithmetic review, separate from external PDE review.

## Decision and scope

The full-flow identities, both rational initial-jet examples, and the analytic
reaction-time lifetime theorem pass review. In particular:

- The complete PDE can increase J(u)=average(log Bu-log u).
- For the second rational example, J_tau, J_tautau, and J_tautautau are all
  strictly positive initially. The elementary correction J+c J_tau therefore
  has positive initial derivative for every c>=0.
- For every fixed alpha in (0,1) and every finite T>0, there are smooth
  positive periodic data and a finite lambda for which J_tau>0 throughout
  0<=tau<=T, where tau=lambda t.

The last statement allows both lambda and the initial positive lower bound
to depend on T. It does not assert arbitrary physical duration at fixed
lambda, a fixed positive growth margin, or persistence of the bad-state set
of the separately optimized joint-entropy criterion. The manuscript states
these distinctions explicitly.

## Reviewed files and independent arithmetic

| File | SHA-256 |
| --- | --- |
| jensen_bad_state_lifetime.md | a931243158424719ac887d0b8e93a671dcffdc54a51d5494681acc7fed54cb3d |
| derive_initial.py | 5d51dee33360765ab4307c7ceb191f9a2918174fb203508510a104b12fdb3736 |

The separate reviewer implementation independent_jensen_jets.py uses only
Python's standard library. It uses the unsymmetrized full PDE Fourier
convolution, rather than the author's Chebyshev polynomial implementation.
For m+a cos(theta), with R=sqrt(m^2-a^2) and q=a/(m+R), its inverse Fourier
coefficients are

    (1/u)_n   = (-q)^|n| / R,
    (1/u^2)_n = (-q)^|n| (m+|n|R) / R^3,
    (1/u^3)_n = (-q)^|n| [(n^2-1)R^2+3|n|mR+3m^2]/(2R^5).

The latter two follow by differentiating with respect to m at fixed a.
Finite convolution against these exact coefficients independently reproduces
all six reported first, second, and third Jensen derivatives. It also checks
the rational values of A(f), H(f), D(f), and T(f) in the one-mode example.
The receipt is independent-jensen-jets.json.

## Full-flow identities checked independently

Writing v=Bu, u=v-Delta v gives

    u^2-(I-Delta)v^2=(Delta v)^2+2|grad v|^2.

Applying B yields the stated variance identity. The first variation of J is
B(1/v)-1/u. Testing the diffusion, logistic, and chemotactic parts separately
gives

    J_t = -I_u+I_v + lambda[alpha T-A],

with exactly both terms of T displayed in the manuscript. In particular, the
chemotaxis contribution is

    alpha lambda average [grad log u dot grad v
                           + u grad v dot grad B(1/v)].

Its sign is not eliminated by the reaction-only Jensen identity.

The gap decomposition also has the stated sign: average(u/v-1)=-I_v, hence

    J = average[log(v/u)+u/v-1]+I_v.

The integrand is nonnegative. The scale relations J(cw)=J(w), H(cw)=H(w),
and D(cw)=cD(w) follow directly from these definitions.

## Independent check of the long reaction-time argument

For a fixed smooth positive f with D(f)>0, write u=m exp(tau)w. The resulting
full equation is

    w_tau = epsilon w_xx + m exp(tau) N(w),
    N(w) = -alpha (Bw)_x w_x -(1-alpha)w^2-alpha w Bw.

There is no discarded term. For 0<alpha<1 the maximum principle gives a
uniform upper bound for w and a strictly positive lower comparison over
every finite interval.

The stated H^r estimate is valid uniformly in epsilon>=0. To see the crucial
point, take r>=4 and differentiate the transport product r times. The leading
term is (Bw)_x partial_x^(r+1)w; integration by parts bounds it by
||(Bw)_xx||_infinity ||w||_H^r^2. The commutator terms are bounded by

    C[||(Bw)_xx||_infinity ||w||_H^r
       +||(Bw)_x||_H^r ||w_x||_infinity] ||w||_H^r.

Since B gains two derivatives and one-dimensional H^r embeds into W^(1,infinity),
this is at most C||w||_H^r^3. The quadratic reaction terms obey the same
bound. Diffusion is nonpositive in the H^r energy. Division by the norm
therefore gives

    (||w||_H^r)_tau <= C m exp(tau) ||w||_H^r^2.

Choosing m(exp(T)-1) small controls this norm on [0,T]. Duhamel for w-f in
H^(r-1) then gives

    sup ||w-f||_H^(r-1) <= C_f[epsilon T+m(exp(T)-1)].

The constant is independent of epsilon, m, and T in the bootstrap region.
Here f is smooth, so its second derivative has the required H^(r-1) norm.
The nonlinear transport loses only one derivative, which is why the
H^(r-1) Duhamel estimate closes from the H^r bound.

On a positive C1 neighborhood of f, D is continuous and H is bounded.
Thus the Sobolev estimate ensures D(w)>=D(f)/2 and |H(w)|<=C_H. Choose m
first so that m(exp(T)-1) is sufficiently small, and then epsilon>0 so that
epsilon T is sufficiently small and epsilon C_H<=m D(f)/4. Consequently

    J_tau=-epsilon H(w)+m exp(tau)D(w)>=m D(f)/4>0

throughout the entire prescribed interval. All estimates apply to the full
PDE, and their bounds give classical continuation throughout that interval.
The order of the parameter choices is valid and avoids any circular use of
a constant depending on m or epsilon.

## Existence of a favorable shape for every alpha>0

Choose a nonzero smooth nonnegative g<=1/2 on a fixed finite torus, vanishing
on an interval E of positive measure, and set f_delta=g+delta. Strict
positivity of the periodic Bessel kernel gives Bg>=c_g>0. Therefore A and
the second chemotaxis term in T stay uniformly bounded as delta decreases.

Integration by parts gives

    average grad log f_delta dot grad Bf_delta
      = average (f_delta-Bf_delta) log f_delta.

Because f_delta<=1 and f_delta log f_delta>=-1/e, the right side is bounded
below by

    average(1_E Bg) log(1/delta)-1/e,

which tends to infinity. Thus D(f_delta)=alpha T(f_delta)-A(f_delta)>0 for
every fixed alpha>0 after choosing delta sufficiently small. For each fixed
alpha in (0,1), fix that strictly positive smooth shape and apply the
preceding lifetime proof. The small positive floor may depend on alpha and
the chosen duration, as required by the statement.

The resulting obstruction is precise: positivity and boundedness without a
fixed positive floor do not supply a universal upper bound on Jensen-growth
duration measured in reaction times. A finite-time strategy for another
entropy, or one using additional entry information, is unaffected by this
specific counterexample family.

## Integrated file mapping

The manuscript hash in this review refers to the byte-preserved source at `verification/dynamics-20261016/jensen/jensen_bad_state_lifetime.md`. The corresponding theory page changes mathematical delimiters and adds navigation. Independent review programs are retained under `verification/dynamics-20261016/constraints-review/` and `verification/dynamics-20261016/jensen/`.
