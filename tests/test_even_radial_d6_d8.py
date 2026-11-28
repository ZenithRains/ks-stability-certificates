"""Exact signal and full piecewise acceptance controls in radial dimensions six and eight."""

from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from math import factorial, isqrt
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from checker import VerificationError

from checker_even_radial_d6_d8 import CONTRACT_ID
from checker_even_radial_d6_d8.core import verify_data, verify_directory
from checker_even_radial_d6_d8.recipe import reconstruct
from checker_even_radial_d6_d8.signal import (
    _cell_kernel_ratio, _dual_polynomial, _jensen_panels, _kernel_lower_units, _tail_moment,
)

ROOT = Path(__file__).resolve().parents[1]

def witness(dimension="6"):
    return {
        "contract_id": CONTRACT_ID, "dimension_bound": dimension,
        "alpha": "1/2", "a": "1/2", "V": "4/3", "M": "8/5", "signal_K": "4/5",
        "radial_calibration": {
            "kind": "even-jensen-polynomial", "beta": "1", "g": ["1"], "s": ["-2"],
            "steps_per_unit": 32, "tail_start": 4,
        },
        "potential_coefficient": "1/16", "delta": "1/32",
        "h_convexity": "1/2", "modified_G_derivative": "1/4", "denominator": 20,
        "h_knots": ["1/2", "1", "8/5"], "h_curvatures": [[25], [15]],
        "signal_knots": ["1/2", "1", "4/3"], "modified_G_derivatives": [[9], [9]],
    }


def multisegment_witness(dimension="6"):
    data = witness(dimension)
    data.update(h_knots=["1/2", "3/4", "1", "8/5"], h_curvatures=[[25, 0, 10], [25], [15]],
                signal_knots=["1/2", "1", "6/5", "4/3"], modified_G_derivatives=[[9], [9], [9, 1]])
    return data


def write_json(path, value):
    path.write_text(json.dumps(value), encoding="utf-8")


