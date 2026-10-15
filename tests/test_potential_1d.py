"""Acceptance and rejection controls for positive-potential entropy certificates."""

import json
from pathlib import Path
import tempfile
import unittest

from checker import VerificationError
from checker.inputs import load_json
from checker_potential_1d import CONTRACT_ID
from checker_potential_1d.core import verify_data, verify_directory
from checker_potential_1d.inputs import parameters


def simple_witness():
    return {
        "alpha": "1/10", "a": "1/2", "V": "2", "M": "2",
        "lo": [1], "hi": [1], "G": [1], "denominator": 2,
        "delta": "1/100", "h_convexity": "1/100", "G_derivative": "1/100",
        "dimension_bound": "1", "square_S": "9/10", "square_P": "1/100",
        "nonlocal_c": "1/100",
    }


class PositivePotentialContractTests(unittest.TestCase):
    def test_positive_potential_quadratic_witness(self):
        generated, comparisons = verify_data(simple_witness())
        self.assertEqual(len(generated["checks"]), 11)
        self.assertEqual(sum(c["name"].startswith("P_") for c in generated["checks"]), 8)
        self.assertIn("G_potential_gradient", [c["name"] for c in generated["checks"]])
        self.assertEqual(comparisons["square_identity"], "passed")
        self.assertEqual(comparisons["smaller_alpha_square_identity"], "passed")

    def test_zero_potential_recovers_local_entropy_case(self):
        data = simple_witness(); data["nonlocal_c"] = "0"
        generated, _ = verify_data(data)
        self.assertEqual(len(generated["checks"]), 11)

    def test_signal_gradient_compensation_is_required(self):
        data = simple_witness(); data["nonlocal_c"] = "10"
        with self.assertRaisesRegex(VerificationError, "G_potential_gradient"):
            verify_data(data)

    def test_cubic_joint_term_is_checked(self):
        # The corrected gradient is positive for c=2, while the high-density,
        # low-signal joint expression is negative at s=3/2,r=1/2.
        data = simple_witness(); data["nonlocal_c"] = "2"
        with self.assertRaisesRegex(VerificationError, "P_"):
            verify_data(data)

    def test_nonlocal_coefficient_closed_schema(self):
        for value in ("-1", "2/4", 0.01, True, "1e-2"):
            data = simple_witness(); data["nonlocal_c"] = value
            with self.subTest(value=value), self.assertRaises(VerificationError):
                parameters(data)
        for mutation in (lambda d: d.pop("nonlocal_c"),
                         lambda d: d.update({"potential_coefficient": "1/100"}),
                         lambda d: d.update({"dimension_bound": 1})):
            data = simple_witness(); mutation(data)
            with self.assertRaises(VerificationError):
                parameters(data)

    def test_signal_square_and_c2_normalization_are_required(self):
        for field, value in (("square_S", "2"), ("square_P", "1"),
                             ("V", "1001/1000"), ("lo", [2])):
            data = simple_witness(); data[field] = value
            with self.subTest(field=field), self.assertRaises(VerificationError):
                verify_data(data)

    def test_json_duplicate_float_and_nonfinite_rejection(self):
        for content in ('{"nonlocal_c":"1","nonlocal_c":"2"}',
                        '{"nonlocal_c":0.01}', '{"nonlocal_c":NaN}'):
            with tempfile.TemporaryDirectory() as directory:
                path = Path(directory, "coefficients.json"); path.write_text(content)
                with self.subTest(content=content), self.assertRaises(VerificationError):
                    load_json(path)

    def test_receipt_binds_own_shared_and_contract_sources(self):
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, "coefficients.json").write_text(json.dumps(simple_witness()))
            report = verify_directory(directory)
        self.assertEqual(report["contract_id"], CONTRACT_ID)
        self.assertEqual(report["dimension_bound"], "1")
        self.assertIs(report["pde_reviewed"], False)
        for key in ("coefficients_sha256", "checker_sha256", "shared_checker_sha256", "contract_sha256"):
            self.assertEqual(len(report[key]), 64)
        self.assertEqual(set(report["shared_sources_sha256"]),
                         {"checker/__init__.py", "checker/inputs.py", "checker/bernstein.py"})
        self.assertIn("checker_potential_1d/core.py", report["checker_sources_sha256"])
        self.assertEqual(report["smaller_alpha_entropy_identity"], "passed")
        self.assertEqual(report["smaller_alpha_gradient_identity"], "passed")


if __name__ == "__main__":
    unittest.main()
