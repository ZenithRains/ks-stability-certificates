"""Exact signal and full piecewise acceptance controls in dimensions two and four."""

from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from checker import VerificationError

from checker_even_radial import CONTRACT_ID
from checker_even_radial.core import verify_data, verify_directory
from checker_even_radial.inputs import parameters
from checker_even_radial.recipe import reconstruct
from checker_even_radial.signal import signal_and_comparison

ROOT = Path(__file__).resolve().parents[1]

# Fixed rational polynomial fixtures for the signal-only capacity tests.
# These numerator vectors omit the normalization and cancellation constants.
CAPACITY_FIXTURES = (
    ("2", "7/8", "9269/10000", F(6), 16384, 8,
     (
         -18156895515531, 383976424522829, -4333821407579608, 29874370594989921,
         -136825680036057831, 438215222778063294, -1016249423902668763, 1748849793122114590,
         -2272320399384379994, 2255763319924149627, -1723369084011773100, 1016376644373425794,
         -462170823426522833, 161068464272377108, -42504426426017371, 8320132533619084,
         -1167669347994628, 110827292913782, -6359292597081, 166323088884,
     ),
     (
         1259419048745429, -19645814211076805, 175428689450754717, -1000755966533308106,
         3891893322243483861, -10773851833082763171, 21880701426329074134, -33310837633329107232,
         38599286581148911802, -34398656449256222319, 23721587036461497296, -12686597425757364308,
         5252104471716135793, -1672107923881509872, 404303294984165348, -72706107836905042,
         9396391659339472, -823071154527081, 43676268626528, -1058565230714,
     )),
    ("4", "843/1000", "8899/10000", F(909, 200), 4096, 10,
     (
         -5567195394114, 83711158793863, -673827792619296, 3261946182128571,
         -10319800717364562, 22456921164599468, -34800494554394761, 39326255258825394,
         -32923493091074225, 20613315189358301, -9687310319605177, 3409727859628477,
         -890801587880283, 169639637053176, -22807618994782, 2045719428099,
         -109594554757, 2647703889,
     ),
     (
         275439917494322, -3077334009404464, 19373443613072278, -76769144994686225,
         204224603478285154, -380880689146021133, 513018602693592110, -509398586779273213,
         377977220473734198, -211232827088496172, 89131973843166871, -28310831755469773,
         6703824515574763, -1161671103878534, 142634515089074, -11724462522047,
         577655692940, -12883750534,
     )),
)


def witness(dimension="2"):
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


def multisegment_witness(dimension="2"):
    data = witness(dimension)
    data.update(h_knots=["1/2", "3/4", "1", "8/5"], h_curvatures=[[25, 0, 10], [25], [15]],
                signal_knots=["1/2", "1", "6/5", "4/3"], modified_G_derivatives=[[9], [9], [9, 1]])
    return data


def write_json(path, value):
    path.write_text(json.dumps(value), encoding="utf-8")


class EvenRadialTests(unittest.TestCase):
    def test_full_verification_and_receipts_in_both_dimensions(self):
        for dimension in ("2", "4"):
            with self.subTest(dimension=dimension), tempfile.TemporaryDirectory() as temp:
                directory = Path(temp)
                data = multisegment_witness(dimension)
                generated, signal = verify_data(data)
                self.assertEqual(signal["q_coefficients"], ["1"])
                self.assertEqual(signal["jensen_panel_count"], 96)
                self.assertEqual(signal["quadrature_cells"], 128)
                for identity in ("signal_quadratic_reduction", "radial_integration_identity",
                                 "smaller_alpha_square_identity", "riccati_lower_bound_identities",
                                 "origin_cancellation", "outward_quadrature", "infinite_tail"):
                    self.assertEqual(signal[identity], "passed")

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
                    (ROOT / "docs/contract-even-radial.md").read_bytes()).hexdigest())
                self.assertEqual(len(report["checker_sources_sha256"]), 6)
                self.assertIs(report["archived_subdivision"]["matches_recomputed"], True)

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

    def test_capacity_targets(self):
        for dimension, alpha, target, beta, steps, tail, g, s in CAPACITY_FIXTURES:
            with self.subTest(dimension=dimension, alpha=alpha):
                data = witness(dimension)
                data.update(alpha=alpha, signal_K=target, a="1/4", M="7",
                            h_knots=["1/4", "1", "7"], signal_knots=["1/4", "1", "4/3"])
                gp = [F(1)] + [F(value, 10**11) for value in g]
                sp = [2*(gp[1]-beta)] + [F(value, 10**11) for value in s]
                data["radial_calibration"].update(
                    beta=str(beta), steps_per_unit=steps, tail_start=tail,
                    g=list(map(str, gp)), s=list(map(str, sp)))
                signal = signal_and_comparison(data, parameters(data))
                J = F(signal["dual_norm_squared_upper"])
                capacity = F(signal["certified_capacity_lower"])
                self.assertEqual(capacity, 1 - F(alpha)/2 + 1/J)
                self.assertGreater(capacity, F(target))

    def test_contract_dimension_and_shape_schema(self):
        for field, value, error in (
                ("contract_id", "ks-joint-entropy-radial-v1", "contract_id"),
                ("dimension_bound", "3", "dimension_bound"),
                ("dimension_bound", "all", "dimension_bound"),
                ("dimension_bound", 4, "dimension_bound"),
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
        for dimension in ("2", "4"):
            data = witness(dimension)
            data["radial_calibration"]["g"] = ["1", "1/3"]
            with self.subTest(dimension=dimension), self.assertRaisesRegex(VerificationError, "origin cancellation"):
                verify_data(data)

    def test_capacity_comparison_is_strict(self):
        for dimension in ("2", "4"):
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

    def test_cli_cannot_accept_pde_review_status_from_input(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            coefficients = directory / "coefficients.json"
            report_file = directory / "report.json"
            command = [sys.executable, "-m", "checker_even_radial", str(directory),
                       "--output", str(report_file)]
            data = witness("4")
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


if __name__ == "__main__":
    unittest.main()
