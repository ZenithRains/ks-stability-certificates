"""Run with ``python -m unittest discover -v`` from the repository root."""

import copy
from fractions import Fraction
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import sympy as sp

from checker import VerificationError
from checker.bernstein import certify
from checker.core import verify_data, verify_directory
from checker.inputs import load_json, parameters


ROOT = Path(__file__).resolve().parents[1]


class CheckerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = json.loads((ROOT / "certificates/all-d-0781/coefficients.json").read_text())

    def mutated(self, **changes):
        result = copy.deepcopy(self.base)
        result.update(changes)
        return result

    def test_both_historical_certificates_are_rebuilt(self):
        for name, dimension, pieces, depth in (
            ("all-d-0781", "all", 227, 13), ("d-le-4-0805", "4", 163, 12)
        ):
            with self.subTest(name=name):
                result = verify_directory(ROOT / "certificates" / name)
                self.assertEqual(result["status"], "algebra-certified")
                self.assertFalse(result["pde_reviewed"])
                self.assertEqual(result["dimension_bound"], dimension)
                self.assertEqual(result["continuous_domain_checks"], 11)
                self.assertEqual((result["subrectangles"], result["maximum_depth"]), (pieces, depth))
                self.assertTrue(result["archived_subdivision"]["matches_recomputed"])

    def test_new_exact_scaled_candidate_is_supported(self):
        # Same h, alpha and G divided by two: the scaling identity guarantees
        # another certificate. Its endpoint/denominator are not historical ones.
        data = self.mutated(alpha="781/2000", delta="1/2000", G_derivative="1/100000")
        data["denominator"] *= 2
        data["lo"] = [2 * n for n in data["lo"]]
        data["hi"] = [2 * n for n in data["hi"]]
        generated, _ = verify_data(data)
        self.assertEqual(len(generated["checks"]), 11)

    def test_wrong_normalization_is_rejected(self):
        data = self.mutated()
        data["hi"][0] += 1
        with self.assertRaisesRegex(VerificationError, "normalization high"):
            verify_data(data)

    def test_nonpositive_margins_are_rejected(self):
        for field in ("delta", "h_convexity", "G_derivative"):
            for value in ("0", "-1/1000"):
                with self.subTest(field=field, value=value):
                    with self.assertRaisesRegex(VerificationError, "strictly positive"):
                        parameters(self.mutated(**{field: value}))

    def test_scope_and_parameter_domains_are_explicit(self):
        for value in ("5", "four", 4, None, True):
            with self.subTest(scope=value):
                with self.assertRaisesRegex(VerificationError, "dimension_bound"):
                    parameters(self.mutated(dimension_bound=value))
        for key, value in (("alpha", "1"), ("a", "0"), ("M", "1"), ("V", "1")):
            with self.subTest(key=key):
                with self.assertRaises(VerificationError):
                    parameters(self.mutated(**{key: value}))

    def test_decimal_strings_floats_booleans_and_unknown_fields_are_rejected(self):
        for value in ("0.781", 0.781, "7810/10000"):
            with self.subTest(alpha=value):
                with self.assertRaises(VerificationError):
                    parameters(self.mutated(alpha=value))
        for value in (1.0, True):
            data = self.mutated()
            data["lo"][0] = value
            with self.assertRaisesRegex(VerificationError, "JSON integer"):
                parameters(data)
        with self.assertRaisesRegex(VerificationError, "unknown fields"):
            parameters(self.mutated(skip_checks=True))

    def test_raw_json_rejects_duplicate_keys_floats_and_nonfinite_numbers(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "candidate.json"
            for raw in ('{"alpha":"1/2","alpha":"3/4"}', '{"alpha":0.781}', '{"alpha":NaN}'):
                with self.subTest(raw=raw):
                    path.write_text(raw)
                    with self.assertRaises(VerificationError):
                        load_json(path)

    def test_overstated_alpha_fails_comparison(self):
        with self.assertRaisesRegex(VerificationError, "comparison"):
            verify_data(self.mutated(alpha="99/100"))

    def test_bernstein_detects_a_negative_interval_between_coarse_samples(self):
        x, y = sp.symbols("x y")
        expression = (x - sp.Rational(1, 3)) ** 2 - sp.Rational(1, 1000)
        self.assertGreater(expression.subs(x, 0), 0)
        self.assertGreater(expression.subs(x, 1), 0)
        with self.assertRaisesRegex(VerificationError, "exact negative"):
            certify(expression, x, y, "negative_narrow_interval")

    def test_generated_cover_includes_boundary_zeros(self):
        x, y = sp.symbols("x y")
        result = certify((x - sp.Rational(1, 2)) ** 2, x, y, "nonnegative_square")
        area = sum((Fraction(leaf["box"][1]) - Fraction(leaf["box"][0]))
                   * (Fraction(leaf["box"][3]) - Fraction(leaf["box"][2])) for leaf in result["leaves"])
        self.assertEqual(area, 1)
        self.assertEqual(len(result["leaves"]), 2)

    def test_optimized_python_still_rejects_an_invalid_normalization(self):
        data = self.mutated()
        data["hi"][0] += 1
        with tempfile.TemporaryDirectory() as temporary:
            (Path(temporary) / "coefficients.json").write_text(json.dumps(data))
            result = subprocess.run([sys.executable, "-O", "-m", "checker", temporary],
                                    cwd=ROOT, env=os.environ.copy(), capture_output=True,
                                    text=True, timeout=90)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("normalization high", result.stderr)
        self.assertNotIn("ALGEBRA CERTIFIED", result.stdout)


if __name__ == "__main__":
    unittest.main()
