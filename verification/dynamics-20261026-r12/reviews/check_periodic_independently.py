#!/usr/bin/env python3
"""Independent rational checks for the growth-independent periodic theorem.

The kernel calculation is reconstructed with exponentials as formal
Laurent variables.  The three examples use a geometric-series majorant
for cosh, independently of the author's tighter Taylor implementation.
Analytic maxima, Dini comparison and PDE continuation are reviewed in prose.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
import json


class P:
    def __init__(self, terms=None):
        self.terms = {m:F(c) for m,c in (terms or {}).items() if c}

    def __add__(self, other):
        out=dict(self.terms)
        for m,c in other.terms.items():
            out[m]=out.get(m, F(0))+c
        return P(out)

    def __neg__(self):
        return P({m:-c for m,c in self.terms.items()})

    def __sub__(self, other):
        return self + -other

    def __mul__(self, other):
        out={}
        for m,c in self.terms.items():
            for n,d in other.terms.items():
                r=tuple(a+b for a,b in zip(m,n))
                out[r]=out.get(r,F(0))+c*d
        return P(out)


def mono(a,b=0,c=F(1)):
    return P({(a,b):c})


def main():
    parser=argparse.ArgumentParser()
    here=Path(__file__).resolve().parent
    parser.add_argument('--source',type=Path,
                        default=here.parent/'budget/growth-independent-periodic-stability.md')
    parser.add_argument('--output',type=Path,
                        default=here/'independent-periodic-receipt.json')
    args=parser.parse_args()

    # A=e^(L/4), B=e^(s/2), 1 <= B <= A.  Direct integration of
    # the positive kernel-difference arc gives 1 - numerator/denominator.
    direct_num=mono(2,-1)-mono(-2,1)+mono(0,1)-mono(0,-1)
    direct_den=mono(2)-mono(-2)
    closed_num=mono(1,-1)+mono(-1,1)
    closed_den=mono(1)+mono(-1)
    assert not (direct_num*closed_den-closed_num*direct_den).terms

    # At the maximizing half-period, B=A; the overlap is 2/(A+A^-1).
    at_half={}
    for (a,b),c in closed_num.terms.items():
        at_half[a+b]=at_half.get(a+b,F(0))+c
    assert at_half == {0:F(2)}

    # cosh x <= sum_n (x^2/2)^n = 1/(1-x^2/2), because (2n)! >= 2^n.
    # Thus sech x >= 1-x^2/2.  No transcendental floating-point acceptance.
    examples=[]
    for alpha,period in [(F(99,100),F(1,2)),
                         (F(999,1000),F(1,6)),
                         (F(9999,10000),F(1,32))]:
        x=period/4
        assert 0 < x*x/2 < 1
        sech_lower=1-x*x/2
        contraction_lower=1-alpha*(2-sech_lower)
        assert contraction_lower > 0
        examples.append({'alpha':str(alpha),'period':str(period),
                         'sech_lower':str(sech_lower),
                         'contraction_lower':str(contraction_lower)})

    # The proposed period 1/2 is outside the old simple condition at
    # lambda=3000 and alpha=99/100: k=4*pi, so k^2 <16*(22/7)^2.
    old_upper=16*F(22,7)**2
    old_required=F(99,100)**2*F(3000,4)
    assert old_upper < old_required
    # The sharper old spectral condition also fails: k/(1+k^2) decreases
    # for k>1, and k=4*pi<88/7, so c(k)>616/7793.
    spectral_lower=F(99,100)**2*3000*F(616,7793)**2
    assert spectral_lower > 4

    receipt={
        'status':'passed',
        'scope':'exact kernel algebra and sufficient rational example bounds; PDE implications reviewed separately',
        'checks':['positive-arc integral equals the hyperbolic overlap formula',
                  'half-period overlap numerator',
                  'three positive rational contraction margins',
                  'new example outside both the older simple and exact spectral conditions'],
        'examples':examples,
        'source_sha256':hashlib.sha256(args.source.read_bytes()).hexdigest(),
    }
    args.output.write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt,indent=2))


if __name__=='__main__':
    main()
