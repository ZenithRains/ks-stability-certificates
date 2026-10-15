"""Exact tensor Bernstein bounds and internally generated complete covers.

Each midpoint split replaces one rectangle by both of its children. Acceptance
therefore covers the entire unit square, including boundaries. Archived leaves
and candidate Python files never participate in this decision.
"""

from collections import deque
from fractions import Fraction as Q
from math import comb

import sympy as sp

from . import VerificationError, require

MAX_DEPTH = 55
MAX_NODES = 10000


def coefficients(expression, x, y):
    polynomial = sp.Poly(expression, x, y, domain=sp.QQ)
    nx = 0 if polynomial.is_zero else int(polynomial.degree(x))
    ny = 0 if polynomial.is_zero else int(polynomial.degree(y))
    powers = [[Q(0) for _ in range(ny + 1)] for _ in range(nx + 1)]
    for (i, j), value in polynomial.terms():
        powers[i][j] = Q(int(value.p), int(value.q))
    first = [[sum((powers[k][j] * Q(comb(i, k), comb(nx, k)) for k in range(i + 1)), Q(0))
              for j in range(ny + 1)] for i in range(nx + 1)]
    return [[sum((first[i][k] * Q(comb(j, k), comb(ny, k)) for k in range(j + 1)), Q(0))
             for j in range(ny + 1)] for i in range(nx + 1)]


def _split_row(row):
    work = list(row)
    left, right = [work[0]], [work[-1]]
    while len(work) > 1:
        work = [(a + b) / 2 for a, b in zip(work, work[1:])]
        left.append(work[0])
        right.append(work[-1])
    return left, right[::-1]


def _split(matrix, axis):
    nx, ny = len(matrix), len(matrix[0])
    left, right = [[Q(0)] * ny for _ in range(nx)], [[Q(0)] * ny for _ in range(nx)]
    if axis == 0:
        for j in range(ny):
            a, b = _split_row([matrix[i][j] for i in range(nx)])
            for i in range(nx):
                left[i][j], right[i][j] = a[i], b[i]
    else:
        for i in range(nx):
            left[i], right[i] = _split_row(matrix[i])
    return left, right


def certify(expression, x, y, name):
    matrix = coefficients(expression, x, y)
    pending = deque([(matrix, 0, (Q(0), Q(1), Q(0), Q(1)))])
    leaves, visited = [], 0
    while pending:
        co, depth, box = pending.popleft()
        visited += 1
        require(visited <= MAX_NODES,
                f"{name}: not certified within the {MAX_NODES}-node resource limit")
        minimum, maximum = min(map(min, co)), max(map(max, co))
        if minimum >= 0:
            leaves.append({"box": list(map(str, box)), "minimum": str(minimum), "depth": depth})
            continue
        # Corner entries are exact point values, rather than Bernstein bounds.
        corners = (co[0][0], co[0][-1], co[-1][0], co[-1][-1])
        if min(corners) < 0 or maximum < 0:
            raise VerificationError(f"{name}: exact negative value on box {tuple(map(str, box))}")
        require(depth < MAX_DEPTH,
                f"{name}: not certified at depth {MAX_DEPTH} on {tuple(map(str, box))}")
        dx = max((abs(co[i + 1][j] - co[i][j]) for i in range(len(co) - 1)
                  for j in range(len(co[0]))), default=Q(0))
        dy = max((abs(co[i][j + 1] - co[i][j]) for i in range(len(co))
                  for j in range(len(co[0]) - 1)), default=Q(0))
        axis = 0 if dx > dy else 1
        left, right = _split(co, axis)
        a, b, c, d = box
        if axis == 0:
            midpoint = (a + b) / 2
            boxes = ((a, midpoint, c, d), (midpoint, b, c, d))
        else:
            midpoint = (c + d) / 2
            boxes = ((a, b, c, midpoint), (a, b, midpoint, d))
        pending.append((left, depth + 1, boxes[0]))
        pending.append((right, depth + 1, boxes[1]))
    return {"name": name, "degrees": [len(matrix) - 1, len(matrix[0]) - 1], "leaves": leaves}
