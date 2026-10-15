#!/usr/bin/env python3
"""Independent exact weak-dual certificate for positive-potential joint entropy.

This review imports no project checker or optimization package.  The certificate
excludes every convex C1 density entropy and absolutely continuous signal
multiplier on its stated rectangle, with nonnegative corrected derivative and
nonnegative potential coefficient.  It establishes a fixed-rectangle method
obstruction, and makes no assertion of strong duality or PDE instability.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
import json
import sys

sys.set_int_max_str_digits(0)

if not __debug__:
    raise RuntimeError("Run the exact review without Python optimization.")

SCHEMA = "ks-positive-potential-kernel-dual-v1"


def sign(x):
    return int(x > 0)-int(x < 0)


def kernels(alpha, terms, left, right, kind):
    """Return the exact affine/constant kernel on every open cell.

    Both one-sided endpoint limits are checked.  This also handles coincident
    nodes and the two separate sides of the equilibrium anchor.
    """
    coordinate = 0 if kind == "A" else 1
    nodes = sorted({left, F(1), right, *(row[coordinate] for row in terms)})
    cells = []
    for lo, hi in zip(nodes, nodes[1:]):
        middle = (lo+hi)/2
        intercept = slope = F(0)
        for s, r, weight in terms:
            v = s if kind == "A" else r
            if not min(v, F(1)) < middle < max(v, F(1)):
                continue
            if kind == "A":
                intercept += weight*sign(s-1)*s*(s-1)
                slope -= weight*sign(s-1)*alpha*(s-r)
            else:
                intercept -= weight*(s-r)*sign(r-1)
        low, high = intercept+slope*lo, intercept+slope*hi
        assert low <= 0 and high <= 0, (kind, str(lo), str(hi), str(low), str(high))
        cells.append({"interval": [str(lo), str(hi)],
                      "intercept": str(intercept), "slope": str(slope),
                      "left_limit": str(low), "right_limit": str(high)})
    return cells


def verify(path):
    raw = path.read_bytes()
    data = json.loads(raw)
    assert set(data) == {"schema", "alpha", "rectangle", "terms"}
    assert data["schema"] == SCHEMA
    alpha = F(data["alpha"])
    assert 0 < alpha < 1
    box = data["rectangle"]
    assert set(box) == {"a", "V", "M"}
    a, V, M = (F(box[k]) for k in ("a", "V", "M"))
    assert 0 < a < 1 < V <= M
    terms = []
    for row in data["terms"]:
        assert set(row) == {"s", "r", "weight"}
        s, r, weight = (F(row[k]) for k in ("s", "r", "weight"))
        assert a <= s <= M and a <= r <= V and weight >= 0
        terms.append((s, r, weight))
    assert terms
    A = kernels(alpha, terms, a, M, "A")
    B = kernels(alpha, terms, a, V, "B")
    C = sum((w*(s*(s-1)*(r-1)-alpha*(r*r-1)*(s-r)/2)
             for s, r, w in terms), F(0))
    D = sum((w*((s-1)**2+(r-1)**2) for s, r, w in terms), F(0))
    assert C <= 0 and D > 0, (str(C), str(D))
    return {"reviewer": "Codex AI subagent; separate Fraction weak-dual kernel reconstruction",
            "status": "exact fixed-rectangle weak-dual obstruction passed",
            "external_PDE_review": "pending", "PDE_instability_claim": False,
            "strong_duality_used": False, "alpha": str(alpha),
            "rectangle": {k: str(F(v)) for k, v in box.items()},
            "artifact_SHA256": hashlib.sha256(raw).hexdigest(),
            "nonnegative_terms": len(terms), "A_cells": A, "B_cells": B,
            "potential_coefficient_kernel": str(C),
            "strict_quadratic_rhs_weight": str(D),
            "scope": "Every convex C1 h and absolutely continuous G with G'-c*alpha*r>=0; c>=0; equilibrium anchors; any strict quadratic margin on this fixed rectangle"}


def verify_mass_upper(path):
    """Independent midpoint active-set replay, without the root event sweep."""
    raw=path.read_bytes();data=json.loads(raw)
    assert set(data)=={"schema","alpha","a","V","M","states","delta_upper"}
    assert data['schema']=='continuous-entropy-mass-dual-v1'
    alpha,a,V,M=(F(data[k]) for k in ('alpha','a','V','M'))
    assert 0<alpha<1 and 0<a<1<V<=M
    terms=[];mass=F(0)
    for state in data['states']:
        assert set(state)=={'s','r','D_weight'}
        s,r,w=(F(state[k]) for k in ('s','r','D_weight'))
        assert a<=s<=M and a<=r<=V and w>0
        D=(s-1)**2+(r-1)**2
        assert D>0,'Equilibrium must be excluded before dividing by W.'
        terms.append((s,r,w/D));mass+=w
    assert mass==1
    upper=F(data['delta_upper'])
    C=sum((w*(s*(s-1)*(r-1)-alpha*(r*r-1)*(s-r)/2)
           for s,r,w in terms),F(0))
    assert C<=upper
    maximum,location=C,('c',None)
    counts={}
    for kind,first,last,index in [('A',a,M,0),('B',a,V,1)]:
        nodes=sorted({first,F(1),last,*(row[index] for row in terms)})
        for lo,hi in zip(nodes,nodes[1:]):
            middle=(lo+hi)/2;constant=slope=F(0)
            for s,r,w in terms:
                v=s if kind=='A' else r
                if min(v,F(1))<middle<max(v,F(1)):
                    if kind=='A':
                        constant+=w*sign(s-1)*s*(s-1)
                        slope-=w*sign(s-1)*alpha*(s-r)
                    else:constant-=w*(s-r)*sign(r-1)
            for point,side in ((lo,'right'),(hi,'left')):
                value=constant+slope*point
                assert value<=upper,(kind,str(point),side)
                if value>maximum:maximum,location=value,(kind,(str(point),side))
        counts[kind]=len(nodes)-1
    return {'reviewer':'Codex AI subagent; direct midpoint active-set Fraction scan independent of root event sweep',
            'status':'exact global-mass-normalized fixed-rectangle upper bound independently passed',
            'artifact_SHA256':hashlib.sha256(raw).hexdigest(),'alpha':str(alpha),
            'rectangle':{k:data[k] for k in ('a','V','M')},'terms':len(terms),
            'dual_W_mass':str(mass),'all_states_have_positive_W':True,
            'all_affine_and_step_one_sided_limits_checked':True,
            'density_intervals':counts['A'],'signal_intervals':counts['B'],
            'potential_kernel_checked':True,'largest_kernel':location,
            'largest_kernel_decimal_diagnostic':float(maximum),
            'delta_upper':str(upper),'delta_upper_decimal_diagnostic':float(upper),
            'strict_positive_margin_excluded':upper<=0,
            'rounding_gap_nonnegative':upper-maximum>=0,
            'rounding_gap_less_than_1e_minus_15':upper-maximum<F(1,10**15),
            'normalization':'integral curvature + integral modified multiplier derivative + c = 1',
            'scope':'Universal upper bound for this fixed rectangle; no alpha-endpoint or PDE-instability claim',
            'external_PDE_review':'pending'}


def selftest():
    """Check each kernel on separate curvature/multiplier point masses.

    Point masses away from evaluation nodes avoid subgradient conventions.  A
    positive combination then gives the general integral representation.
    """
    alpha, c = F(7, 8), F(2, 5)
    cases = [(F(s), F(r)) for s in ("1/2", "3/4", "1", "5/4", "3")
             for r in ("1/2", "7/8", "1", "9/8")]
    total = 0
    for s, r in cases:
        for atom in (F(5, 8), F(15, 16), F(17, 16), F(3, 2)):
            if atom == s or atom == r:
                continue
            hp = (F(s > atom) if atom > 1 else -F(s < atom))
            h = (max(F(0), s-atom) if atom > 1 else max(F(0), atom-s))
            H, R = s*hp-h, s*(s-1)*hp
            active = min(s, F(1)) < atom < max(s, F(1))
            A = sign(s-1)*(s*(s-1)-alpha*atom*(s-r)) if active else F(0)
            assert R-alpha*H*(s-r) == A
            gm = sign(r-1)*F(min(r, F(1)) < atom < max(r, F(1)))
            B = -(s-r)*sign(r-1) if min(r, F(1)) < atom < max(r, F(1)) else F(0)
            assert -gm*(s-r) == B
            C = s*(s-1)*(r-1)-alpha*(r*r-1)*(s-r)/2
            G = c*alpha*(r*r-1)/2
            assert -G*(s-r)+c*s*(s-1)*(r-1) == c*C
            total += 1
    return total


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("artifact", type=Path, nargs="?")
    p.add_argument("--output", type=Path)
    p.add_argument("--mass-upper",action='store_true')
    args = p.parse_args()
    print("Independent kernel identities:", selftest(), "exact cases passed")
    if args.artifact:
        result = verify_mass_upper(args.artifact) if args.mass_upper else verify(args.artifact)
        if args.output:
            args.output.write_text(json.dumps(result, indent=2)+"\n")
        print(result["status"])


if __name__ == "__main__":
    main()
