#!/usr/bin/env python3
"""Search rational joint-entropy candidates under ks-joint-entropy-v1.

Requires NumPy and SciPy. The frozen checker decides arithmetic acceptance.
Example from the repository root:
  python search/derivative_legendre.py --track all --alpha 1563/2000 \
      --degree 26 --target 1/1000 --G-repair 1/1000 --output candidate-all
  python -m checker candidate-all

A checkpoint is written only when --checkpoint is supplied. Search summaries
contain solver settings and separator counts; optimizer states stay optional.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import warnings

import numpy as np
from numpy.polynomial import Legendre
from numpy.polynomial.legendre import legdiv
from scipy.optimize import OptimizeWarning, linprog, minimize


CONTRACT = "ks-joint-entropy-v1"


def rational(text):
    try:
        return Fraction(text)
    except (ValueError, ZeroDivisionError) as exc:
        raise argparse.ArgumentTypeError(f"expected a rational number: {text}") from exc


def comparison_rectangle(alpha, eta):
    """Choose strict numerical comparison margins; the checker proves them."""
    alpha, eta = float(alpha), float(eta)
    radicand = (1 + alpha * eta) ** 2 - alpha**2
    if radicand <= 0:
        raise ValueError("comparison radicand must be positive")
    kappa = (1 - alpha * eta + math.sqrt(radicand)) / 2
    lower = (1 - alpha / kappa) / (1 - alpha)
    if lower <= 1e-5:
        raise ValueError("choose an endpoint with a positive comparison lower bound")
    a = Fraction(math.floor((lower - 1e-5) * 10**6), 10**6)
    V = Fraction(math.ceil((1 / kappa + 1e-5) * 10**6), 10**6)
    M = Fraction(math.ceil(((1 - alpha * float(a)) / (1 - alpha) + 1e-5) * 10**6), 10**6)
    return a, V, M


class EntropySearch:
    def __init__(self, *, track, alpha, degree, rectangle, epsilon, target, bound,
                 solver="highs-ipm", checkpoint=None, resume=None):
        self.track, self.alpha_exact = track, alpha
        self.alpha, self.degree = float(alpha), degree
        self.rectangle_exact = rectangle
        self.a, self.V, self.M = map(float, rectangle)
        self.epsilon, self.target, self.bound = float(epsilon), float(target), bound
        self.solver, self.checkpoint = solver, checkpoint
        self.n = degree + 1
        self.rows, self.rhs, self.iterations = [], [], []
        self.last_x = None
        self.density_basis = []
        for length in [self.a - 1, self.M - 1]:
            basis = []
            for j in range(self.n):
                curvature = Legendre.basis(j)
                primitive = curvature.integ()
                double_primitive = primitive.integ()
                h = (length / 2) ** 2 * (
                    double_primitive - double_primitive(-1)
                    - Legendre([1, 1]) * primitive(-1)
                )
                hp = length / 2 * (primitive - primitive(-1))
                A, _ = legdiv(h.coef, (Legendre([1, 1]) ** 2).coef)
                B, _ = legdiv(hp.coef, [1, 1])
                basis.append((Legendre(A) / (length * length / 4),
                              Legendre(B) / (length / 2), curvature))
            self.density_basis.append(basis)
        self.signal_basis = []
        self.signal_equilibrium = 2 * (1 - self.a) / (self.V - self.a) - 1
        for j in range(self.n):
            derivative = Legendre.basis(j)
            primitive = derivative.integ()
            G = (self.V - self.a) / 2 * (
                primitive - primitive(self.signal_equilibrium)
            )
            C, _ = legdiv(G.coef, [-self.signal_equilibrium, 1])
            self.signal_basis.append((Legendre(C) / ((self.V - self.a) / 2), derivative))
        if resume:
            self.load_checkpoint(resume)
        else:
            self.setup()

    def configuration(self):
        return {"contract_id": CONTRACT, "dimension_bound": self.track,
                "alpha": str(self.alpha_exact), "degree": self.degree,
                "a": str(self.rectangle_exact[0]), "V": str(self.rectangle_exact[1]),
                "M": str(self.rectangle_exact[2]), "epsilon": self.epsilon,
                "target": self.target, "coefficient_bound": self.bound}

    def load_checkpoint(self, path):
        with np.load(path, allow_pickle=False) as saved:
            metadata = json.loads(str(saved["configuration"]))
            if metadata != self.configuration():
                raise ValueError("checkpoint configuration must match the requested search")
            self.rows, self.rhs = list(saved["rows"]), list(saved["rhs"])
            self.last_x = np.array(saved["x"])

    def save_checkpoint(self, x):
        if self.checkpoint:
            self.checkpoint.parent.mkdir(parents=True, exist_ok=True)
            np.savez_compressed(self.checkpoint, rows=np.asarray(self.rows),
                                rhs=np.asarray(self.rhs), x=x,
                                configuration=json.dumps(self.configuration(), sort_keys=True))

    def heval(self, q, side):
        q = np.asarray(q)
        length = self.a - 1 if side == 0 else self.M - 1
        t = 2 * q / length - 1
        scales = [q * q, q, np.ones_like(q)]
        return tuple(np.array([basis[i](t) for basis in self.density_basis[side]]).T
                     * scales[i][..., None] for i in range(3))

    def geval(self, z):
        z = np.asarray(z)
        t = 2 * (1 + z - self.a) / (self.V - self.a) - 1
        return tuple(np.array([basis[i](t) for basis in self.signal_basis]).T
                     * (z if i == 0 else np.ones_like(z))[..., None] for i in range(2))

    def add_joint(self, q, z, side):
        q, z = np.asarray(q), np.asarray(z)
        h, hp, _ = self.heval(q, side)
        G, _ = self.geval(z)
        norm = q * q + z * z
        density = (((1 + q) * q - self.alpha * (1 + q) * (q - z))[..., None] * hp
                   + self.alpha * (q - z)[..., None] * h)
        signal = -(q - z)[..., None] * G
        row = np.zeros(q.shape + (3 * self.n + 1,))
        row[..., side * self.n:(side + 1) * self.n] = density / norm[..., None]
        row[..., 2 * self.n:3 * self.n] = signal / norm[..., None]
        row[..., -1] = -1
        self.rows.extend(-np.atleast_2d(row))
        self.rhs.extend(np.zeros(np.size(q)))

    def add_curvature(self, q, side):
        values = self.heval(q, side)[2]
        rows = np.zeros((np.size(q), 3 * self.n + 1))
        rows[:, side * self.n:(side + 1) * self.n] = -np.atleast_2d(values)
        self.rows.extend(rows)
        self.rhs.extend(np.full(np.size(q), -self.epsilon))

    def add_signal_derivative(self, z):
        values = self.geval(z)[1]
        rows = np.zeros((np.size(z), 3 * self.n + 1))
        rows[:, 2 * self.n:3 * self.n] = -np.atleast_2d(values)
        self.rows.extend(rows)
        self.rhs.extend(np.full(np.size(z), -self.epsilon))

    def setup(self):
        for side, length in [(0, self.a - 1), (1, self.M - 1)]:
            self.add_curvature(length * np.linspace(0, 1, 180), side)
            for sign, extent in [(-1, 1 - self.a), (1, self.V - 1)]:
                radial = np.unique(np.r_[1e-6, np.geomspace(1e-4, .1, 12), np.linspace(.1, 1, 40)])
                radial, angle = np.meshgrid(radial, np.linspace(0, 1, 40), indexing="ij")
                radial, angle = radial.ravel(), angle.ravel()
                for triangle in (0, 1):
                    self.add_joint(length * radial * (1 if triangle == 0 else angle),
                                   sign * extent * radial * (angle if triangle == 0 else 1), side)
        self.add_signal_derivative(np.linspace(self.a - 1, self.V - 1, 250))

    @staticmethod
    def critical_points(polynomial):
        roots = polynomial.deriv().roots()
        roots = roots.real[(abs(roots.imag) < 1e-8) & (abs(roots.real) <= 1)]
        return np.r_[-1., 1., roots]

    def separate(self, x):
        cuts, shape_minima, joint_minima = 0, [], []
        for side, length in [(0, self.a - 1), (1, self.M - 1)]:
            polynomial = Legendre(x[side * self.n:(side + 1) * self.n])
            points = self.critical_points(polynomial)
            values = polynomial(points)
            shape_minima.append(float(values.min()))
            for t in points[values < self.epsilon - 1e-8]:
                self.add_curvature(length * (t + 1) / 2, side)
                cuts += 1
        polynomial = Legendre(x[2 * self.n:3 * self.n])
        points = self.critical_points(polynomial)
        values = polynomial(points)
        shape_minima.append(float(values.min()))
        for t in points[values < self.epsilon - 1e-8]:
            self.add_signal_derivative(self.a - 1 + (self.V - self.a) * (t + 1) / 2)
            cuts += 1
        density = [tuple(sum((x[side * self.n + j] * self.density_basis[side][j][i]
                                  for j in range(self.n)), Legendre([0])) for i in [0, 1])
                   for side in [0, 1]]
        signal = sum((x[2 * self.n + j] * self.signal_basis[j][0]
                      for j in range(self.n)), Legendre([0]))
        rmesh = np.unique(np.r_[1e-7, np.geomspace(1e-5, .1, 25), np.linspace(1e-5, 1, 301)])
        gr, gt = np.meshgrid(rmesh, np.linspace(0, 1, 201), indexing="ij")
        gr, gt = gr.ravel(), gt.ravel()
        for side, length in [(0, self.a - 1), (1, self.M - 1)]:
            for sign, extent in [(-1, 1 - self.a), (1, self.V - 1)]:
                for triangle in (0, 1):
                    def coordinates(radial, angle):
                        return (length * radial * (1 if triangle == 0 else angle),
                                sign * extent * radial * (angle if triangle == 0 else 1))

                    def value(radial, angle):
                        q, z = coordinates(radial, angle)
                        t = 2 * q / length - 1
                        tg = 2 * (1 + z - self.a) / (self.V - self.a) - 1
                        h, hp, G = q * q * density[side][0](t), q * density[side][1](t), z * signal(tg)
                        return (((1 + q) * q * hp
                                 - (self.alpha * ((1 + q) * hp - h) + G) * (q - z))
                                / (q * q + z * z) - x[-1])

                    values = value(gr, gt)
                    lowest = int(np.argmin(values))
                    minimum = float(values[lowest])
                    negative = np.flatnonzero(values < -2e-8)
                    if len(negative):
                        chosen = negative[np.linspace(0, len(negative) - 1,
                                                      min(100, len(negative))).astype(int)]
                        self.add_joint(*coordinates(gr[chosen], gt[chosen]), side)
                        cuts += len(chosen)
                    else:
                        optimum = minimize(lambda y: float(value(y[0], y[1])),
                                           [gr[lowest], gt[lowest]], bounds=[(1e-7, 1), (0, 1)],
                                           method="L-BFGS-B",
                                           options={"ftol": 1e-12, "gtol": 1e-8, "maxiter": 40})
                        minimum = min(minimum, float(optimum.fun))
                        if optimum.fun < -2e-8:
                            self.add_joint(*coordinates(*optimum.x), side)
                            cuts += 1
                    joint_minima.append(minimum)
        return cuts, shape_minima, joint_minima

    def solve(self, rounds):
        count = 3 * self.n
        equality = np.zeros((2, count + 1))
        equality[0, :self.n] = (-1.) ** np.arange(self.n)
        equality[1, self.n:2 * self.n] = (-1.) ** np.arange(self.n)
        for iteration in range(rounds):
            inequalities = np.pad(np.asarray(self.rows), ((0, 0), (0, count)))
            rhs = np.asarray(self.rhs)
            absolutes = np.zeros((2 * count, 2 * count + 1))
            absolutes[:count, :count] = np.eye(count)
            absolutes[count:, :count] = -np.eye(count)
            absolutes[:count, count + 1:] = -np.eye(count)
            absolutes[count:, count + 1:] = -np.eye(count)
            inequalities = np.r_[inequalities, absolutes]
            rhs = np.r_[rhs, np.zeros(2 * count)]
            objective = np.r_[np.zeros(count + 1), np.ones(count)]
            bounds = ([(-self.bound, self.bound)] * count + [(self.target, self.target)]
                      + [(0, self.bound)] * count)
            options = {"presolve": False, "dual_feasibility_tolerance": 1e-7,
                       "primal_feasibility_tolerance": 1e-7,
                       "ipm_optimality_tolerance": 1e-10, "threads": 1, "parallel": False}
            with warnings.catch_warnings():
                warnings.filterwarnings("ignore", category=OptimizeWarning,
                                        message="Unrecognized options detected.*")
                result = linprog(objective, A_ub=inequalities, b_ub=rhs,
                                 A_eq=np.pad(equality, ((0, 0), (0, count))), b_eq=[1, 1],
                                 bounds=bounds, method=self.solver, options=options)
            record = {"iteration": iteration, "solver_status": int(result.status),
                      "constraints": len(self.rows), "solver_message": result.message}
            print(f"iteration {iteration}: {result.message}", flush=True)
            if not result.success:
                self.iterations.append(record)
                break
            x = result.x[:count + 1]
            self.last_x = x.copy()
            cuts, shape, joint = self.separate(x)
            record.update({"target_margin": float(x[-1]), "maximum_coefficient": float(max(abs(x[:-1]))),
                           "new_constraints": cuts, "derivative_minima": shape,
                           "joint_residual_minima": joint})
            self.iterations.append(record)
            self.save_checkpoint(x)
            print(f"  added {cuts} cuts; derivative minima {shape}; joint residual {min(joint):.6g}", flush=True)
            if cuts == 0:
                break
        return self.last_x

    def export(self, x, output, *, denominator, delta, convexity, signal_margin, repair):
        arrays = []
        for side in [0, 1]:
            A = sum((x[side * self.n + j] * self.density_basis[side][j][0]
                     for j in range(self.n)), Legendre([0]))
            arrays.append(A.coef)
        C = sum((x[2 * self.n + j] * self.signal_basis[j][0]
                 for j in range(self.n)), Legendre([0]))
        arrays.append(C.coef)
        denominator = math.lcm(denominator, 2, repair.denominator)
        numerators = [[int(round(float(v) * denominator)) for v in values] for values in arrays]
        for values in numerators[:2]:
            values[0] += denominator // 2 - sum(v * (-1) ** j for j, v in enumerate(values))
        numerators[2][0] += repair.numerator * (denominator // repair.denominator)
        data = {"alpha": str(self.alpha_exact), "a": str(self.rectangle_exact[0]),
                "V": str(self.rectangle_exact[1]), "M": str(self.rectangle_exact[2]),
                "lo": numerators[0], "hi": numerators[1], "G": numerators[2],
                "denominator": denominator, "delta": str(delta),
                "h_convexity": str(convexity), "G_derivative": str(signal_margin),
                "dimension_bound": self.track}
        output.mkdir(parents=True, exist_ok=True)
        raw = (json.dumps(data, indent=2) + "\n").encode()
        (output / "coefficients.json").write_bytes(raw)
        summary = {**self.configuration(), "status": "search-candidate",
                   "solver": self.solver, "G_linear_repair": str(repair),
                   "coefficients_sha256": hashlib.sha256(raw).hexdigest(),
                   "iterations": self.iterations,
                   "acceptance_command": "python -m checker <output-directory>"}
        (output / "search-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        return data


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--track", choices=["all", "4"], required=True)
    parser.add_argument("--alpha", type=rational, required=True)
    parser.add_argument("--degree", type=int, default=26)
    parser.add_argument("--a", type=rational)
    parser.add_argument("--V", type=rational)
    parser.add_argument("--M", type=rational)
    parser.add_argument("--epsilon", type=rational, default=Fraction(1, 100000))
    parser.add_argument("--target", type=rational, default=Fraction(1, 1000))
    parser.add_argument("--bound", type=float, default=10000.)
    parser.add_argument("--rounds", type=int, default=25)
    parser.add_argument("--solver", choices=["highs", "highs-ds", "highs-ipm"], default="highs-ipm")
    parser.add_argument("--denominator", type=int, default=10**15)
    parser.add_argument("--delta", type=rational, default=Fraction(1, 10000))
    parser.add_argument("--h-convexity", type=rational, default=Fraction(1, 1000000))
    parser.add_argument("--G-derivative", type=rational, default=Fraction(1, 1000000))
    parser.add_argument("--G-repair", type=rational, default=Fraction(0))
    parser.add_argument("--checkpoint", type=Path)
    parser.add_argument("--resume", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not (0 < args.alpha < 1 and 0 <= args.degree <= 64 and args.rounds > 0 and args.bound > 0):
        parser.error("require 0 < alpha < 1, 0 <= degree <= 64, rounds > 0, bound > 0")
    if min(args.epsilon, args.target, args.delta, args.h_convexity, args.G_derivative) <= 0:
        parser.error("search and exported margins must be positive")
    if args.delta > args.target or args.G_repair < 0 or args.denominator <= 0:
        parser.error("require delta <= target, G-repair >= 0, denominator > 0")
    supplied = [args.a is not None, args.V is not None, args.M is not None]
    if any(supplied) and not all(supplied):
        parser.error("supply a, V and M together")
    eta = Fraction(0) if args.track == "all" else Fraction(1, 4)
    rectangle = (args.a, args.V, args.M) if all(supplied) else comparison_rectangle(args.alpha, eta)
    if not (0 < rectangle[0] < 1 < min(rectangle[1:])):
        parser.error("require 0 < a < 1, V > 1 and M > 1")
    search = EntropySearch(track=args.track, alpha=args.alpha, degree=args.degree, rectangle=rectangle,
                           epsilon=args.epsilon, target=args.target, bound=args.bound,
                           solver=args.solver, checkpoint=args.checkpoint, resume=args.resume)
    print(json.dumps(search.configuration(), sort_keys=True), flush=True)
    vector = search.solve(args.rounds)
    if vector is None:
        print("Search finished without a candidate.")
        return 1
    search.export(vector, args.output, denominator=args.denominator, delta=args.delta,
                  convexity=args.h_convexity, signal_margin=args.G_derivative, repair=args.G_repair)
    print(f"Candidate exported to {args.output}; run the frozen checker for arithmetic acceptance.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
