# Dynamics of states that defeat static criteria

This research package follows genuine solutions of the normalized logistic
Keller–Segel PDE. Time is the original time $t$ unless a statement explicitly
uses reaction time $\tau=\lambda t$.

| Result | Analytic and arithmetic scope | Files |
| --- | --- | --- |
| [Fourier recovery](../../theory/finite-time-fourier-recovery.md) | A complete PDE residual certificate for a fixed positive periodic trajectory at $\alpha=0.9$, $\lambda=100$ | [Replay](fourier/README.md) |
| [Recovery approaching one](../../theory/finite-time-recovery-near-one.md) | Initial-data and parameter neighborhoods, including every $\alpha\in[1-10^{-16},1]$, at $\lambda=100$ | [Derivation](fourier/parameter_neighborhood.md) |
| [Capacity dynamics](../../theory/capacity-state-dynamics.md) | Exact initial derivatives and local boundary exit; fixed-profile simulations have numerical status | [Replay](capacity/README.md) |
| [Jensen lifetime](../../theory/jensen-bad-state-lifetime.md) | Full-flow identities, exact jets, and a proof of arbitrarily long growth in reaction time with varying lower bounds and growth rates | [Reviewed source](jensen/jensen_bad_state_lifetime.md) |
| [Moment correction obstruction](../../theory/mean-variance-generator-obstruction.md) | Smooth states with stationary first two moments and growing reverse-KL entropy, plus a positive family-dependent lifetime | [Reviewed source](trajectory/mean-variance-generator-obstruction.md) |
| [Time-scale constraints](../../theory/dynamic-lifetime-constraints.md) | Density-dependent entry, conditional local decay, and signed occupation bounds | [Reviewed source](constraints-review/lifetime-obstructions.md) |

## Exact replays

Run these from the repository root:

```sh
python verification/dynamics-20261016/jensen/verify_jensen_exact.py
python verification/dynamics-20261016/jensen/independent_jensen_jets.py
python verification/dynamics-20261016/trajectory/verify_generator_algebra.py
```

These three programs use only the Python standard library. The Fourier and
capacity READMEs give their corresponding standard-library replay commands.
The additional independent symbolic review uses the repository's SymPy
dependency:

```sh
python verification/dynamics-20261016/constraints-review/review_exact.py
```

Each exact calculation retains every generated Fourier mode or polynomial
coefficient required by its stated identity. The finite-time Fourier theorem
also supplies an analytic error estimate for the full infinite-dimensional
PDE. The Jensen and moment lifetime proofs use smoothness and continuity
arguments stated in their theory notes. Numerical PDE event files play their
explicitly labeled exploratory role.

## Reviews

- [Fourier](../../docs/reviews/finite-time-fourier-20261016.md) and
  [parameter extension](../../docs/reviews/finite-time-near-one-20261016.md).
- [Capacity dynamics](../../docs/reviews/capacity-state-dynamics-20261016.md).
- Jensen: [first independent review](../../docs/reviews/jensen-lifetime-20261016.md)
  and [second independent review](../../docs/reviews/jensen-lifetime-second-20261016.md).
- [Moment construction](../../docs/reviews/moment-dynamics-20261016.md).
- [Time-scale constraints](../../docs/reviews/dynamic-time-scales-20261016.md).

The reviews record independent AI analytic checks and exact arithmetic.
External independent PDE review remains pending. The general-data stability
coefficient records retain their established acceptance contracts.
