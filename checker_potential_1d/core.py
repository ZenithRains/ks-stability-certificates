"""One-dimensional signal square and exact positive-potential entropy recipe."""

import hashlib
from pathlib import Path

import sympy as sp

from checker import require
from checker.bernstein import certify
from checker.inputs import load_json
from . import CONTRACT_ID
from .inputs import parameters, validate_archive


def _identity(expression, name):
    require(sp.simplify(expression) == 0, f"{name}: identity failed")


def square_and_comparison(exact):
    alpha, a, V, M, S, P = (exact[key] for key in
        ("alpha", "a", "V", "M", "square_S", "square_P"))
    c1 = 2-alpha/2-(S*S+S-2*P)
    c0 = alpha/2-(P*P+(1+S)*P)
    K = 1-alpha/2+P*(1+S)
    require(c1 >= 0 and c0 >= 0, "one-dimensional square: remainder coefficients must be nonnegative")
    require(alpha < K < 1, "one-dimensional square: expected alpha < K < 1")
    # A=B(u²), C=B(v²), T=B(uv), D=B(v'²), E=B(v''²),
    # F=B(vv''), LV=v(x)², LD=v'(x)².
    A,C,T,D,E,F,LV,LD = sp.symbols("A C T D E F LV LD")
    original = (1-alpha)*A+alpha*(LV+C+LD)/2+3*alpha*D/2+alpha*E
    reduced = (1-alpha/2)*LV+alpha*LD/2+E+(2-alpha/2)*D+alpha*C/2
    _identity((original-reduced).subs(A,C-2*F+E).subs(F,(C-LV)/2-D),
              "one-dimensional Q reduction")
    # The half-line integration identity reconstructs B(T_x²):
    square_integral = E+(S*S+S-2*P)*D+(P*P+(1+S)*P)*C-S*LD-P*(1+S)*LV
    _identity(reduced-(K*LV+(S+alpha/2)*LD+square_integral+c1*D+c0*C),
              "one-dimensional global square")
    theta = sp.symbols("theta")
    def affine_Q(coefficient):
        return (1-coefficient)*A+coefficient*(LV+C+LD)/2+3*coefficient*D/2+coefficient*E
    _identity(affine_Q(theta*alpha)-theta*affine_Q(alpha)-(1-theta)*A,
              "smaller-alpha square scaling")
    denominator = 1-(1-alpha)*a
    require(denominator > 0, "comparison: lower-density denominator must be positive")
    signal_margin = K-1/V
    lower_margin = K-alpha/denominator
    upper_margin = M-(1-alpha*a)/(1-alpha)
    require(signal_margin > 0 and lower_margin > 0,
            "comparison: signal/lower-density strict margin failed")
    require(upper_margin > 0, "comparison: upper-density strict margin failed")
    require(1-a > 0 and K < 1, "comparison: smaller-alpha monotonicity signs failed")
    return {
        "square_S": str(S), "square_P": str(P), "kappa": str(K),
        "gradient_remainder": str(c1), "signal_remainder": str(c0),
        "kappa_minus_alpha": str(K-alpha),
        "signal_comparison_margin": str(signal_margin),
        "lower_density_comparison_margin": str(lower_margin),
        "upper_density_margin": str(upper_margin),
        "square_identity": "passed", "smaller_alpha_square_identity": "passed",
    }


