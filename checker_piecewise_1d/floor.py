"""Exact positive-floor calibration of the one-dimensional Bessel square.

The descriptor fixes positive combinations of normalized Gamma monomials.
All adjoint polynomials, squared norms and strict comparison margins are
reconstructed internally using Fraction arithmetic.
"""
from fractions import Fraction
from math import factorial

from checker import require
from checker.inputs import exact_keys, integer, rational


MAX_ATOMS = 8
MAX_DEGREE = 64
MAX_STAGES = 32
FLOOR_FIELDS = {"square_S", "square_P", "initial_a", "gamma", "atoms", "stages"}


def validate_floor_descriptor(descriptor):
    """Validate a bounded, data-only floor descriptor and return it."""
    exact_keys(descriptor, FLOOR_FIELDS, "floor")
    values = {key: rational(descriptor[key], "floor." + key)
              for key in ("square_S", "square_P", "initial_a", "gamma")}
    require(values["square_S"] > 0 and values["square_P"] > 0,
            "floor: square parameters must be positive")
    require(0 < values["initial_a"] < 1,
            "floor.initial_a must lie strictly between zero and one")
    require(values["gamma"] > Fraction(1, 2), "floor.gamma must exceed one half")
    atoms = descriptor["atoms"]
    require(type(atoms) is list and 1 <= len(atoms) <= MAX_ATOMS,
            "floor.atoms: expected one to eight atoms")
    for index, atom in enumerate(atoms):
        context = f"floor.atoms[{index}]"
        exact_keys(atom, {"degree", "weight"}, context)
        degree = integer(atom["degree"], context + ".degree")
        require(2 <= degree <= MAX_DEGREE,
                context + ".degree must lie between two and sixty-four")
        require(rational(atom["weight"], context + ".weight") > 0,
                context + ".weight must be positive")
    stages = descriptor["stages"]
    require(type(stages) is list and 1 <= len(stages) <= MAX_STAGES,
            "floor.stages: expected one to thirty-two stages")
    for index, stage in enumerate(stages):
        context = f"floor.stages[{index}]"
        exact_keys(stage, {"V", "a_out"}, context)
        require(rational(stage["V"], context + ".V") > 1,
                context + ".V must exceed one")
        require(0 < rational(stage["a_out"], context + ".a_out") < 1,
                context + ".a_out must lie between zero and one")
    return descriptor


def _adjoint_polynomial(S, P, gamma, atoms):
    """Return p for phi=exp((1-gamma)s)p and the normalized test mass I."""
    degree = max(atom["degree"] for atom in atoms)
    rhs = [Fraction(0)] * (degree + 1)
    mass = Fraction(0)
    for atom in atoms:
        k = atom["degree"]
        weight = rational(atom["weight"], "floor atom weight")
        normalization = weight * gamma ** (k + 1) / factorial(k)
        rhs[k] += normalization * (1 - gamma * gamma)
        rhs[k - 1] += normalization * 2 * gamma * k
        rhs[k - 2] -= normalization * k * (k - 1)
        mass += weight
    diagonal = gamma * gamma + S * gamma + P
    require(diagonal > 0, "floor adjoint: diagonal must be positive")
    p = [Fraction(0)] * (degree + 3)
    for j in range(degree, -1, -1):
        p[j] = (rhs[j] + (2 * gamma + S) * (j + 1) * p[j + 1]
                - (j + 2) * (j + 1) * p[j + 2]) / diagonal
    for j in range(degree + 1):
        reconstructed = ((j + 2) * (j + 1) * p[j + 2]
                         - (2 * gamma + S) * (j + 1) * p[j + 1]
                         + diagonal * p[j])
        require(reconstructed == rhs[j], "floor adjoint: coefficient identity failed")
    return p[:degree + 1], mass


def _laplace_norm(p, gamma):
    """Integrate exp(-(2*gamma-1)s)p(s)^2 by exact monomial moments."""
    square = [Fraction(0)] * (2 * len(p) - 1)
    for i, left in enumerate(p):
        for j, right in enumerate(p):
            square[i + j] += left * right
    rate = 2 * gamma - 1
    require(rate > 0, "floor norm: Laplace rate must be positive")
    return sum((coefficient * factorial(j) / rate ** (j + 1)
                for j, coefficient in enumerate(square)), Fraction(0))


