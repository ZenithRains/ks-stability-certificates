"""Independent low-degree acceptance and rejection cases for the new contract."""

import json
from pathlib import Path
import tempfile
import unittest

from checker import VerificationError
from checker_1d import CONTRACT_ID
from checker_1d.core import verify_data, verify_directory


def simple_witness():
    # h(s)=(s-1)^2/2 and G(t)=(t-1)/2 on [1/2,2]^2.
    return {
        "alpha": "1/10", "a": "1/2", "V": "2", "M": "2",
        "lo": [1], "hi": [1], "G": [1], "denominator": 2,
        "delta": "1/100", "h_convexity": "1/100", "G_derivative": "1/100",
        "dimension_bound": "1", "square_S": "9/10", "square_P": "1/100",
    }


class OneDimensionalContractTests(unittest.TestCase):
    def test_quadratic_entropy_is_certified_on_whole_rectangle(self):
        generated, comparisons = verify_data(simple_witness())
        self.assertEqual(len(generated["checks"]), 11)
        self.assertEqual(sum(c["name"].startswith("P_") for c in generated["checks"]), 8)
        self.assertEqual(comparisons["square_identity"], "passed")
        self.assertEqual(comparisons["smaller_alpha_square_identity"], "passed")

    def test_square_remainders_are_required(self):
        for field,value in (("square_S","2"),("square_P","1")):
            candidate=simple_witness();candidate[field]=value
            with self.subTest(field=field), self.assertRaises(VerificationError):
                verify_data(candidate)

    def test_dimension_and_normalization_are_required(self):
        for field,value in (("dimension_bound","4"),("dimension_bound",1),("lo",[2])):
            candidate=simple_witness();candidate[field]=value
            with self.subTest(field=field,value=value), self.assertRaises(VerificationError):
                verify_data(candidate)

    def test_strict_comparison_is_required(self):
        candidate=simple_witness();candidate["V"]="1001/1000"
        with self.assertRaises(VerificationError):
            verify_data(candidate)

    def test_receipt_binds_own_shared_and_contract_sources(self):
        with tempfile.TemporaryDirectory() as directory:
            Path(directory,"coefficients.json").write_text(json.dumps(simple_witness()))
            report=verify_directory(directory)
        self.assertEqual(report["contract_id"],CONTRACT_ID)
        self.assertEqual(report["dimension_bound"],"1")
        self.assertIs(report["pde_reviewed"],False)
        for key in ("coefficients_sha256","checker_sha256","shared_checker_sha256","contract_sha256"):
            self.assertEqual(len(report[key]),64)
        self.assertEqual(set(report["shared_sources_sha256"]),
                         {"checker/__init__.py","checker/inputs.py","checker/bernstein.py"})
        self.assertEqual(report["smaller_alpha_entropy_identity"],"passed")


if __name__=="__main__":
    unittest.main()
