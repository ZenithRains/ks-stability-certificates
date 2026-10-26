#!/usr/bin/env python3
"""Exact finite algebra for two analytically proved gradient identities.

No sampled functions, numerical PDE trajectories, or floating-point signs
are used. Smooth approximation and the high-frequency construction are
analytic arguments in the companion notes, not outputs of this script.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path


class Poly:
    """Sparse Laurent polynomials over Q, with named formal indeterminates."""
    def __init__(self, terms=None):
        if isinstance(terms, Poly):
            self.terms = dict(terms.terms)
        elif isinstance(terms, dict):
            self.terms = {m: F(c) for m, c in terms.items() if c}
        else:
            self.terms = {(): F(terms)} if terms else {}

    @staticmethod
    def var(name):
        return Poly({((name, 1),): F(1)})

    def __add__(self, other):
        other = Poly(other)
        terms = dict(self.terms)
        for m, c in other.terms.items():
            terms[m] = terms.get(m, F(0)) + c
        return Poly(terms)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.terms.items()})

    def __sub__(self, other):
        return self + -Poly(other)

    def __rsub__(self, other):
        return Poly(other) + -self

    def __mul__(self, other):
        other = Poly(other)
        terms = {}
        for m, c in self.terms.items():
            for n, d in other.terms.items():
                powers = dict(m)
                for name, p in n:
                    powers[name] = powers.get(name, 0) + p
                key = tuple(sorted((name, p) for name, p in powers.items() if p))
                terms[key] = terms.get(key, F(0)) + c * d
        return Poly(terms)

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        return self * (F(1) / F(scalar))

    def __pow__(self, exponent):
        if exponent < 0:
            assert len(self.terms) == 1
            (m, c), = self.terms.items()
            return Poly({tuple((name, p * exponent) for name, p in m): c ** exponent})
        out = Poly(1)
        for _ in range(exponent):
            out = out * self
        return out

    def diff(self, name):
        terms = {}
        for m, c in self.terms.items():
            powers = dict(m)
            p = powers.get(name, 0)
            if p:
                powers[name] = p - 1
                key = tuple(sorted((n, q) for n, q in powers.items() if q))
                terms[key] = terms.get(key, F(0)) + c * p
        return Poly(terms)


def variables(names):
    return [Poly.var(name) for name in names.split()]


def check_equal(name, left, right, checks):
    residue = left - right
    assert not residue.terms, (name, residue.terms)
    checks.append({"name": name, "status": "exact_identity", "residual_terms": 0})


def check_sign(name, value, op, checks):
    assert (value > 0 if op == ">" else value >= 0), (name, value)
    checks.append({"name": name, "status": "exact_rational_sign", "value": str(value), "relation": op + " 0"})


def joint_checks():
    checks = []
    # E is exp(L). Its reciprocal is represented exactly as a Laurent power.
    a, E, L = variables("alpha E L")
    t = E ** -1
    c = a ** -1
    d = E * c
    b = 2 - d
    r = 2 - c
    sinh = (E - t) / 2
    int_cosh = L / 2 + (1 - t*t) / 4
    int_cosh2 = (E - 1 + 2*(1-t) + (1-t**3)/3) / 4
    bu2 = b*b + (4-b*b)*(1-t)
    buv = 2*(2*(1-t)-c*int_cosh) + b*(b*t+d*sinh*t*t/2)
    bv2 = 4*(1-t)-4*c*int_cosh+c*c*int_cosh2 + b*b*t+b*d*sinh*t*t+d*d*sinh*sinh*t**3/3
    signal_velocity = r - bu2 + a*buv/2 - 3*a*bv2/4 + a*r*r/4
    claimed = L-2 + (3-sinh/2)*c-E*c*c
    check_equal("rectangle signal velocity formula", signal_velocity, claimed, checks)
    check_equal("zero-width limit equals r(1-r)", -2+3*c-c*c, r*(1-r), checks)
    # Strict inequalities for e^(1/4) and sinh(1/4) follow from their
    # positive Taylor tails; the remaining acceptance is rational.
    aa = F(9, 10)
    quadratic = -F(7, 4)*aa*aa + F(23, 8)*aa - F(5, 4)
    assert quadratic == -F(2, 25)
    checks.append({"name": "negative endpoint quadratic", "status": "exact_value", "value": str(quadratic)})
    check_sign("endpoint quadratic decreasing for alpha>=9/10", F(7,2)*aa-F(23,8), ">", checks)
    exponential_upper = 1+F(1,4)+(F(1,4)**2/2)/(1-F(1,12))
    assert exponential_upper == F(113,88)
    check_sign("Taylor bound below 9/7", F(9,7)-exponential_upper, ">", checks)
    assert 2-F(9,7)/F(9,10) == F(4,7)
    check_sign("background floor exceeds fixed-box floor", F(4,7)-F(53,100), ">", checks)
    check_sign("gradient coefficient positive on alpha interval", 4*F(9,10)-3, ">", checks)
    check_sign("amplitude leaves density upper box", F(9,4)-(2+F(1,100)), ">", checks)

    # Formal second-order jet of the arbitrary C^2 joint weight.
    u,z,zx,zxx,vx,vxx,w,wu,wv,wuu,wuv,wvv = variables("u z zx zxx vx vxx w wu wv wuu wuv wvv")
    dx = {"u":u*z, "z":zx, "zx":zxx, "vx":vxx,
          "w":wu*u*z+wv*vx, "wu":wuu*u*z+wuv*vx,
          "wv":wuv*u*z+wvv*vx}
    flux = w*z*zx+(2*w-u*wu/2)*z**3/3-wv*vx*z*z/2
    derivative = sum((flux.diff(name)*value for name,value in dx.items()), Poly(0))
    raw = w*z*zxx+2*w*z*z*zx+u*wu*z*z*zx/2+u*wu*z**4/2
    final = -w*zx*zx+u*u*wuu*z**4/6 + F(2,3)*(u*wuv-wv)*vx*z**3+(wvv*vx*vx+wv*vxx)*z*z/2
    check_equal("joint-weight diffusion identity modulo explicit derivative", raw, final+derivative, checks)

    v, vt, alpha = variables("v vt alpha")
    f=1-(1-alpha)*u-alpha*v
    raw_transport = (wu*(-alpha*u*vx*z+u*f)+wv*vt)*z*z/2 + alpha*((wu*u*z+wv*vx)*vx+w*(v-u))*z*z/2 + w*((2*alpha-1)*u-alpha*v)*z*z
    desired = (u*wu*f+wv*(vt+alpha*vx*vx)+w*((3*alpha-2)*u-alpha*v))*z*z/2
    check_equal("joint-weight transport and material-signal coefficient", raw_transport, desired, checks)
    check_equal("shared stationary coefficient", ((3*a-2)*2-a*(2-a**-1)), 4*a-3, checks)
    return checks


def material_checks():
    checks=[]
    a,u,v,z,q,eps,curv = variables("alpha u v z q epsilon curvature")
    f=1-(1-a)*u-a*v
    check_equal("material density times Jacobian source", f+a*(v-u), 1-u, checks)
    check_equal("finite-diffusion density times Jacobian source", eps*curv+f+a*(v-u), eps*curv+1-u, checks)
    euler_gradient=(2*a-1)*u-a*v
    check_equal("gradient material damping", euler_gradient+a*(v-u), -(1-a)*u, checks)
    check_equal("gradient energy material damping", ((3*a-2)*u-a*v)+a*(v-u), -2*(1-a)*u, checks)
    # Verify the full diffusion part modulo the displayed boundary flux.
    qx,qxx,zx,zxx=variables("qx qxx zx zxx")
    raw=q*z*zxx+2*q*z*z*zx
    target=-q*zx*zx+qxx*z*z/2-F(2,3)*qx*z**3
    flux=q*z*zx-qx*z*z/2+F(2,3)*q*z**3
    chain={"q":qx,"qx":qxx,"z":zx,"zx":zxx}
    derivative=sum((flux.diff(name)*value for name,value in chain.items()),Poly(0))
    check_equal("finite-diffusion material energy modulo explicit derivative",raw,target+derivative,checks)
    return checks


def main():
    parser=ArgumentParser()
    group=parser.add_mutually_exclusive_group()
    group.add_argument("--joint-only",action="store_true")
    group.add_argument("--material-only",action="store_true")
    args=parser.parse_args()
    root=Path(__file__).resolve().parent
    tasks=[]
    if not args.material_only:
        tasks.append(("joint-weight",joint_checks,"joint-gradient-weight-obstruction.md"))
    if not args.joint_only:
        tasks.append(("material-coordinate",material_checks,"material-coordinate-damping.md"))
    for label,run,source in tasks:
        checks=run()
        receipt={"result":"PASS","scope":"finite exact algebra; smooth approximation and high-frequency limits are proved in the note", "checks":checks,
                 "source_sha256":{source:sha256((root/source).read_bytes()).hexdigest(),Path(__file__).name:sha256(Path(__file__).read_bytes()).hexdigest()}}
        path=root/(label+"-algebra-receipt.json")
        path.write_text(json.dumps(receipt,indent=2)+"\n")
        print(json.dumps({"result":"PASS","target":label,"checks":len(checks),"receipt":path.name}))


if __name__=="__main__":
    main()
