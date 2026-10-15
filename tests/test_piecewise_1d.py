"""Complete segment covers, continuity, unsafe chains and equilibrium controls."""
from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
import tempfile
import unittest

import sympy as sp

from checker import VerificationError
from checker.inputs import load_json
from checker_piecewise_1d import CONTRACT_ID
from checker_piecewise_1d.core import verify_data, verify_directory
from checker_piecewise_1d.floor import floor_and_comparison
from checker_piecewise_1d.inputs import parameters, expected_check_names, validate_archive
from checker_piecewise_1d.recipe import reconstruct, exact


def simple_witness(extra_segments=False):
    nodes = ["1/2", "3/4", "1", "3/2", "2"] if extra_segments else ["1/2", "1", "2"]
    signal = ["1/2", "7/8", "1", "5/4", "2"] if extra_segments else ["1/2", "1", "2"]
    return {
        "contract_id": CONTRACT_ID, "alpha": "1/10", "a": "1/2", "V": "2", "M": "2",
        "potential_coefficient": "0", "delta": "1/100", "h_convexity": "1/100",
        "modified_G_derivative": "1/100", "denominator": 2,
        "h_knots": nodes, "h_curvatures": [[2] for _ in nodes[1:]],
        "signal_knots": signal, "modified_G_derivatives": [[1] for _ in signal[1:]],
        "floor": {"square_S": "9/10", "square_P": "1/50", "initial_a": "1/4",
                  "gamma": "1", "atoms": [{"degree": 2, "weight": "1/100"}],
                  "stages": [{"V": "2", "a_out": "1/2"}]},
    }