class EvenRadialD6D8Tests(unittest.TestCase):
    def test_full_verification_and_receipts_in_both_dimensions(self):
        for dimension in ("6", "8"):
            with self.subTest(dimension=dimension), tempfile.TemporaryDirectory() as temp:
                directory = Path(temp)
                data = multisegment_witness(dimension)
                generated, signal = verify_data(data)
                self.assertEqual(signal["q_coefficients"], ["1"])
                self.assertEqual(signal["jensen_panel_count"], 96)
                self.assertEqual(signal["quadrature_cells"], 128)
                for identity in ("signal_quadratic_reduction", "radial_integration_identity",
                                 "smaller_alpha_square_identity", "riccati_lower_bound_identities",
                                 "bessel_recurrence_identities",
                                 "origin_cancellation", "outward_quadrature", "infinite_tail"):
                    self.assertEqual(signal[identity], "passed")
                upper = F(signal["dual_norm_squared_upper"])
                self.assertGreater(upper, F(signal["tail_upper"]))
                self.assertGreater(F(signal["tail_upper"]), 0)
                capacity = 1 - F(data["alpha"])/2 + 1/upper
                self.assertEqual(F(signal["certified_capacity_lower"]), capacity)
                self.assertGreater(capacity, F(data["signal_K"]))

                names = [check["name"] for check in generated["checks"]]
                self.assertEqual(len(names), 3 + 3 + 3 * 3 + 4)
                self.assertEqual(len(set(names)), len(names))
                self.assertEqual(sum("_triangle" in name for name in names), 8)
                self.assertEqual(sum(name.endswith("_rectangle") for name in names), 5)
                self.assertGreater(len(generated["checks"][0]["leaves"]), 1)

                coefficients = directory / "coefficients.json"
                write_json(coefficients, data)
                self.assertFalse(verify_directory(directory)["archived_subdivision"]["present"])
                write_json(directory / "subdivision.json", generated)
                report = verify_directory(directory)
                self.assertIs(report["pde_reviewed"], False)
                self.assertEqual(report["status"], "algebra-certified")
                self.assertEqual(report["dimension_bound"], dimension)
                self.assertEqual(report["checks"], generated["checks"])
                self.assertEqual(report["comparisons"], signal)
                self.assertEqual(report["coefficients_sha256"],
                                 hashlib.sha256(coefficients.read_bytes()).hexdigest())
                self.assertEqual(report["contract_sha256"], hashlib.sha256(
                    (ROOT / "docs/contract-even-radial-d6-d8.md").read_bytes()).hexdigest())
                self.assertEqual(len(report["checker_sources_sha256"]), 6)
                self.assertEqual(len(report["shared_sources_sha256"]), 3)
                self.assertIs(report["archived_subdivision"]["matches_recomputed"], True)

    def test_finite_cell_kernel_bounds_use_both_endpoints(self):
        steps = 128
        panel_scale, root_scale = 10**24, 2**26
        means = [F(3*j*j + 3*j + 1, 3072) for j in range(96)]
        weights = [F(sum((-2*y)**k / factorial(k) for k in range(80)) * panel_scale // 16,
                     panel_scale) for y in means]
        panels, panel_mass = _jensen_panels()
        self.assertEqual(panel_mass, sum(weights))
        for i in (1, 2, 4*steps):
            with self.subTest(i=i):
                left, right = F(i-1, steps), F(i, steps)
                roots = [F(isqrt(root_scale**2 * (right+y) // 1) + 1, root_scale)
                         for y in means]
                units2 = sum(b * panel_scale // u for b, u in zip(weights, roots))
                jensen4 = sum(b * panel_scale * (1/u + 1/(2*u**3)) // 1
                              for b, u in zip(weights, roots))
                inverse_radius = panel_scale // right
                units4 = max(jensen4, inverse_radius)
                if i == 1:
                    self.assertGreater(inverse_radius, jensen4)
                elif i == 4*steps:
                    self.assertGreater(jensen4, inverse_radius)
                self.assertEqual(_kernel_lower_units(panels, i, steps), (units2, units4))
                self.assertEqual(F(*_cell_kernel_ratio(6, panels, i, steps)),
                                 8*panel_scale / (left*units2 + 2*units4))
                self.assertEqual(F(*_cell_kernel_ratio(8, panels, i, steps)),
                                 48*panel_scale / (4*left*units2 + (left**2+8)*units4))

    def test_tail_moment_uses_recurrence_factors_at_tail_start(self):
        steps, tail, gamma = 32, 4, F(3, 2)
        _, panel_mass = _jensen_panels()
        # For p(T+t)=1-2Nt, the tail uses (1+2Nt)^2 (T+3+t).
        polynomials = [([1, -2], 1), ([0], 1), ([0], 1)]
        moments = [F(factorial(k)) / gamma**(k+1) for k in range(4)]
        integral = sum(value * ((tail+3)*moments[k] + moments[k+1])
                       for k, value in enumerate((1, 4*steps, 4*steps**2)))
        for dimension, factor in ((6, F(8, tail+2)), (8, F(48, tail**2+4*tail+8))):
            with self.subTest(dimension=dimension):
                self.assertEqual(_tail_moment(dimension, polynomials, steps, tail, gamma,
                                              F(7, 4), F(1, 4), panel_mass),
                                 factor * integral / panel_mass)

    def test_universal_potential_and_piecewise_anchors(self):
        data = multisegment_witness()
        model = reconstruct(data)
        s, r = model["s"], model["r"]
        self.assertEqual([p.subs(s, 1) for p in model["curvature"][1:]], [F(5, 4), F(3, 4)])
        midpoint = F(3, 4)
        for key in ("h", "hp"):
            self.assertEqual(model[key][0].subs(s, midpoint), model[key][1].subs(s, midpoint))
            self.assertEqual([p.subs(s, 1) for p in model[key][1:]], [0, 0])
        offset = F(data["potential_coefficient"]) * F(data["alpha"]) * F(data["M"])
        for G, m in zip(model["G"], model["m"]):
            self.assertEqual((G.diff(r) - m).expand(), offset)
        self.assertEqual(model["G"][1].subs(r, F(6, 5)), model["G"][2].subs(r, F(6, 5)))

    def test_contract_dimension_and_shape_schema(self):
        for field, value, error in (
                ("contract_id", "ks-joint-entropy-even-radial-v1", "contract_id"),
                ("dimension_bound", "2", "dimension_bound"),
                ("dimension_bound", "4", "dimension_bound"),
                ("dimension_bound", "7", "dimension_bound"),
                ("dimension_bound", "all", "dimension_bound"),
                ("dimension_bound", 6, "dimension_bound"),
                ("dimension_bound", 8, "dimension_bound"),
                ("potential_coefficient", "-1", "nonnegative"),
                ("h_curvatures", [[25], [14]], "equilibrium curvature normalization"),
                ("h_curvatures", [[25] * 18, [15]], "1 to 17"),
                ("modified_G_derivatives", [[10**120], [9]], "120 digits"),
                ("h_knots", ["1/2", "8/5"], "contain one"),
                ("signal_knots", ["1/2"] * 19 + ["1", "5/4", "4/3"], "2 to 21"),
                ("denominator", True, "JSON integer"),
                ("a", "2/4", "canonical"),
                ("delta", "0", "positive"),
        ):
            data = witness()
            data[field] = value
            with self.subTest(field=field, value=value), self.assertRaisesRegex(VerificationError, error):
                verify_data(data)

    def test_radial_descriptor_schema(self):
        for field, value, error in (
                ("g", ["2"], r"g\[0\]"),
                ("g", ["1"] * 26, "1 to 25"),
                ("s", [], "1 to 25"),
                ("s", ["1" + "0" * 120], "120 digits"),
                ("beta", "1/2", "radial beta"),
                ("beta", "1/4", "radial beta"),
                ("beta", "1201/100", "radial beta"),
                ("beta", "2/2", "canonical"),
                ("kind", "d4-quadratic", "even-jensen-polynomial"),
                ("steps_per_unit", 96, "power of two"),
                ("steps_per_unit", 16, "power of two"),
                ("steps_per_unit", 65536, "power of two"),
                ("steps_per_unit", True, "JSON integer"),
                ("tail_start", 33, "between 4 and 32"),
        ):
            data = witness()
            data["radial_calibration"][field] = value
            with self.subTest(field=field, value=value), self.assertRaisesRegex(VerificationError, error):
                verify_data(data)

        data = witness()
        data["radial_calibration"].update(steps_per_unit=32768, tail_start=17)
        with self.assertRaisesRegex(VerificationError, "exceeds 524288"):
            verify_data(data)

    def test_origin_cancellation_in_both_dimensions(self):
        for dimension in ("6", "8"):
            data = witness(dimension)
            data["radial_calibration"]["s"][0] = "-1"
            with self.subTest(dimension=dimension), self.assertRaisesRegex(VerificationError, "origin cancellation"):
                verify_data(data)

    def test_dual_polynomial_cancellation_with_nonzero_linear_coefficients(self):
        self.assertEqual(_dual_polynomial(F(1), [F(1), F(1, 3)], [F(-4, 3), F(-1, 2)]),
                         [F(2, 3), F(1, 6)])

    def test_capacity_comparison_is_strict(self):
        for dimension in ("6", "8"):
            data = witness(dimension)
            _, details = verify_data(data)
            for K in (details["certified_capacity_lower"], "99/100"):
                data["signal_K"] = K
                with self.subTest(dimension=dimension, K=K), self.assertRaisesRegex(VerificationError, "capacity"):
                    verify_data(data)

    def test_all_three_comparison_margins_are_strict(self):
        for field, value, indices in (
                ("V", "5/4", (("signal_knots", -1),)),
                ("a", "3/4", (("signal_knots", 0), ("h_knots", 0))),
                ("M", "3/2", (("h_knots", -1),)),
        ):
            data = witness()
            data[field] = value
            for knot, i in indices:
                data[knot][i] = value
            with self.subTest(field=field), self.assertRaisesRegex(VerificationError, "strict rectangle"):
                verify_data(data)

    def test_failing_shape_and_dissipation_margins(self):
        for field, value, error in (
                ("h_convexity", "1", "curvature_1: exact negative"),
                ("modified_G_derivative", "1/2", "modified_G_0: exact negative"),
                ("delta", "1/5", "joint_0_0_triangle0: exact negative"),
        ):
            data = witness()
            data[field] = value
            with self.subTest(field=field), self.assertRaisesRegex(VerificationError, error):
                verify_data(data)

    def test_tampered_archive_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            data = multisegment_witness()
            write_json(directory / "coefficients.json", data)
            subdivision = directory / "subdivision.json"
            generated, _ = verify_data(data)
            deleted, altered, wrong_type = (deepcopy(generated) for _ in range(3))
            deleted["checks"][0]["leaves"].pop()
            altered["checks"][0]["leaves"][0]["minimum"] = "100"
            self.assertEqual(wrong_type["checks"][0]["leaves"][0]["depth"], 1)
            wrong_type["checks"][0]["leaves"][0]["depth"] = True

            for archive, error in ((deleted, "differs"), (altered, "differs"), (wrong_type, "types differ")):
                with self.subTest(error=error):
                    write_json(subdivision, archive)
                    with self.assertRaisesRegex(VerificationError, error):
                        verify_directory(directory)

    def test_json_rejects_floating_point_and_nonfinite_values(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            coefficients = directory / "coefficients.json"
            for field, value in (("alpha", 0.5), ("denominator", 20.0), ("a", float("nan"))):
                with self.subTest(field=field):
                    data = witness()
                    data[field] = value
                    write_json(coefficients, data)
                    with self.assertRaisesRegex(VerificationError, "floating-point or non-finite"):
                        verify_directory(directory)

            data = witness()
            generated, _ = verify_data(data)
            generated["checks"][0]["leaves"][0]["depth"] = 0.0
            write_json(coefficients, data)
            write_json(directory / "subdivision.json", generated)
            with self.assertRaisesRegex(VerificationError, "floating-point or non-finite"):
                verify_directory(directory)

    def test_cli_cannot_accept_pde_review_status_from_input(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            coefficients = directory / "coefficients.json"
            report_file = directory / "report.json"
            command = [sys.executable, "-m", "checker_even_radial_d6_d8", str(directory),
                       "--output", str(report_file)]
            data = witness("8")
            write_json(coefficients, data)
            result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=15)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(report_file.read_text(encoding="utf-8"))
            self.assertIs(report["pde_reviewed"], False)
            self.assertIs(report["certificates"][0]["pde_reviewed"], False)

            data["pde_reviewed"] = True
            write_json(coefficients, data)
            result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=15)
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertIn("expected exactly", result.stderr)
            report = json.loads(report_file.read_text(encoding="utf-8"))
            self.assertIs(report["pde_reviewed"], False)
            self.assertEqual(report["certificates"], [])
            self.assertIs(report["failures"][0]["pde_reviewed"], False)


if __name__ == "__main__":
    unittest.main()
