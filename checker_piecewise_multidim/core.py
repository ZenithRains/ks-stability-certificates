"""Exact signal comparisons and full piecewise joint-dissipation covers."""
import hashlib
from pathlib import Path
from fractions import Fraction

import sympy as sp

from checker import require
from checker.bernstein import certify
from checker.inputs import load_json
from . import CONTRACT_ID
from .inputs import parameters, expected_check_names, validate_archive
from .recipe import exact, reconstruct
from .signal import signal_and_comparison


def _scaling_identities():
    R, H, G, s, r, alpha, c, theta, derivative, M = sp.symbols(
        "R H G s r alpha c theta derivative M")
    joint = R-(alpha*H+G)*(s-r)+c*s*(s-1)*(r-1)
    scaled = R-(theta*alpha*H+theta*G)*(s-r)+theta*c*s*(s-1)*(r-1)
    require(sp.expand(scaled-((1-theta)*R+theta*joint)) == 0,
            "smaller-alpha joint identity failed")
    require(sp.expand(theta*derivative-theta**2*c*alpha*M
                      -(theta*(derivative-c*alpha*M)+theta*(1-theta)*c*alpha*M)) == 0,
            "smaller-alpha modified derivative identity failed")


def verify_data(data, *, progress=None):
    """Reconstruct every segment and regenerate every complete product cover."""
    numbers = parameters(data)
    comparisons = signal_and_comparison(data, numbers)
    model = reconstruct(data, numbers)
    _scaling_identities()
    s, r = model["s"], model["r"]
    x, y, q, z = sp.symbols("x y q z")
    alpha, potential, delta = (exact(numbers[key])
                               for key in ("alpha", "potential_coefficient", "delta"))
    checks = []

    def check(expression, name):
        result = certify(sp.expand(expression), x, y, name)
        checks.append(result)
        if progress:
            progress(result)

    h_nodes, g_nodes = model["h_nodes"], model["g_nodes"]
    for index, (left, right, curvature) in enumerate(
            zip(h_nodes, h_nodes[1:], model["curvature"])):
        check(curvature.subs(s, exact(left)+exact(right-left)*x)
              - exact(numbers["h_convexity"]), f"curvature_{index}")
    for index, (left, right, m) in enumerate(zip(g_nodes, g_nodes[1:], model["m"])):
        check(m.subs(r, exact(left)+exact(right-left)*x)
              - exact(numbers["modified_G_derivative"]), f"modified_G_{index}")
    for i, (left, right, h, hp) in enumerate(
            zip(h_nodes, h_nodes[1:], model["h"], model["hp"])):
        H, R = s*hp-h, s*(s-1)*hp
        for j, (lower, upper, G) in enumerate(zip(g_nodes, g_nodes[1:], model["G"])):
            joint = sp.expand(R-(alpha*H+G)*(s-r)+potential*s*(s-1)*(r-1)
                              -delta*((s-1)**2+(r-1)**2))
            if Fraction(1) in (left, right) and Fraction(1) in (lower, upper):
                Q = exact(left-1 if right == 1 else right-1)
                Z = exact(lower-1 if upper == 1 else upper-1)
                polynomial = sp.Poly(joint.subs({s: 1+q, r: 1+z}), q, z, domain=sp.QQ)
                require(all(a+b >= 2 for (a, b), value in polynomial.terms() if value),
                        f"joint_{i}_{j}: equilibrium zero must have order at least two")
                for triangle in (0, 1):
                    # Every monomial is divided by rho^2 algebraically, including rho=0.
                    expression = sum(value*Q**a*Z**b*x**(a+b-2)
                                     *y**(b if triangle == 0 else a)
                                     for (a, b), value in polynomial.terms() if value)
                    check(expression, f"joint_{i}_{j}_triangle{triangle}")
            else:
                check(joint.subs({s: exact(left)+exact(right-left)*x,
                                  r: exact(lower)+exact(upper-lower)*y}),
                      f"joint_{i}_{j}_rectangle")
    require([item["name"] for item in checks] == expected_check_names(data),
            "the complete ordered segment-product family must be regenerated")
    return {"parameters": data, "checks": checks}, comparisons


def _hash_files(paths, base):
    digest, individual = hashlib.sha256(), {}
    for path in sorted(paths):
        relative, raw = str(path.relative_to(base)), path.read_bytes()
        digest.update(relative.encode())
        digest.update(b"\0")
        digest.update(raw)
        individual[relative] = hashlib.sha256(raw).hexdigest()
    return digest.hexdigest(), individual


def verify_directory(directory, *, progress=None):
    directory = Path(directory)
    data, coefficient_hash = load_json(directory / "coefficients.json")
    generated, comparisons = verify_data(data, progress=progress)
    archive_path = directory / "subdivision.json"
    archived = {"present": archive_path.exists() or archive_path.is_symlink(),
                "used_for_acceptance": False}
    if archived["present"]:
        require(archive_path.is_file(), "subdivision: expected a regular file")
        historical, archive_hash = load_json(archive_path)
        validate_archive(historical, generated)
        archived.update({"sha256": archive_hash, "matches_recomputed": True})
    own_root = Path(__file__).resolve().parents[1]
    own_hash, own_files = _hash_files(Path(__file__).parent.glob("*.py"), own_root)
    import checker
    shared_root = Path(checker.__file__).resolve().parent
    shared_hash, shared_files = _hash_files(
        [shared_root/name for name in ("__init__.py", "inputs.py", "bernstein.py")],
        shared_root.parent)
    checks = generated["checks"]
    return {
        "contract_id": CONTRACT_ID, "status": "algebra-certified", "pde_reviewed": False,
        "certificate": directory.name, "alpha_max": data["alpha"],
        "alpha_range": "0 < alpha <= alpha_max", "dimension_bound": data["dimension_bound"],
        "coefficients_sha256": coefficient_hash, "checker_sha256": own_hash,
        "checker_sources_sha256": own_files, "shared_checker_sha256": shared_hash,
        "shared_sources_sha256": shared_files,
        "contract_sha256": hashlib.sha256(
            (own_root/"docs"/"contract-piecewise-multidim.md").read_bytes()).hexdigest(),
        "parameters": data, "comparisons": comparisons,
        "normalization": "passed", "segment_continuity": "passed",
        "smaller_alpha_entropy_identity": "passed",
        "smaller_alpha_gradient_identity": "passed",
        "continuous_domain_checks": len(checks),
        "joint_rectangle_cells": len(data["h_curvatures"])*len(data["modified_G_derivatives"]),
        "subrectangles": sum(len(check["leaves"]) for check in checks),
        "maximum_depth": max(leaf["depth"] for check in checks for leaf in check["leaves"]),
        "checks": checks, "archived_subdivision": archived,
    }
