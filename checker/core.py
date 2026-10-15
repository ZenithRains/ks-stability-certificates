"""Fixed polynomial recipe and algebraic comparison/square obligations."""

import hashlib
from pathlib import Path

import sympy as sp

from . import CONTRACT_ID, require
from .bernstein import certify
from .inputs import load_json, parameters, validate_archive


def _identity(expression, name):
    require(sp.simplify(expression) == 0, f"{name}: identity failed")


def _square_and_comparison(alpha, a, V, M, dimension):
    eta = sp.Integer(0) if dimension == "all" else sp.Rational(1, 4)
    beta = 1 - alpha + alpha * eta
    S = (1 + alpha * eta) ** 2 - alpha ** 2
    require(beta > 0 and S > 0, "square identity: beta and radicand must be positive")
    kappa = (1 - alpha * eta + sp.sqrt(S)) / 2
    r = (1 + sp.sqrt(S) / beta) / 2
    require(0 < kappa < 1, "square identity: expected 0 < kappa < 1")
    _identity(beta * r * (r - 1) - alpha / 2, "square scalar relation")
    _identity(kappa - (beta * r + alpha / 2 - alpha * eta), "square kappa relation")
    # A=B(u²), C=B(v²), T=B(uv), GG=B(|grad v|²), LV=v²,
    # LG=|grad v|², H0=B(|D²v|²-eta*(Delta v)²).
    A, C, T, GG, LV, LG, H0 = sp.symbols("A C T GG LV LG H0")

    def original(coefficient):
        return ((1 - coefficient) * A + coefficient * (LV + C + LG) / 2
                + 3 * coefficient * GG / 2
                + coefficient * (eta * (A - 2 * T + C) + H0))

    square = (kappa * LV + beta * (A - 2 * r * T + r * r * C)
              + (2 * kappa + alpha / 2) * GG + alpha * LG / 2 + alpha * H0)
    _identity((original(alpha) - square).subs(T, (LV + C) / 2 + GG), "full square")
    theta = sp.symbols("theta")
    _identity(original(theta * alpha) - theta * original(alpha) - (1 - theta) * A,
              "smaller-alpha square scaling")

    denominator = 1 - (1 - alpha) * a
    require(denominator > 0, "comparison: lower-density denominator must be positive")
    required = max(1 / V, alpha / denominator)
    root_required = 2 * required - 1 + alpha * eta
    # sqrt(S)>root_required; the negative-right-side case needs no squaring.
    require(root_required < 0 or S > root_required ** 2,
            "comparison: signal/lower-density strict margin failed")
    upper_margin = M - (1 - alpha * a) / (1 - alpha)
    require(upper_margin > 0, "comparison: upper-density strict margin failed")
    # Uniform extension to 0<alpha_actual<=alpha: these signs establish
    # monotonicity of the two scalar carrying capacities used in the contract.
    require(1 - a > 0 and kappa < 1,
            "comparison: smaller-alpha monotonicity signs failed")
    return {
        "eta": str(eta), "radicand": str(S),
        "root_required": str(root_required),
        "radicand_minus_required_square": str(S - root_required ** 2),
        "upper_density_margin": str(upper_margin),
        "square_identity": "passed", "smaller_alpha_square_identity": "passed",
    }