class PiecewiseContractTests(unittest.TestCase):
    def test_full_product_cover_and_floor_chain(self):
        data = simple_witness(True)
        generated, comparison = verify_data(data)
        self.assertEqual([check["name"] for check in generated["checks"]],
                         expected_check_names(data))
        self.assertEqual(len(generated["checks"]), 28)
        self.assertEqual(sum("triangle" in c["name"] for c in generated["checks"]), 8)
        self.assertEqual(sum(c["name"].endswith("rectangle") for c in generated["checks"]), 12)
        self.assertEqual(comparison["adjoint_identity"], "passed")
        self.assertGreater(F(comparison["stages"][0]["signal_margin"]), 0)
        self.assertGreaterEqual(F(comparison["smaller_alpha_compatibility_margin"]), 0)

    def test_integrated_recipe_controls_every_interface(self):
        data = simple_witness(True)
        data["h_curvatures"][-1] = [4]
        data["modified_G_derivatives"][-1] = [3]
        model = reconstruct(data)
        s, r = model["s"], model["r"]
        for j, node in enumerate(model["h_nodes"][1:-1]):
            self.assertEqual(model["h"][j].subs(s, exact(node)),
                             model["h"][j+1].subs(s, exact(node)))
            self.assertEqual(model["hp"][j].subs(s, exact(node)),
                             model["hp"][j+1].subs(s, exact(node)))
        for j, node in enumerate(model["g_nodes"][1:-1]):
            self.assertEqual(model["G"][j].subs(r, exact(node)),
                             model["G"][j+1].subs(r, exact(node)))
        self.assertNotEqual(model["curvature"][-2], model["curvature"][-1])
        self.assertNotEqual(sp.diff(model["G"][-2], r), sp.diff(model["G"][-1], r))

    def test_curvature_jump_at_equilibrium_preserves_C1_anchors(self):
        data = simple_witness()
        data["denominator"] = 4
        data["h_curvatures"] = [[5], [3]]
        data["modified_G_derivatives"] = [[2], [2]]
        model = reconstruct(data)
        s = model["s"]
        self.assertEqual([p.subs(s, 1) for p in model["curvature"]],
                         [sp.Rational(5, 4), sp.Rational(3, 4)])
        self.assertEqual([p.subs(s, 1) for p in model["h"]], [0, 0])
        self.assertEqual([p.subs(s, 1) for p in model["hp"]], [0, 0])
        verify_data(data)

    def test_malformed_continuity_and_incomplete_segments_are_rejected(self):
        changes = [
            lambda d: d.update({"h_constants": ["0", "1"]}),
            lambda d: d["h_knots"].__setitem__(-1, "3/2"),
            lambda d: d.update({"h_knots": ["1/2", "3/4", "2"]}),
            lambda d: d.update({"h_knots": ["1/2", "1", "1", "2"]}),
            lambda d: d["h_curvatures"].append([2]),
            lambda d: d["h_curvatures"].__setitem__(0, [3]),
        ]
        for change in changes:
            data = simple_witness(); change(data)
            with self.subTest(change=change), self.assertRaises(VerificationError):
                parameters(data)

    def test_exact_equilibrium_negative_corner_is_rejected(self):
        data = simple_witness()
        data["potential_coefficient"] = "100"
        # Shapes stay positive. The low-density/high-signal quadratic is negative at rho=0.
        with self.assertRaisesRegex(VerificationError, "joint_0_1_triangle0: exact negative"):
            verify_data(data)

    def test_shape_violations_and_negative_potential_are_rejected(self):
        for change in (
                lambda d: d["modified_G_derivatives"].__setitem__(0, [-1]),
                lambda d: d.update({"potential_coefficient": "-1"}),
                lambda d: d.update({"h_convexity": "2"})):
            data = simple_witness(); change(data)
            with self.subTest(change=change), self.assertRaises(VerificationError):
                verify_data(data)

    def test_unsafe_floor_chain_and_mismatched_terminal_box_are_rejected(self):
        for change in (
                lambda d: d["floor"].update({"initial_a": "999/1000"}),
                lambda d: d["floor"]["stages"][0].update({"a_out": "1/4"}),
                lambda d: d["floor"]["stages"][0].update({"a_out": "3/5"}),
                lambda d: d["floor"]["stages"][0].update({"V": "10001/10000"}),
                lambda d: d["floor"].update({"stages": []})):
            data = simple_witness(); change(data)
            with self.subTest(change=change), self.assertRaises(VerificationError):
                floor_and_comparison(data, parameters(data))

    def test_bounded_closed_schema_rejects_ambiguous_numbers(self):
        changes = [
            lambda d: d.update({"trusted": True}),
            lambda d: d.update({"contract_id": "another-contract"}),
            lambda d: d.update({"denominator": True}),
            lambda d: d.update({"denominator": 10**24+1}),
            lambda d: d.update({"alpha": "2/20"}),
            lambda d: d["h_curvatures"][0].__setitem__(0, False),
            lambda d: d["h_curvatures"].__setitem__(0, [0]*18),
            lambda d: d["floor"]["atoms"][0].update({"degree": True}),
            lambda d: d["floor"]["atoms"][0].update({"weight": "2/4"}),
            lambda d: d["floor"].update({"N": "1"}),
            lambda d: d["floor"].update({"gamma": "1/2"}),
        ]
        for change in changes:
            data = simple_witness(); change(data)
            with self.subTest(change=change), self.assertRaises(VerificationError):
                parameters(data)
        for content in ('{"alpha":"1/10","alpha":"1/5"}', '{"alpha":0.1}', '{"alpha":NaN}'):
            with tempfile.TemporaryDirectory() as directory:
                path = Path(directory, "coefficients.json"); path.write_text(content)
                with self.subTest(content=content), self.assertRaises(VerificationError):
                    load_json(path)

    def test_archive_cells_are_regenerated_and_complete_family_required(self):
        data = simple_witness(True)
        generated, _ = verify_data(data)
        validate_archive(deepcopy(generated))
        incomplete = deepcopy(generated); incomplete["checks"].pop()
        with self.assertRaises(VerificationError):
            validate_archive(incomplete)
        altered = deepcopy(generated)
        altered["checks"][0]["leaves"][0]["minimum"] = "0"
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, "coefficients.json").write_text(json.dumps(data))
            Path(directory, "subdivision.json").write_text(json.dumps(altered))
            report = verify_directory(directory)
        self.assertIs(report["archived_subdivision"]["used_for_acceptance"], False)
        self.assertIs(report["archived_subdivision"]["matches_recomputed"], False)

    def test_receipt_binds_own_shared_and_contract_sources(self):
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, "coefficients.json").write_text(json.dumps(simple_witness()))
            report = verify_directory(directory)
        self.assertEqual(report["contract_id"], CONTRACT_ID)
        self.assertEqual(report["dimension_bound"], "1")
        self.assertIs(report["pde_reviewed"], False)
        for key in ("coefficients_sha256", "checker_sha256", "shared_checker_sha256", "contract_sha256"):
            self.assertEqual(len(report[key]), 64)
        self.assertIn("checker_piecewise_1d/floor.py", report["checker_sources_sha256"])
        self.assertEqual(set(report["shared_sources_sha256"]),
                         {"checker/__init__.py", "checker/inputs.py", "checker/bernstein.py"})


if __name__ == "__main__":
    unittest.main()
