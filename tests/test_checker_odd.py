"""Whole-box controls for the odd-dimensional radial calibration interface."""

from fractions import Fraction as F
import json
from math import factorial
from pathlib import Path
import tempfile
import unittest

from checker import VerificationError
from checker.inputs import load_json
from checker_odd import CONTRACT_ID
from checker_odd.core import verify_data, verify_directory
from checker_odd.inputs import parameters
from checker_odd.signal import calibration, kernel_data


def simple_witness(dimension="5"):
    # The first-order data satisfy all pole conditions for beta=1,alpha=1/10.
    bases={"5":["0","10/9"],"7":["0","10/81"],
           "9":["0","14/405","2/135","2/405"]}
    return {"alpha":"1/10","a":"1/2","V":"2","M":"2",
            "lo":[1],"hi":[1],"G":[1],"denominator":2,
            "delta":"1/100","h_convexity":"1/100","G_derivative":"1/100",
            "dimension_bound":dimension,"signal_K":"19/20",
            "radial_calibration":{"kind":"odd-polynomial","beta":"1","b":bases[dimension]}}


class OddContractTests(unittest.TestCase):
    def test_five_dimensional_whole_rectangle(self):
        generated,comparison=verify_data(simple_witness())
        self.assertEqual(len(generated["checks"]),11)
        self.assertEqual(sum(c["name"].startswith("P_") for c in generated["checks"]),8)
        self.assertEqual(comparison["pole_cancellation"],"passed")
        self.assertEqual(comparison["exact_exponential_moments"],"passed")
        self.assertEqual(comparison["smaller_alpha_square_identity"],"passed")

    def test_higher_dimension_normalizations_and_constant_function(self):
        # For f=1 the dual identity reads integral W*q0*exp(-beta*r)/P(0)=1.
        # This checks the nonunit P(0) boundary factors in dimensions seven/nine.
        for dimension,P0,c in (("5",1,3),("7",3,15),("9",15,105)):
            data=simple_witness(dimension)
            generated,comparison=verify_data(data)
            P,actual_c,Dp=kernel_data(dimension,F(1,10))
            self.assertEqual(actual_c,c)
            self.assertEqual(P[0],P0)
            self.assertEqual(F(comparison["kernel_normalization"]),F(c,P0*P0))
            q=list(map(F,comparison["q_coefficients"]))
            integral=sum((x*y*factorial(i+j+1) for i,x in enumerate(P)
                          for j,y in enumerate(q)),F(0))/P0
            self.assertEqual(integral,1)
            self.assertEqual(len(generated["checks"]),11)

    def test_origin_and_other_poles_are_required(self):
        for dimension,index in (("5",0),("5",1),("7",1),("9",2)):
            data=simple_witness(dimension)
            b=data["radial_calibration"]["b"]
            b[index]=str(F(b[index])+F(1,1000))
            with self.subTest(dimension=dimension,index=index),self.assertRaisesRegex(VerificationError,"pole"):
                verify_data(data)

    def test_requested_capacity_is_recomputed_exactly(self):
        for dimension in ("5","7","9"):
            data=simple_witness(dimension);data["signal_K"]="999999/1000000"
            with self.subTest(dimension=dimension),self.assertRaisesRegex(VerificationError,"capacity"):
                verify_data(data)
        # This rejection resolves a capacity margin below 10^-15.
        data=simple_witness("9")
        data["signal_K"]="950000000000001/1000000000000000"
        with self.assertRaisesRegex(VerificationError,"capacity"):
            verify_data(data)

    def test_strict_comparison_and_entropy_controls(self):
        for key,value in (("V","1001/1000"),("lo",[2]),("G",[-1])):
            data=simple_witness();data[key]=value
            with self.subTest(key=key),self.assertRaises(VerificationError):verify_data(data)

    def test_closed_bounded_schema(self):
        for field,value in (("dimension_bound",5),("dimension_bound","3"),
                            ("dimension_bound","all"),("signal_K","2/4")):
            data=simple_witness();data[field]=value
            with self.subTest(field=field,value=value),self.assertRaises(VerificationError):parameters(data)
        for field,value in (("kind","d3-polynomial"),("beta","1/2"),("beta","9"),
                            ("beta",1),("b",["0"]*18),("b",["2/4"]),("b",["1"*121])):
            data=simple_witness();data["radial_calibration"][field]=value
            with self.subTest(field=field,value=value),self.assertRaises(VerificationError):parameters(data)
        for extra in ("J","P","q","trusted"):
            data=simple_witness();data["radial_calibration"][extra]="1"
            with self.subTest(extra=extra),self.assertRaises(VerificationError):parameters(data)

    def test_json_float_and_duplicate_rejection(self):
        for content in ('{"alpha":0.1}','{"alpha":NaN}','{"alpha":"1/10","alpha":"1/5"}'):
            with tempfile.TemporaryDirectory() as directory:
                path=Path(directory,"coefficients.json");path.write_text(content)
                with self.subTest(content=content),self.assertRaises(VerificationError):load_json(path)

    def test_receipt_binds_own_shared_and_contract(self):
        with tempfile.TemporaryDirectory() as directory:
            Path(directory,"coefficients.json").write_text(json.dumps(simple_witness()))
            report=verify_directory(directory)
        self.assertEqual(report["contract_id"],CONTRACT_ID)
        self.assertEqual(report["dimension_bound"],"5")
        self.assertIs(report["pde_reviewed"],False)
        for key in ("coefficients_sha256","checker_sha256","shared_checker_sha256","contract_sha256"):
            self.assertEqual(len(report[key]),64)
        self.assertIn("checker_odd/signal.py",report["checker_sources_sha256"])
        self.assertEqual(set(report["shared_sources_sha256"]),
                         {"checker/__init__.py","checker/inputs.py","checker/bernstein.py"})


if __name__=="__main__":unittest.main()