def floor_and_comparison(data, numbers):
    """Reconstruct a complete strict floor chain and return its exact receipt.

    ``numbers`` supplies Fraction values for alpha, a, V and M. The caller
    validates the top-level coefficient schema and its remaining parameters.
    """
    descriptor = validate_floor_descriptor(data["floor"])
    alpha, target_a, target_V, target_M = (numbers[key] for key in ("alpha", "a", "V", "M"))
    require(all(type(value) is Fraction for value in
                (alpha, target_a, target_V, target_M)),
            "floor comparison: expected Fraction parameters")
    require(0 < alpha < 1 and 0 < target_a < 1 < target_V and target_M > 1,
            "floor comparison: invalid target box")
    S, P, initial_a, gamma = (rational(descriptor[key], "floor." + key)
                              for key in ("square_S", "square_P", "initial_a", "gamma"))
    c1 = 2 - alpha / 2 - (S * S + S - 2 * P)
    c0 = alpha / 2 - (P * P + (1 + S) * P)
    K = 1 - alpha / 2 + P * (1 + S)
    require(c1 >= 0 and c0 >= 0, "floor square: remainder coefficients must be nonnegative")
    require(alpha < K < 1, "floor square: expected alpha < K < 1")
    require(K - P * (1 + S) == 1 - alpha / 2
            and (S + alpha / 2) - S == alpha / 2
            and (S * S + S - 2 * P) + c1 == 2 - alpha / 2
            and (P * P + (1 + S) * P) + c0 == alpha / 2,
            "floor square: coefficient identity failed")
    initial_denominator = 1 - (1 - alpha) * initial_a
    require(initial_denominator > 0, "floor comparison: initial denominator must be positive")
    initial_margin = K - alpha / initial_denominator
    require(initial_margin > 0, "floor comparison: initial floor lacks a strict raw comparison")

    p, I = _adjoint_polynomial(S, P, gamma, descriptor["atoms"])
    C = p[1] - (S + gamma) * p[0]
    N = _laplace_norm(p, gamma)
    require(I > 0 and N > 0, "floor calibration: mass and squared norm must be positive")
    phi_moment = sum((coefficient * factorial(j) / gamma ** (j + 1)
                      for j, coefficient in enumerate(p)), Fraction(0))
    require(I + C == P * phi_moment,
            "floor calibration: constant-profile adjoint identity failed")
    require(N >= phi_moment * phi_moment,
            "floor calibration: constant-profile Cauchy bound failed")
    compatibility = (1 - K) * N - max(Fraction(0), I + C) ** 2
    require(compatibility >= 0, "floor calibration: smaller-alpha compatibility failed")

    floor = initial_a
    stages = []
    last_V = None
    for index, stage in enumerate(descriptor["stages"]):
        V = rational(stage["V"], f"floor.stages[{index}].V")
        a_out = rational(stage["a_out"], f"floor.stages[{index}].a_out")
        require(a_out > floor, "floor comparison: each stage must strictly raise its established floor")
        shift = floor * I + C * V
        positive_shift = max(Fraction(0), shift)
        signal_margin = K * V * V + positive_shift * positive_shift / N - V
        derivative_margin = (2 * K * V - 1
                             + (2 * C * shift / N if shift > 0 else 0))
        density_margin = (1 - alpha * V) / (1 - alpha) - a_out
        require(signal_margin > 0, "floor comparison: strict signal capacity failed")
        require(derivative_margin > 0,
                "floor comparison: upward derivative at the signal barrier failed")
        require(density_margin > 0, "floor comparison: strict density floor failed")
        stages.append({"stage": index, "a_in": str(floor), "V": str(V),
                       "a_out": str(a_out), "signal_margin": str(signal_margin),
                       "signal_derivative_margin": str(derivative_margin),
                       "density_lower_margin": str(density_margin)})
        floor, last_V = a_out, V
    require(floor == target_a and last_V == target_V,
            "floor comparison: terminal stage must match the target a and V exactly")
    upper_margin = target_M - (1 - alpha * target_a) / (1 - alpha)
    require(upper_margin > 0, "floor comparison: strict upper-density margin failed")
    return {"square_S": str(S), "square_P": str(P), "kappa": str(K),
            "gradient_remainder": str(c1), "signal_remainder": str(c0),
            "kappa_minus_alpha": str(K - alpha), "square_identity": "passed",
            "initial_a": str(initial_a), "initial_density_margin": str(initial_margin),
            "gamma": str(gamma), "atoms": len(descriptor["atoms"]),
            "maximum_degree": len(p) - 1, "I": str(I), "C": str(C), "N": str(N),
            "adjoint_identity": "passed", "constant_profile_identity": "passed",
            "smaller_alpha_compatibility_margin": str(compatibility),
            "stages": stages, "terminal_a": str(target_a), "terminal_V": str(target_V),
            "upper_density_margin": str(upper_margin)}
