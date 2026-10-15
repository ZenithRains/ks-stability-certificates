"""Acceptance, origin cancellation, resource, and outward-rounding controls."""

from fractions import Fraction as F
import json
from pathlib import Path
import tempfile
import unittest

from checker import VerificationError
from checker.inputs import load_json
from checker_radial import CONTRACT_ID
from checker_radial.core import verify_data, verify_directory
from checker_radial.inputs import parameters
from checker_radial.signal import _d3, signal_and_comparison


def simple_witness(dimension="3"):
    result={
        "alpha":"1/10","a":"1/2","V":"2","M":"2",
        "lo":[1],"hi":[1],"G":[1],"denominator":2,
        "delta":"1/100","h_convexity":"1/100","G_derivative":"1/100",
        "dimension_bound":dimension,"signal_K":"19/20",
    }
    result["radial_calibration"]=(
        {"kind":"d3-polynomial","beta":"1","b":["-10/19"]} if dimension=="3" else
        {"kind":"d4-quadratic","beta":"2","b":"-1","c":"-1",
         "steps_per_unit":32,"tail_start":4})
    return result


class RadialContractTests(unittest.TestCase):
    def test_three_dimensional_exact_moment_acceptance(self):
        generated,comparisons=verify_data(simple_witness())
        self.assertEqual(len(generated["checks"]),11)
        self.assertEqual(sum(c["name"].startswith("P_") for c in generated["checks"]),8)
        self.assertEqual(comparisons["exact_exponential_moments"],"passed")
        self.assertEqual(comparisons["radial_integration_identity"],"passed")
        self.assertEqual(comparisons["smaller_alpha_square_identity"],"passed")

    def test_four_dimensional_full_tail_acceptance(self):
        generated,comparisons=verify_data(simple_witness("4"))
        self.assertEqual(len(generated["checks"]),11)
        self.assertEqual(comparisons["quadrature_cells"],128)
        self.assertEqual(comparisons["infinite_tail"],"passed")
        self.assertGreater(F(comparisons["tail_upper"]),0)
        self.assertEqual(comparisons["kernel_positive_decomposition"],"passed")

    def test_three_dimensional_origin_cancellation_is_required(self):
        data=simple_witness();data["radial_calibration"]["b"][0]="-1/2"
        with self.assertRaisesRegex(VerificationError,"origin"):
            verify_data(data)

    def test_requested_capacity_is_checked(self):
        for dimension in ("3","4"):
            data=simple_witness(dimension);data["signal_K"]="999999/1000000"
            with self.subTest(dimension=dimension),self.assertRaisesRegex(VerificationError,"capacity"):
                verify_data(data)

    def test_four_dimensional_q_sign_is_required(self):
        data=simple_witness("4");data["radial_calibration"]["b"]="-3"
        with self.assertRaisesRegex(VerificationError,"positive convex"):
            verify_data(data)

    def test_dimension_kind_pair_and_coarse_quadrature_are_checked(self):
        data=simple_witness();data["radial_calibration"]["kind"]="d4-quadratic"
        with self.assertRaisesRegex(VerificationError,"d3-polynomial"):
            parameters(data)
        data=simple_witness("4")
        data.update({"alpha":"409/500","signal_K":"861/1000"})
        data["radial_calibration"].update({"beta":"99/50","b":"-1377/1000",
                                          "c":"-1121/1000","tail_start":16})
        with self.assertRaisesRegex(VerificationError,"capacity"):
            signal_and_comparison(data,parameters(data))

    def test_strict_comparison_and_entropy_are_required(self):
        for key,value in (("V","1001/1000"),("lo",[2]),("G",[-1])):
            data=simple_witness();data[key]=value
            with self.subTest(field=key),self.assertRaises(VerificationError):
                verify_data(data)

    def test_bounded_closed_schema(self):
        changes=[("dimension_bound",3),("dimension_bound","all"),("signal_K","2/4")]
        for field,value in changes:
            data=simple_witness();data[field]=value
            with self.subTest(field=field,value=value),self.assertRaises(VerificationError):
                parameters(data)
        for field,value in (("steps_per_unit",True),("steps_per_unit",48),
                            ("steps_per_unit",65536),("tail_start",33),
                            ("beta","1/2"),("beta","5"),("b","0")):
            data=simple_witness("4");data["radial_calibration"][field]=value
            with self.subTest(field=field,value=value),self.assertRaises(VerificationError):
                parameters(data)
        for mutation in (lambda d:d.update({"trusted":True}),
                         lambda d:d["radial_calibration"].update({"J":"1"}),
                         lambda d:d["radial_calibration"].update({"b":["0"]*18})):
            data=simple_witness();mutation(data)
            with self.assertRaises(VerificationError):parameters(data)

    def test_json_duplicate_and_float_rejection(self):
        for content in ('{"alpha":"1/10","alpha":"1/5"}','{"alpha":0.1}',
                        '{"alpha":NaN}'):
            with tempfile.TemporaryDirectory() as directory:
                path=Path(directory,"coefficients.json");path.write_text(content)
                with self.subTest(content=content),self.assertRaises(VerificationError):load_json(path)

    def test_three_dimensional_moment_matches_independent_quadratic_integral(self):
        # beta=1,b=-10/19 gives s=-2-18r/19-39r²/38 and
        # q=-17/19-81r/38+39r²/38. Direct factorial sum checks the recipe.
        calibration=simple_witness()["radial_calibration"]
        J,details=_d3(F(1,10),calibration)
        b=F(-10,19);A=F(39,20);B=F(9,5);E=F(19,5);C=F(1,20)
        s=[E*b,B*b,A*b]
        q=[s[1]+s[1]-s[0]-1,3*s[2]-s[1],-s[2]]
        # Constant term of s'+s[1:]-s-beta² is 2*s[1]-s[0]-1.
        polynomial=[F(0)]*5
        for i,x in enumerate(q):
            for j,y in enumerate(q):polynomial[i+j]+=x*y/C
        for i,x in enumerate([0,0,E,B,A]):polynomial[i]+=x*b*b
        from math import factorial
        independent=1+sum(v*factorial(i+1) for i,v in enumerate(polynomial))
        self.assertEqual(J,independent)
        self.assertEqual(list(map(F,details["q_coefficients"])),q)

    def test_receipt_binds_own_shared_and_contract_sources(self):
        with tempfile.TemporaryDirectory() as directory:
            Path(directory,"coefficients.json").write_text(json.dumps(simple_witness()))
            report=verify_directory(directory)
        self.assertEqual(report["contract_id"],CONTRACT_ID)
        self.assertEqual(report["dimension_bound"],"3")
        self.assertIs(report["pde_reviewed"],False)
        for key in ("coefficients_sha256","checker_sha256","shared_checker_sha256","contract_sha256"):
            self.assertEqual(len(report[key]),64)
        self.assertIn("checker_radial/signal.py",report["checker_sources_sha256"])
        self.assertEqual(set(report["shared_sources_sha256"]),
                         {"checker/__init__.py","checker/inputs.py","checker/bernstein.py"})


if __name__=="__main__":
    unittest.main()
