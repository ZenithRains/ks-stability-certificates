#!/usr/bin/env python3
"""Independent rational jet and step-profile checks; Python standard library."""
from fractions import Fraction as F
import argparse
import hashlib
import json
from pathlib import Path


class P:
    def __init__(self, value=0):
        self.c = value if isinstance(value, dict) else ({(): F(value)} if value else {})

    @staticmethod
    def var(name):
        return P({((name, 1),): F(1)})

    def __add__(self, other):
        other = other if isinstance(other, P) else P(other)
        result = self.c.copy()
        for m, c in other.c.items():
            result[m] = result.get(m, F(0)) + c
        return P({m: c for m, c in result.items() if c})

    __radd__ = __add__

    def __neg__(self):
        return P({m: -c for m, c in self.c.items()})

    def __sub__(self, other):
        return self + (-other if isinstance(other, P) else -P(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = other if isinstance(other, P) else P(other)
        result = {}
        for ma, ca in self.c.items():
            for mb, cb in other.c.items():
                powers = dict(ma)
                for name, exponent in mb:
                    powers[name] = powers.get(name, 0) + exponent
                m = tuple(sorted((k, n) for k, n in powers.items() if n))
                result[m] = result.get(m, F(0)) + ca * cb
        return P({m: c for m, c in result.items() if c})

    __rmul__ = __mul__

    def __pow__(self, exponent):
        if exponent < 0:
            assert len(self.c) == 1
            m, c = next(iter(self.c.items()))
            return P({tuple((k, n * exponent) for k, n in m): c ** exponent})
        result = P(1)
        for _ in range(exponent):
            result = result * self
        return result

    def derivative(self, rules):
        result = P()
        for m, c in self.c.items():
            for name, exponent in m:
                if name not in rules:
                    continue
                powers = dict(m)
                powers[name] -= 1
                powers = tuple(sorted((k, n) for k, n in powers.items() if n))
                result += P({powers: c * exponent}) * rules[name]
        return result


def equal(a, b, label, checks):
    residual = a - b
    assert not residual.c, (label, residual.c)
    checks.append(label)


def joint_checks():
    checks = []
    names = "u v z z1 z2 p W Wu Wv Wuu Wuv Wvv alpha eps R".split()
    u, v, z, z1, z2, p, W, Wu, Wv, Wuu, Wuv, Wvv, alpha, eps, R = map(P.var, names)
    rules = {
        "u": u*z, "v": p, "p": v-u, "z": z1, "z1": z2,
        "W": Wu*u*z + Wv*p,
        "Wu": Wuu*u*z + Wuv*p,
        "Wv": Wuv*u*z + Wvv*p,
    }
    f = 1-(1-alpha)*u-alpha*v
    density_dt = eps*u*(z1+z*z)-alpha*u*p*z+u*f
    signal_dt = eps*(v-u)+R
    log_gradient_dt = eps*(z2+2*z*z1)-alpha*p*z1+((2*alpha-1)*u-alpha*v)*z-alpha*p
    direct = F(1,2)*(Wu*density_dt+Wv*signal_dt)*z*z+W*z*log_gradient_dt
    reduced_diffusion = (
        -W*z1*z1 + F(1,6)*u*u*Wuu*z**4
        + F(2,3)*(u*Wuv-Wv)*p*z**3
        + F(1,2)*(Wvv*p*p+Wv*(v-u))*z*z
    )
    reduced = eps*reduced_diffusion-alpha*W*z*p + F(1,2)*(
        u*Wu*f+Wv*(signal_dt+alpha*p*p)+W*((3*alpha-2)*u-alpha*v)
    )*z*z
    total_derivative = eps*(W*z*z1+F(1,3)*(2*W-F(1,2)*u*Wu)*z**3-F(1,2)*Wv*p*z*z)-F(1,2)*alpha*W*p*z*z
    equal(direct-reduced, total_derivative.derivative(rules), "full_joint_weight_identity_modulo_spatial_derivative", checks)

    h = P.var("h")
    v_balance = (1-(1-alpha)*h)*alpha**-1
    equal((3*alpha-2)*h-alpha*v_balance, (2*alpha-1)*h-1, "reaction_balance_coefficient", checks)
    equal((3*alpha-2)*2-alpha*(2-alpha**-1), 4*alpha-3, "joint_zero_velocity_coefficient_at_density_two", checks)

    E, L = P.var("E"), P.var("L")
    b = 2-E*alpha**-1
    sinh = F(1,2)*(E-E**-1)
    signal_at_center = 2-alpha**-1
    second_moment = 4*(1-E**-1)+b*b*E**-1
    # Direct split integral: int_0^infty exp(-x) u(x) v_x(x) dx.
    taxis_integral = -L*alpha**-1+F(1,2)*(1-E**-2)*alpha**-1-F(1,2)*b*E*alpha**-1*sinh*E**-2
    direct_signal_velocity = signal_at_center-second_moment-alpha*taxis_integral
    claimed = L-2+(3-F(1,2)*sinh)*alpha**-1-E*alpha**-2
    equal(direct_signal_velocity, claimed, "step_profile_velocity_from_split_kernel_integral", checks)

    alpha0 = F(9,10)
    quadratic = lambda a: -F(7,4)*a*a+F(23,8)*a-F(5,4)
    assert quadratic(alpha0) == -F(2,25)
    assert -F(7,2)*alpha0+F(23,8) < 0
    assert F(5,4)+F(1,32)/(1-F(1,12)) == F(113,88) < F(9,7)
    assert 2-F(9,7)/alpha0 == F(4,7) > F(53,100)
    assert 4*alpha0-3 == F(3,5)
    assert 2+F(1,100) < F(9,4)
    checks.extend(["strict_sign_at_L_one_quarter", "geometric_exponential_upper_bound", "fixed_box_and_positive_production_bounds"])
    return checks


def material_checks():
    checks = []
    alpha, U, V, Q, z, p = map(P.var, "alpha U V Q z p".split())
    f = 1-(1-alpha)*U-alpha*V
    jacobian_log_derivative = alpha*(V-U)
    eulerian_material_gradient_derivative = ((2*alpha-1)*U-alpha*V)*z-alpha*p
    Y_derivative = jacobian_log_derivative*Q*z+Q*eulerian_material_gradient_derivative
    equal(Y_derivative, -(1-alpha)*U*Q*z-alpha*Q*p, "material_log_gradient_damping", checks)
    equal(f+jacobian_log_derivative, 1-U, "log_density_plus_log_jacobian_balance", checks)
    equal(-f-(U-1), jacobian_log_derivative, "logarithmic_derivative_of_jacobian_representation", checks)
    eps, curvature = P.var("eps"), P.var("curvature")
    equal(-(eps*curvature+f)+(1-U+eps*curvature), jacobian_log_derivative,
          "finite_diffusion_jacobian_curvature_correction", checks)
    q, qx, qxx, z1, z2 = map(P.var, "q qx qxx z1 z2".split())
    rules = {"q": qx, "qx": qxx, "z": z1, "z1": z2}
    direct = q*z*(z2+2*z*z1)
    reduced = -q*z1*z1+F(1,2)*qxx*z*z-F(2,3)*qx*z**3
    flux = q*z*z1-F(1,2)*qx*z*z+F(2,3)*q*z**3
    equal(direct-reduced, flux.derivative(rules), "finite_diffusion_history_weight_energy_identity", checks)
    return checks


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--joint-only", action="store_true")
    parser.add_argument("--material-only", action="store_true")
    script_dir = Path(__file__).resolve().parent
    default_source_dir = script_dir if (script_dir/"joint-gradient-weight-obstruction.md").exists() or (script_dir/"material-coordinate-damping.md").exists() else script_dir.parent/"corrector"
    parser.add_argument("--source-dir", type=Path, default=default_source_dir)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    assert not (args.joint_only and args.material_only)
    groups = {}
    sources = []
    if not args.material_only:
        groups["joint"] = joint_checks()
        sources.append("joint-gradient-weight-obstruction.md")
    if not args.joint_only:
        groups["material"] = material_checks()
        sources.append("material-coordinate-damping.md")
    receipt = {
        "status": "passed", "arithmetic": "exact rational Laurent polynomials and formal differential jets",
        "checks": groups,
        "sources": {name: hashlib.sha256((args.source_dir/name).read_bytes()).hexdigest() for name in sources},
        "scope": "Finite algebra only. Smooth-background realization, PDE transfer, and integrability are reviewed separately."
    }
    rendered = json.dumps(receipt, indent=2)+"\n"
    if args.output:
        args.output.write_text(rendered)
    print(rendered)


if __name__ == "__main__":
    main()
