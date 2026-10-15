#!/usr/bin/env python3
"""Self-contained controls for the fixed research primal replay.

The positive fixture is built in; no coefficient-record PR is required.
"""
import argparse
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import unittest

REPO=Path(__file__).resolve().parents[1]
SOURCE=REPO/'research/continuum-20261015/primal/exact_primal.py'
spec=importlib.util.spec_from_file_location('exact_primal_controls',SOURCE)
primal=importlib.util.module_from_spec(spec)
spec.loader.exec_module(primal)
primal.initialize(REPO)

def fixture():
    return {'scope':'research entropy only, fixed exact rectangle; no optimum claim',
        'alpha':'1/10','a':'4/5','V':'11/10','M':'2',
        'normalization':'integral k + integral m + c =1','degree':0,
        'h_knots':['4/5','1','2'],'signal_knots':['4/5','1','11/10'],
        'h_Bernstein_curvatures':[['1/2'],['1/2']],
        'm_Bernstein_coefficients':[['4/3'],['4/3']],
        'potential_coefficient':'0','delta':'1/100',
        'numerical_report_sha256':'0'*64}

class PrimalControls(unittest.TestCase):
    def test_positive_tiny_complete_cover(self):
        polys,summary=primal.polynomials(fixture())
        self.assertEqual(summary['normalization'],'1')
        self.assertEqual(len(polys),8)
        self.assertTrue(all(primal.certify(poly,name)['leaves'] for name,poly in polys.items()))

    def test_reject_float(self):
        raw=json.dumps(fixture()).replace('"alpha": "1/10"','"alpha": 0.1').encode()
        with self.assertRaises(ValueError):primal.read_input(raw)

    def test_reject_duplicate_key(self):
        with self.assertRaises(ValueError):primal.read_input(b'{"x":1,"x":2}')

    def test_reject_bool_degree(self):
        data=fixture();data['degree']=True
        with self.assertRaises(ValueError):primal.polynomials(data)

    def test_reject_unknown_field(self):
        data=fixture();data['extra']='1'
        with self.assertRaises(ValueError):primal.polynomials(data)

    def test_reject_missing_equilibrium(self):
        data=fixture();data['h_knots'][1]='999/1000'
        with self.assertRaises(ValueError):primal.polynomials(data)

    def test_reject_missed_signal_endpoint(self):
        data=fixture();data['signal_knots'][-1]='109/100'
        with self.assertRaises(ValueError):primal.polynomials(data)

    def test_reject_negative_shape(self):
        data=fixture();data['h_Bernstein_curvatures'][0][0]='-1'
        with self.assertRaises(ValueError):primal.polynomials(data)

    def test_reject_wrong_normalized_mass(self):
        data=fixture();data['potential_coefficient']='1'
        with self.assertRaises(ValueError):primal.polynomials(data)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path);args=parser.parse_args()
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(PrimalControls)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    if args.output:
        paths=[SOURCE,Path(__file__).resolve(),REPO/'verification/one-dimensional-20261015/independent_receipt_review.py']
        receipt={'status':'passed' if result.wasSuccessful() else 'failed','tests':result.testsRun,'positive_tiny_full_cover':1,'malformed_rejection_controls':8,'failures':len(result.failures),'errors':len(result.errors),'source_hashes':{str(p.relative_to(REPO)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}}
        args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(receipt,separators=(',',':'))+'\n')
    raise SystemExit(0 if result.wasSuccessful() else 1)
