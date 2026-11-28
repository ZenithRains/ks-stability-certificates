"""Exact controls for the multidimensional piecewise certificate contract."""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import sympy as sp

from checker import VerificationError
from checker_piecewise_multidim import CONTRACT_ID
from checker_piecewise_multidim.core import verify_data, verify_directory
from checker_piecewise_multidim.inputs import parameters
from checker_piecewise_multidim.recipe import exact, reconstruct


ROOT = Path(__file__).resolve().parents[1]


def simple_witness(dimension="all"):
    radial = None
    if dimension != "all":
        radial = {"kind": "generalized-odd-polynomial", "beta": "1",
                  "g": ["1", "1"], "b": ["0"]}
    return {
        "contract_id": CONTRACT_ID, "dimension_bound": dimension,
        "alpha": "1/10", "a": "1/2", "V": "2", "M": "2",
        "signal_K": "19/20", "radial_calibration": radial,
        "potential_coefficient": "1/10", "delta": "1/100",
        "h_convexity": "1/100", "modified_G_derivative": "1/100",
        "denominator": 4, "h_knots": ["1/2", "1", "2"], "h_curvatures": [[4], [4]],
        "signal_knots": ["1/2", "1", "2"], "modified_G_derivatives": [[2], [2]],
    }


def write_json(path, data):
    path.write_text(json.dumps(data), encoding="utf-8")