def verify_data(data, *, progress=None):
    """Rebuild and check a coefficient object; return generated covers."""
    nums = parameters(data)
    exact = {key: sp.Rational(value.numerator, value.denominator) for key, value in nums.items()}
    alpha, a, V, M, delta = (exact[key] for key in ("alpha", "a", "V", "M", "delta"))
    comparisons = square_and_comparison(exact)
    potential = exact["nonlocal_c"]
    q, z, x, y = sp.symbols("q z x y")
    denominator = data["denominator"]

    def legendre(values, argument):
        return sp.expand(sum(sp.Rational(value, denominator) * sp.legendre(j, argument)
                             for j, value in enumerate(values)))

    hm = sp.expand(q * q * legendre(data["lo"], -2 * q / (1 - a) - 1))
    hp = sp.expand(q * q * legendre(data["hi"], 2 * q / (M - 1) - 1))
    G = sp.expand(z * legendre(data["G"], 2 * (1 + z - a) / (V - a) - 1))
    for name, h in (("low", hm), ("high", hp)):
        require(h.subs(q, 0) == 0 and sp.diff(h, q).subs(q, 0) == 0,
                f"normalization {name}: h(1)=h'(1)=0 failed")
        require(sp.diff(h, q, 2).subs(q, 0) == 1,
                f"normalization {name}: h''(1)=1 failed")
    require(G.subs(z, 0) == 0, "normalization: G(1)=0 failed")

    checks = []

    def check(expression, name):
        result = certify(expression, x, y, name)
        checks.append(result)
        if progress:
            progress(result)

    sides = (("low", hm, 1 - a, -1), ("high", hp, M - 1, 1))
    for name, h, Q, sign in sides:
        check(sp.diff(h, q, 2).subs(q, sign * Q * x) - exact["h_convexity"], "convex_" + name)
    check((sp.diff(G,z)-potential*alpha*(1+z)).subs(z, a - 1 + (V-a)*x)
          - exact["G_derivative"], "G_potential_gradient")
    theta = sp.symbols("theta")
    for name, h, Q, sign in sides:
        H, R = (1 + q) * sp.diff(h, q) - h, (1 + q) * q * sp.diff(h, q)
        joint = R-(alpha*H+G)*(q-z)+potential*(1+q)*q*z
        scaled_joint = R-(theta*alpha*H+theta*G)*(q-z)+theta*potential*(1+q)*q*z
        _identity(scaled_joint-((1-theta)*R+theta*joint),
                  "smaller-alpha potential entropy scaling "+name)
        _identity(theta*sp.diff(G,z)-theta**2*potential*alpha*(1+z)
                  -(theta*(sp.diff(G,z)-potential*alpha*(1+z))
                    +theta*(1-theta)*potential*alpha*(1+z)),
                  "smaller-alpha gradient compensation "+name)
        # h'(1)=0, strict convexity, and 1+q>=a>0 imply R>=0;
        # hence this exact identity preserves theta*delta for 0<theta<=1.
        polynomial = sp.Poly(sp.expand(joint
                                       - delta * (q * q + z * z)), q, z, domain=sp.QQ)
        require(all(i + j >= 2 for (i, j), value in polynomial.terms() if value != 0),
                f"joint {name}: equilibrium zero does not have order at least two")
        for signal_name, Z, signal_sign in (("low", 1 - a, -1), ("high", V - 1, 1)):
            for triangle in (0, 1):
                # Divide by rho² only after checking every monomial's order.
                expression = sum(value * (sign * Q) ** i * (signal_sign * Z) ** j
                                 * x ** (i + j - 2) * y ** (j if triangle == 0 else i)
                                 for (i, j), value in polynomial.terms() if value != 0)
                check(expression, f"P_{name}_{signal_name}_triangle{triangle}")
    return {"parameters": data, "checks": checks}, comparisons



def _hash_files(paths, base):
    digest=hashlib.sha256()
    individual={}
    for path in sorted(paths):
        relative=str(path.relative_to(base))
        raw=path.read_bytes()
        digest.update(relative.encode()); digest.update(b"\0"); digest.update(raw)
        individual[relative]=hashlib.sha256(raw).hexdigest()
    return digest.hexdigest(), individual


def verify_directory(directory, *, progress=None):
    directory=Path(directory)
    data, coefficient_hash=load_json(directory/"coefficients.json")
    generated, comparisons=verify_data(data, progress=progress)
    archive_path=directory/"subdivision.json"
    archived={"present":archive_path.is_file(),"used_for_acceptance":False}
    if archive_path.is_file():
        historical,archive_hash=load_json(archive_path)
        validate_archive(historical)
        archived.update({"sha256":archive_hash,"matches_recomputed":historical==generated})
    own_root=Path(__file__).resolve().parents[1]
    own_hash,own_files=_hash_files(Path(__file__).parent.glob("*.py"), own_root)
    import checker
    shared_root=Path(checker.__file__).resolve().parent
    shared_paths=[shared_root/name for name in ("__init__.py","inputs.py","bernstein.py")]
    shared_hash,shared_files=_hash_files(shared_paths,shared_root.parent)
    contract_path=own_root/"docs"/"contract-potential-1d.md"
    checks=generated["checks"]
    return {
        "contract_id":CONTRACT_ID,"status":"algebra-certified","pde_reviewed":False,
        "certificate":directory.name,"alpha_max":data["alpha"],
        "alpha_range":"0 < alpha <= alpha_max","dimension_bound":"1",
        "coefficients_sha256":coefficient_hash,
        "checker_sha256":own_hash,"checker_sources_sha256":own_files,
        "shared_checker_sha256":shared_hash,"shared_sources_sha256":shared_files,
        "contract_sha256":hashlib.sha256(contract_path.read_bytes()).hexdigest(),
        "parameters":data,"comparisons":comparisons,
        "normalization":"passed","smaller_alpha_entropy_identity":"passed",
        "smaller_alpha_gradient_identity":"passed",
        "continuous_domain_checks":len(checks),
        "subrectangles":sum(len(check["leaves"]) for check in checks),
        "maximum_depth":max(leaf["depth"] for check in checks for leaf in check["leaves"]),
        "checks":checks,"archived_subdivision":archived,
    }
