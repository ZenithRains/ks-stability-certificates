# Finite-piece continuum completeness: reproduction

The [theorem](../../../theory/finite-piece-continuum-completeness.md) realizes every positive regular joint margin by finite piecewise-polynomial shape densities with arbitrarily small margin loss. It proves equality of finite-piece, regular, absolutely continuous, and completed BV supremal values after combining with the established regularization theorem.

The [independent AI review](../../../docs/reviews/finite-piece-completeness-20261016.md) checks the analytic proof, including the vanishing quadratic weight at equilibrium, unequal coordinate scales, shape preservation, and exact endpoint normalization. The [machine-readable review](independent-review.json) binds the canonical sources by SHA-256.

Run from the repository root:

```sh
python3 verification/continuum-20261016/finite-piece/verify_finite_piece_identities.py
```

The verifier uses Python's standard library and exact `Fraction` coefficients. It verifies three formal polynomial identities: the full-joint/leading decomposition, the tangent quadratic form, and the unequal-cutoff mixing identity. It also checks twelve rational controls in the finite-piece sequence whose margins tend to zero. The logarithmic averaging and approximation estimates are proved in the theorem.

The output is byte-for-byte reproducible and is archived in [exact-finite-piece-identities.json](exact-finite-piece-identities.json). Its hash fields cover the canonical theorem and verification script. To compare a replay without modifying the archive:

```sh
python3 verification/continuum-20261016/finite-piece/verify_finite_piece_identities.py > /tmp/ks-finite-piece-identities.json
cmp /tmp/ks-finite-piece-identities.json verification/continuum-20261016/finite-piece/exact-finite-piece-identities.json
```

The finite partition size is unrestricted. This result establishes the function-class approximation theorem; coefficient acceptance programs retain their own finite size and representation contracts.