class PiecewiseMultidimTests(unittest.TestCase):
    def test_all_dimensions_full_product_cover(self):
        data = simple_witness()
        data["h_knots"] = ["1/2", "3/4", "1", "3/2", "2"]
        data["h_curvatures"] = [[4], [4], [4], [4, 1]]
        data["signal_knots"] = ["1/2", "7/8", "1", "2"]
        data["modified_G_derivatives"] = [[2, 1], [2], [2]]
        generated, comparison = verify_data(data)
        joint_names = []
        for i in range(4):
            for j in range(3):
                if i in (1, 2) and j in (1, 2):
                    joint_names.extend(f"joint_{i}_{j}_triangle{t}" for t in (0, 1))
                else:
                    joint_names.append(f"joint_{i}_{j}_rectangle")
        expected = [f"curvature_{i}" for i in range(4)]
        expected += [f"modified_G_{j}" for j in range(3)] + joint_names
        self.assertEqual([check["name"] for check in generated["checks"]], expected)
        self.assertEqual(len(expected), 4 + 3 + 4 * 3 + 4)
        self.assertEqual(comparison["radicand_minus_required_square"], "9/50")
        self.assertEqual(comparison["square_identity"], "passed")
        V_bar = F(comparison["intermediate_signal_upper_bound"])
        alpha, a, V, K = (F(data[key]) for key in ("alpha", "a", "V", "signal_K"))
        self.assertLess(1 / K, V_bar)
        self.assertLess(V_bar, min(V, (1 - (1 - alpha) * a) / alpha))

    def test_curvature_jump_and_signal_continuity(self):
        data = simple_witness()
        data["h_curvatures"] = [[5], [3]]
        data["modified_G_derivatives"] = [[2], [3]]
        model = reconstruct(data)
        s, r = model["s"], model["r"]
        self.assertEqual([p.subs(s, 1) for p in model["curvature"]], [F(5, 4), F(3, 4)])
        for name, variable in (("h", s), ("hp", s), ("G", r)):
            self.assertEqual([p.subs(variable, 1) for p in model[name]], [0, 0])
        offset = F(data["potential_coefficient"]) * F(data["alpha"]) * F(data["M"])
        self.assertEqual([sp.diff(G, r) for G in model["G"]],
                         [offset + F(1, 2), offset + F(3, 4)])
        verify_data(data)

    def test_dimension_three_generalized_dual_exactly(self):
        data = simple_witness("3")
        _, comparison = verify_data(data)
        self.assertEqual(comparison["q_coefficients"], ["3", "-1"])
        self.assertEqual(F(comparison["dual_norm_squared"]), 11 + 6 / F(data["alpha"]))
        self.assertEqual(comparison["capacity_margin"], "1/71")
        for identity in ("kernel_recurrence", "kernel_elliptic_identity", "pole_cancellation",
                         "point_evaluation_boundary", "interior_dual_identity",
                         "exact_exponential_moments"):
            self.assertEqual(comparison[identity], "passed")

    def test_other_supported_odd_kernels(self):
        r = sp.Symbol("r")
        for dimension, P, c in (("5", 1 + r, 3), ("7", 3 + 3*r + r**2, 15),
                                ("9", 15 + 15*r + 6*r**2 + r**3, 105)):
            data = simple_witness(dimension)
            # Wg has triple factors at the zeros of P, with its origin term normalized.
            g = sp.Poly((P / P.subs(r, 0))**2 * (1 - 2*r), r)
            data["radial_calibration"]["g"] = [str(x) for x in reversed(g.all_coeffs())]
            data["radial_calibration"]["b"] = [str(x) for x in reversed(sp.Poly(r * P, r).all_coeffs())]
            with self.subTest(dimension=dimension):
                _, comparison = verify_data(data)
                self.assertEqual(comparison["kernel_c"], c)
                self.assertEqual(comparison["kernel_P"],
                                 [str(x) for x in reversed(sp.Poly(P, r).all_coeffs())])

    def test_dimension_five_origin_cancellation_is_insufficient(self):
        data = simple_witness("5")
        data["radial_calibration"]["g"] = ["1"]
        r = sp.Symbol("r")
        W = r * (1 + r)
        numerator = -sp.diff(W, r, 2) + 2 * sp.diff(W, r) - W
        self.assertEqual(numerator.subs(r, 0), 0)
        self.assertEqual(numerator.subs(r, -1), -4)
        with self.assertRaisesRegex(VerificationError, "pole cancellation"):
            verify_data(data)

    def test_radial_and_dimension_schema(self):
        for key, value in (("g", ["2", "1"]), ("g", ["1"] * 18), ("g", []),
                           ("b", ["0"] * 18), ("b", []), ("b", ["9" * 121]),
                           ("beta", "1/2"), ("beta", "1/3"), ("beta", "1201/100"),
                           ("beta", 1.0), ("beta", "2/2"), ("kind", "odd-polynomial"),
                           ("q", ["3", "-1"])):
            data = simple_witness("3")
            data["radial_calibration"][key] = value
            with self.subTest(key=key, value=value), self.assertRaises(VerificationError):
                verify_data(data)
        for value in ("1", "4", 3, ["all"]):
            data = simple_witness()
            data["dimension_bound"] = value
            with self.subTest(dimension=value), self.assertRaisesRegex(VerificationError, "dimension_bound"):
                verify_data(data)
        data = simple_witness()
        data["radial_calibration"] = simple_witness("3")["radial_calibration"]
        with self.assertRaisesRegex(VerificationError, "expected null"):
            verify_data(data)

    def test_capacity_requires_strict_exact_margin(self):
        for dimension, alpha, K, reason in (
                ("all", "1/10", "1/2", "2K - 1"),
                ("all", "1/10", "999/1000", "capacity"),
                ("all", "3/5", "9/10", "capacity"),
                ("3", "1/10", "1369/1420", "capacity"),
                ("3", "1/10", "97/100", "capacity")):
            data = simple_witness(dimension)
            data.update(alpha=alpha, signal_K=K)
            with self.subTest(dimension=dimension, K=K), self.assertRaisesRegex(VerificationError, reason):
                verify_data(data)

    def test_zero_margin_rejected_at_each_comparison_boundary(self):
        for key, value, knot_indices in (
                ("V", "20/19", (("signal_knots", -1),)),
                ("a", "170/171", (("h_knots", 0), ("signal_knots", 0))),
                ("M", "19/18", (("h_knots", -1),))):
            data = simple_witness()
            data[key] = value
            for knots, index in knot_indices:
                data[knots][index] = value
            with self.subTest(key=key), self.assertRaisesRegex(VerificationError, "strict rectangle"):
                verify_data(data)

    def test_one_dimensional_gradient_condition_does_not_suffice(self):
        data = simple_witness()
        data.update(potential_coefficient="1", denominator=80, h_curvatures=[[80], [80]],
                    modified_G_derivatives=[[-6, 2], [0, 4]])
        model = reconstruct(data)
        r = model["r"]
        alpha = exact(F(data["alpha"]))
        for G in model["G"]:
            self.assertEqual(sp.diff(G, r) - alpha * r, sp.Rational(1, 20))
        with self.assertRaisesRegex(VerificationError, "modified_G_0: exact negative"):
            verify_data(data)

    def test_nodes_shape_margins_and_normalization(self):
        for key, value, reason in (
                ("h_knots", ["1/2", "1", "3/4", "2"], "increase strictly"),
                ("signal_knots", ["1/2", "3/4", "2"], "contain one"),
                ("h_curvatures", [[5], [4]], "normalization"),
                ("h_curvatures", [[0], [8]], "curvature_0: exact negative"),
                ("modified_G_derivatives", [[0], [2]], "modified_G_0: exact negative"),
                ("modified_G_derivatives", [[-1], [2]], "modified_G_0: exact negative"),
                ("h_convexity", "0", "margins must be positive"),
                ("modified_G_derivative", "0", "margins must be positive"),
                ("potential_coefficient", "-1", "nonnegative")):
            data = simple_witness()
            data[key] = value
            with self.subTest(key=key, value=value), self.assertRaisesRegex(VerificationError, reason):
                verify_data(data)

    def test_insufficient_joint_margin_away_from_equilibrium(self):
        data = simple_witness()
        data["delta"] = "43/100"
        # The equilibrium quadratic is positive definite at this delta.
        self.assertGreater(F(47, 100) * F(9, 100) - F(16, 100)**2, 0)
        # At (s, r) = (1/2, 1) the normalized residual is 17/40 - delta.
        self.assertLess(F(17, 40), F(data["delta"]))
        with self.assertRaisesRegex(VerificationError, "joint_0_0_triangle0: exact negative"):
            verify_data(data)

    def test_equilibrium_directional_quadratic_failure(self):
        data = simple_witness()
        data["potential_coefficient"] = "100"
        model = reconstruct(data)
        s, r = model["s"], model["r"]
        h, hp, G = model["h"][0], model["hp"][0], model["G"][1]
        residual = (s * (s - 1) * hp - (exact(F(data["alpha"])) * (s*hp - h) + G) * (s-r)
                    + 100 * s * (s - 1) * (r - 1)
                    - exact(F(data["delta"])) * ((s - 1)**2 + (r - 1)**2))
        rho = sp.Symbol("rho")
        directional = sp.Poly(residual.subs({s: 1 - rho/2, r: 1 + rho}), rho)
        self.assertLess(directional.nth(2), 0)
        with self.assertRaisesRegex(VerificationError, "joint_0_1_triangle0: exact negative"):
            verify_data(data)

    def test_input_type_and_resource_limits(self):
        for key, value in (("trusted", True), ("contract_id", "wrong-contract"),
                           ("alpha", 0.1), ("alpha", "2/20"), ("denominator", True),
                           ("denominator", 10**24 + 1), ("h_curvatures", [[4.0], [4]]),
                           ("h_curvatures", [[4] + [0] * 17, [4]]),
                           ("h_curvatures", [[10**120], [4]]),
                           ("h_knots", ["1/2", "1"] + [str(i) for i in range(2, 34)])):
            data = simple_witness()
            data[key] = value
            with self.subTest(key=key, value=value), self.assertRaises(VerificationError):
                parameters(data)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory, "coefficients.json")
            for content in ('{"alpha":0.1}', '{"alpha":NaN}', '{"alpha":"1/10","alpha":"1/5"}'):
                path.write_text(content, encoding="utf-8")
                with self.subTest(content=content), self.assertRaises(VerificationError):
                    verify_directory(directory)

    def test_archive_requires_exact_recomputed_cover(self):
        data = simple_witness()
        generated, _ = verify_data(data)
        with tempfile.TemporaryDirectory() as directory:
            write_json(Path(directory, "coefficients.json"), data)
            archive_path = Path(directory, "subdivision.json")
            write_json(archive_path, generated)
            verified = []
            archive = verify_directory(directory, progress=verified.append)["archived_subdivision"]
            self.assertEqual(verified, generated["checks"])
            self.assertIs(archive["matches_recomputed"], True)
            self.assertIs(archive["used_for_acceptance"], False)
            self.assertEqual(archive["sha256"], hashlib.sha256(archive_path.read_bytes()).hexdigest())
            for tamper in (
                    lambda value: value["checks"].pop(),
                    lambda value: value["checks"][0]["leaves"][0].update(minimum="0"),
                    lambda value: value["checks"][0]["leaves"][0].update(depth=False),
                    lambda value: value["parameters"].update(signal_K="9/10")):
                altered = deepcopy(generated)
                tamper(altered)
                write_json(archive_path, altered)
                with (self.subTest(tamper=tamper),
                      self.assertRaisesRegex(VerificationError, "subdivision: archive")):
                    verify_directory(directory)

    def test_cli_receipt_binds_sources_and_coefficients(self):
        with tempfile.TemporaryDirectory() as directory:
            coefficients = Path(directory, "coefficients.json")
            write_json(coefficients, simple_witness("3"))
            output = Path(directory, "report.json")
            result = subprocess.run(
                [sys.executable, "-m", "checker_piecewise_multidim", directory, "--output", str(output)],
                cwd=ROOT, capture_output=True, text=True, check=False, timeout=10)
            self.assertEqual(result.returncode, 0, result.stderr)
            receipt = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(receipt["failures"], [])
            self.assertIs(receipt["pde_reviewed"], False)
            report, = receipt["certificates"]
            self.assertEqual(report["coefficients_sha256"],
                             hashlib.sha256(coefficients.read_bytes()).hexdigest())
        self.assertEqual(report["contract_id"], CONTRACT_ID)
        self.assertEqual(report["status"], "algebra-certified")
        self.assertIs(report["pde_reviewed"], False)
        self.assertEqual(report["dimension_bound"], "3")
        self.assertEqual(report["continuous_domain_checks"], 12)
        self.assertIs(report["archived_subdivision"]["present"], False)
        for name, expected in (
                ("checker", {f"checker_piecewise_multidim/{name}.py" for name in
                             ("__init__", "__main__", "inputs", "signal", "recipe", "core")}),
                ("shared", {"checker/__init__.py", "checker/inputs.py", "checker/bernstein.py"})):
            sources = report[f"{name}_sources_sha256"]
            self.assertEqual(set(sources), expected)
            chunks = []
            for path in sorted(sources):
                raw = (ROOT / path).read_bytes()
                self.assertEqual(sources[path], hashlib.sha256(raw).hexdigest())
                chunks.extend((path.encode(), b"\0", raw))
            aggregate = "checker_sha256" if name == "checker" else "shared_checker_sha256"
            self.assertEqual(report[aggregate], hashlib.sha256(b"".join(chunks)).hexdigest())
        contract = ROOT / "docs" / "contract-piecewise-multidim.md"
        self.assertEqual(report["contract_sha256"], hashlib.sha256(contract.read_bytes()).hexdigest())


if __name__ == "__main__":
    unittest.main()
