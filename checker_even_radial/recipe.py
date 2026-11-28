"""Exact integration of local Legendre curvatures with common equilibrium anchors."""
from fractions import Fraction

import sympy as sp

from checker import require
from .inputs import knot_values, parameters


def exact(value):
    return sp.Rational(value.numerator, value.denominator)


def _identity(value, message):
    require(sp.expand(value) == 0, message)


def reconstruct(data, numbers=None):
    """Return exact expressions; integration fixes every continuity constant."""
    numbers = parameters(data) if numbers is None else numbers
    s, r = sp.symbols("s r")
    h_nodes = knot_values(data, "h_knots")
    g_nodes = knot_values(data, "signal_knots")
    denominator = data["denominator"]

    def local_polynomials(nodes, rows, variable):
        return [sp.expand(sum(sp.Rational(value, denominator) * sp.legendre(
                    j, 2*(variable-exact(left))/exact(right-left)-1)
                    for j, value in enumerate(values)))
                for left, right, values in zip(nodes, nodes[1:], rows)]

    curvature = local_polynomials(h_nodes, data["h_curvatures"], s)
    h, hp = [None] * len(curvature), [None] * len(curvature)
    equilibrium = h_nodes.index(Fraction(1))
    for indices, anchor_side in ((range(equilibrium, len(curvature)), 0),
                                 (range(equilibrium-1, -1, -1), 1)):
        h_anchor = hp_anchor = sp.Integer(0)
        for index in indices:
            anchor = exact(h_nodes[index+anchor_side])
            primitive = sp.integrate(curvature[index], s)
            hp[index] = sp.expand(primitive-primitive.subs(s, anchor)+hp_anchor)
            primitive_h = sp.integrate(hp[index], s)
            h[index] = sp.expand(primitive_h-primitive_h.subs(s, anchor)+h_anchor)
            next_node = exact(h_nodes[index+1-anchor_side])
            h_anchor, hp_anchor = h[index].subs(s, next_node), hp[index].subs(s, next_node)
    for index in range(len(h)-1):
        node = exact(h_nodes[index+1])
        _identity(h[index].subs(s, node)-h[index+1].subs(s, node),
                  "density continuity failed at a segment knot")
        _identity(hp[index].subs(s, node)-hp[index+1].subs(s, node),
                  "density derivative continuity failed at a segment knot")
    for index in (equilibrium-1, equilibrium):
        _identity(h[index].subs(s, 1), "density equilibrium value failed")
        _identity(hp[index].subs(s, 1), "density equilibrium derivative failed")
    _identity(curvature[equilibrium-1].subs(s, 1)
              + curvature[equilibrium].subs(s, 1)-2,
              "mean equilibrium curvature normalization failed")

    m = local_polynomials(g_nodes, data["modified_G_derivatives"], r)
    G = [None] * len(m)
    alpha, potential, M = (exact(numbers[key]) for key in ("alpha", "potential_coefficient", "M"))
    equilibrium_g = g_nodes.index(Fraction(1))
    for indices, anchor_side in ((range(equilibrium_g, len(m)), 0),
                                 (range(equilibrium_g-1, -1, -1), 1)):
        g_anchor = sp.Integer(0)
        for index in indices:
            anchor = exact(g_nodes[index+anchor_side])
            primitive = sp.integrate(m[index]+potential*alpha*M, r)
            G[index] = sp.expand(primitive-primitive.subs(r, anchor)+g_anchor)
            g_anchor = G[index].subs(r, exact(g_nodes[index+1-anchor_side]))
            _identity(sp.diff(G[index], r)-potential*alpha*M-m[index],
                      "modified signal derivative identity failed")
    for index in range(len(G)-1):
        node = exact(g_nodes[index+1])
        _identity(G[index].subs(r, node)-G[index+1].subs(r, node),
                  "signal multiplier continuity failed at a segment knot")
    for index in (equilibrium_g-1, equilibrium_g):
        _identity(G[index].subs(r, 1), "signal equilibrium anchor failed")
    return {"s": s, "r": r, "h_nodes": h_nodes, "g_nodes": g_nodes,
            "curvature": curvature, "h": h, "hp": hp, "m": m, "G": G}