def verify_data(data, *, progress=None):
    """Rebuild and check a coefficient object; return generated covers."""
    nums = parameters(data)
    exact = {key: sp.Rational(value.numerator, value.denominator) for key, value in nums.items()}
    alpha, a, V, M, delta = (exact[key] for key in ("alpha", "a", "V", "M", "delta"))
    comparisons = _square_and_comparison(alpha, a, V, M, data["dimension_bound"])
    q, z, x, y = sp.symbols("q z x y")
    denominator = data["denominator"]

    def legendre(values, argument):
        return sp.expand(sum(sp.Rational(value, denominator) * sp.legendre(j, argument)
                             for j, value in enumerate(values)))

    hm = sp.expand(q * q * legendre(data["lo"], -2 * q / (1 - a) - 1))
    hp = sp.expand(q * q * legendre(data["hi"], 2 * q / (M - 1) - 1))
    G = sp.expand(z * legendre(data["G"], 2 * (1 + z - a) / (V - a) - 1))
    for name, h in (("low", hm), ("high", hp)):
        require(h.subs(q, 0) == 0 and sp.diff(h, q).subs(q, 0) == 0,
                f"normalization {name}: h(1)=h'(1)=0 failed")
        require(sp.diff(h, q, 2).subs(q, 0) == 1,
                f"normalization {name}: h''(1)=1 failed")
    require(G.subs(z, 0) == 0, "normalization: G(1)=0 failed")

    checks = []

    def check(expression, name):
        result = certify(expression, x, y, name)
        checks.append(result)
        if progress:
            progress(result)

    sides = (("low", hm, 1 - a, -1), ("high", hp, M - 1, 1))
    for name, h, Q, sign in sides:
        check(sp.diff(h, q, 2).subs(q, sign * Q * x) - exact["h_convexity"], "convex_" + name)
    check(sp.diff(G, z).subs(z, a - 1 + (V - a) * x) - exact["G_derivative"], "G_increasing")
    theta = sp.symbols("theta")
    for name, h, Q, sign in sides:
        H, R = (1 + q) * sp.diff(h, q) - h, (1 + q) * q * sp.diff(h, q)
        _identity(R - (theta * alpha * H + theta * G) * (q - z)
                  - ((1 - theta) * R + theta * (R - (alpha * H + G) * (q - z))),
                  "smaller-alpha entropy scaling " + name)
        # h'(1)=0, strict convexity, and 1+q>=a>0 imply R>=0;
        # hence this exact identity preserves theta*delta for 0<theta<=1.
        polynomial = sp.Poly(sp.expand(R - (alpha * H + G) * (q - z)
                                       - delta * (q * q + z * z)), q, z, domain=sp.QQ)
        require(all(i + j >= 2 for (i, j), value in polynomial.terms() if value != 0),
                f"joint {name}: equilibrium zero does not have order at least two")
        for signal_name, Z, signal_sign in (("low", 1 - a, -1), ("high", V - 1, 1)):
            for triangle in (0, 1):
                # Divide by rho² only after checking every monomial's order.
                expression = sum(value * (sign * Q) ** i * (signal_sign * Z) ** j
                                 * x ** (i + j - 2) * y ** (j if triangle == 0 else i)
                                 for (i, j), value in polynomial.terms() if value != 0)
                check(expression, f"P_{name}_{signal_name}_triangle{triangle}")
    return {"parameters": data, "checks": checks}, comparisons


def source_digest():
    digest = hashlib.sha256()
    for path in sorted(Path(__file__).parent.glob("*.py")):
        digest.update(path.name.encode())
        digest.update(b"\0")
        digest.update(path.read_bytes())
    return digest.hexdigest()


def verify_directory(directory, *, progress=None):
    directory = Path(directory)
    data, coefficient_hash = load_json(directory / "coefficients.json")
    generated, comparisons = verify_data(data, progress=progress)
    archive_path = directory / "subdivision.json"
    archived = {"present": archive_path.is_file(), "used_for_acceptance": False}
    if archive_path.is_file():
        historical, archive_hash = load_json(archive_path)
        validate_archive(historical)
        archived.update({"sha256": archive_hash, "matches_recomputed": historical == generated})
    checks = generated["checks"]
    return {
        "contract_id": CONTRACT_ID, "status": "algebra-certified", "pde_reviewed": False,
        "certificate": directory.name, "alpha_max": data["alpha"],
        "alpha_range": "0 < alpha <= alpha_max", "dimension_bound": data["dimension_bound"],
        "coefficients_sha256": coefficient_hash, "checker_sha256": source_digest(),
        "contract_sha256": hashlib.sha256(
            (Path(__file__).resolve().parents[1] / "docs" / "contract.md").read_bytes()
        ).hexdigest(),
        "parameters": data, "comparisons": comparisons,
        "normalization": "passed", "smaller_alpha_entropy_identity": "passed",
        "continuous_domain_checks": len(checks),
        "subrectangles": sum(len(check["leaves"]) for check in checks),
        "maximum_depth": max(leaf["depth"] for check in checks for leaf in check["leaves"]),
        "checks": checks, "archived_subdivision": archived,
    }
