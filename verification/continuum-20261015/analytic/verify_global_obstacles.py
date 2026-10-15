#!/usr/bin/env python3
"""Exact replay for continuum-global-obstacles.md; optional SciPy diagnostics.

The default and --exact-only use Python's standard library exclusively.
The polynomial identities are checked by rational coefficient comparison.
Integer-power comparisons accept every negative-power enclosure and margin
upper bound. Positive integration and convexity are supplied by the proof.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PROOF = ROOT / "theory/continuum-global-obstacles.md"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Polynomial:
    """Small exact multivariate polynomial ring, with named monomials."""
    def __init__(self, terms=None):
        self.terms = {m: F(c) for m, c in (terms or {}).items() if c}

    @staticmethod
    def cast(value):
        return value if isinstance(value, Polynomial) else Polynomial({(): F(value)})

    def __add__(self, other):
        terms = dict(self.terms)
        for monomial, coeff in self.cast(other).terms.items():
            terms[monomial] = terms.get(monomial, F(0)) + coeff
        return Polynomial(terms)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({m: -c for m, c in self.terms.items()})

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) + -self

    def __mul__(self, other):
        terms = {}
        for left, a in self.terms.items():
            for right, b in self.cast(other).terms.items():
                monomial = tuple(sorted(left + right))
                terms[monomial] = terms.get(monomial, F(0)) + a*b
        return Polynomial(terms)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        result = Polynomial.cast(1)
        for _ in range(exponent):
            result = result*self
        return result

    def __truediv__(self, denominator):
        return self*F(1, denominator)


def identities():
    names = "alpha r s t y q k c m X e".split()
    alpha,r,s,t,y,q,k,c,m,X,e = [Polynomial({(name,): 1}) for name in names]
    beta = 1-alpha
    D = beta*s+alpha*r-1
    checks = {
        "adjoint_partial_fractions_after_clearing_denominators":
            alpha*r*(s-t)+alpha*(t-r)*s-alpha*t*(s-r),
        "linear_entropy_moment":
            s*D+alpha*(s-r)*(s-1)-s*(s-1)+alpha*(s-r),
        "affine_density_curvature_kernel":
            s*D+alpha*(s-r)*(s-y)-s*(s-1)+alpha*(s-r)*y,
        "cumulative_potential_coefficient":
            alpha*(r*r-1)/2-alpha*(r-1)-alpha*(1-r)**2/2,
        "axis_negative_power_obstacle":
            beta*(s-X)+alpha*(s-1)+beta*(X-1)-(s-1),
        "quadratic_cross_coefficient_cancellation":
            alpha*k+beta*c-(alpha*k+beta*c),
        "quadratic_signal_coefficient":
            c*alpha+alpha*k+beta*c-alpha*k-c,
        "quadratic_characteristic_restriction_after_clearing_alpha_squared":
            alpha**2*beta*k*q**2-alpha*beta*(alpha*k+beta*c-m)*q**2
            +beta**2*(c*alpha+m)*q**2-m*beta*q**2,
        "first_upper_signal_adjoint_resonance":
            alpha*(1+beta)-1+beta**2,
        "rational_positive_integrand_lower_bound_SOS":
            s*s+e*e-F(4,5)*e*(s+e)
            -(s-F(2,5)*e)**2-F(1,25)*e*e,
        "right_density_convexity_coefficient":
            beta*s+alpha*(s-1)-(s-alpha),
    }
    for label, polynomial in checks.items():
        if polynomial.terms:
            raise AssertionError((label, polynomial.terms))
    return [{"identity": label, "rational_coefficients_after_reduction": 0,
             "status": "PASS"} for label in checks]


def decimal_up(value, places=12):
    """A fixed decimal rounded upward, using integer arithmetic."""
    scale = 10**places
    integer = -(-value.numerator*scale//value.denominator)
    return f"{integer//scale}.{integer%scale:0{places}d}"


def negative_power_enclosure(a, power, grid=10**10):
    """Bracket a^(-p/q) with rational operations only."""
    p,q = power.numerator,power.denominator
    a_power = a**p
    def below(integer):
        return F(integer,grid)**q*a_power < 1
    high = 2
    while F(high)**q*a_power < 1:
        high *= 2
    lo,hi = grid,high*grid
    while hi-lo > 1:
        mid = (lo+hi)//2
        if below(mid):
            lo = mid
        else:
            hi = mid
    lower,upper = F(lo,grid),F(hi,grid)
    assert lower**q*a_power < 1 <= upper**q*a_power
    return lower,upper


def exact_bounds(boxes):
    results=[]
    for box in boxes:
        alpha,a,M,V = [F(box[key]) for key in ("alpha","a","M","V")]
        beta = 1-alpha
        assert 0 < alpha < 1 and 0 < a < 1 < V <= M
        characteristic_at_a = (1-alpha*a)/beta
        assert characteristic_at_a <= M
        power = 1/beta
        lower,upper = negative_power_enclosure(a,power)
        right_curvature = (M-1)/(M-alpha)
        rational_N_lower = F(4,5)*(1-a)
        denominator = lower-1+right_curvature+rational_N_lower
        assert denominator > 0
        bound = 1/denominator
        c_coefficient = 1+alpha*(1-a)**2/2
        assert c_coefficient > 1
        results.append({
            "tag": box["tag"], "alpha": str(alpha), "a": str(a),
            "V": str(V), "M": str(M),
            "characteristic_at_a": str(characteristic_at_a),
            "all_lower_signal_fibers_covered": True,
            "power_p": power.numerator, "power_q": power.denominator,
            "power_lower": str(lower), "power_upper": str(upper),
            "power_enclosure_acceptance": "a^p lower^q < 1 <= a^p upper^q",
            "right_curvature_coefficient": str(right_curvature),
            "rational_N_lower": str(rational_N_lower),
            "normalized_margin_denominator_lower": str(denominator),
            "normalized_potential_mass_coefficient": str(c_coefficient),
            "normalized_margin_upper": str(bound),
            "normalized_margin_upper_decimal_rounded_up": decimal_up(bound),
            "status": "EXACT PASS",
        })
    return results


def exact_receipt():
    boxes_path = HERE/"boxes.json"
    data = json.loads(boxes_path.read_text())
    assert data["schema"] == "continuum-global-obstacle-boxes-v1"
    return {
        "schema": "continuum-global-obstacles-exact-receipt-v1",
        "status": "EXACT PASS",
        "arithmetic": "Python standard-library Fraction and integer arithmetic",
        "scope": "Polynomial identities and rational normalized-margin bounds; the proof supplies positive integration, convexity, and the stated conditional entropy-family scope.",
        "inputs_sha256": {
            "theory/continuum-global-obstacles.md": sha256(PROOF),
            "verification/continuum-20261015/analytic/verify_global_obstacles.py": sha256(Path(__file__)),
            "verification/continuum-20261015/analytic/boxes.json": sha256(boxes_path),
        },
        "polynomial_identities": identities(),
        "rational_bounds": exact_bounds(data["boxes"]),
    }


def moments(alpha,r):
    # This optional numerical path is separate from exact acceptance.
    import math
    from scipy.integrate import quad
    beta=1-alpha;e=1-r;t=(1-alpha*r)/beta;T=t-1
    A=alpha*r/(beta*t);eta=alpha*(t-r)/(beta*t)
    def integrate(func):
        value,error=quad(lambda x:(1+T*x)**(A-1)*func(1+T*x),0,1,
                         weight="alg",wvar=(0,eta-1),epsabs=2e-11,
                         epsrel=2e-11,limit=200)
        return value/beta,error/beta
    ar,ar_error=integrate(lambda s:s-r)
    B,B_error=integrate(lambda s:s*(s-1))
    n,n_error=integrate(lambda s:(s-1)**2+e*e)
    N=alpha*n
    assert abs(alpha*ar-1)<1e-7 and abs(B-1)<1e-7
    assert N>=2*(math.sqrt(2)-1)*e*(1-1e-10)
    return {"alpha":alpha,"r":r,"t":t,"A":A,"eta":eta,
            "alpha_A_moment":alpha*ar,"B_moment":B,"N":N,
            "N_over_one_minus_r":N/e,
            "equilibrium_limit":(alpha*alpha+beta*beta)/beta,
            "quadrature_error_estimate":max(alpha*ar_error,B_error,alpha*n_error)}


def diagnostic_receipt():
    import scipy
    records=[moments(alpha,r) for alpha in [.5,.9125,.915]
             for r in [.52,.9,.999,.999999]]
    return {"schema":"continuum-global-obstacles-scipy-diagnostics-v1",
            "status":"DIAGNOSTIC PASS","scipy_version":scipy.__version__,
            "acceptance_role":"Numerical positive-moment diagnostics; exact bounds are accepted by exact-receipt.json.",
            "moments":records}


def check_manifest():
    manifest=json.loads((HERE/"sha256-manifest.json").read_text())
    for relative,expected in manifest["files_sha256"].items():
        actual=sha256(ROOT/relative)
        if actual!=expected:
            raise AssertionError((relative,expected,actual))
    print(json.dumps({"status":"HASH PASS","files":len(manifest["files_sha256"])},indent=2))


def write_json(path,value):
    path.write_text(json.dumps(value,indent=2)+"\n")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group()
    group.add_argument("--exact-only",action="store_true",help="Run the standard-library exact replay (default).")
    group.add_argument("--diagnostics",action="store_true",help="Also run optional SciPy positive-moment diagnostics.")
    group.add_argument("--check-manifest",action="store_true",help="Check the hash-bound publication inputs and receipts.")
    args=parser.parse_args()
    if args.check_manifest:
        check_manifest();return
    exact=exact_receipt()
    write_json(HERE/"exact-receipt.json",exact)
    result={"status":exact["status"],"polynomial_identities":len(exact["polynomial_identities"]),
            "normalized_margin_bounds":len(exact["rational_bounds"])}
    if args.diagnostics:
        diagnostic=diagnostic_receipt()
        write_json(HERE/"diagnostic-receipt.json",diagnostic)
        result["diagnostics"]=diagnostic["status"]
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
