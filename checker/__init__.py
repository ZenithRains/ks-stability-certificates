"""Exact algebraic checks for the fixed ks-joint-entropy-v1 contract.

Passing these checks does not constitute a review of the PDE proof.
"""

CONTRACT_ID = "ks-joint-entropy-v1"


class VerificationError(ValueError):
    """An input is invalid or an inequality has not been certified."""


def require(condition, message):
    """A proof obligation that remains active under ``python -O``."""
    if not condition:
        raise VerificationError(message)
