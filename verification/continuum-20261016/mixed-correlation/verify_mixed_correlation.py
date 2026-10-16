#!/usr/bin/env python3
"""Exact formal-polynomial checks accompanying the mixed-correlation proof."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json

NAMES = ('s', 'r', 'alpha', 'c', 'h', 'p', 'g', 'eta', 'f', 'f1',
         'r0', 'eps', 'k2', 'A', 'B', 't')
DIM = len(NAMES)
ZERO = (0,) * DIM

class P:
    def __init__(self, value=0):
        self.d = {k: Q(v) for k, v in value.items() if v} if isinstance(value, dict) else ({ZERO: Q(value)} if value else {})
    def __add__(self, other):
        other = other if isinstance(other, P) else P(other)
        d = self.d.copy()
        for k, v in other.d.items(): d[k] = d.get(k, Q(0)) + v
        return P(d)
    __radd__ = __add__
    def __neg__(self): return P({k: -v for k, v in self.d.items()})
    def __sub__(self, other): return self + (-other if isinstance(other, P) else -P(other))
    def __rsub__(self, other): return P(other) - self
    def __mul__(self, other):
        other = other if isinstance(other, P) else P(other)
        d = {}
        for k, v in self.d.items():
            for l, w in other.d.items():
                m = tuple(a+b for a, b in zip(k, l))
                d[m] = d.get(m, Q(0)) + v*w
        return P(d)
    __rmul__ = __mul__
    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        p = P(1)
        for _ in range(n): p = p*self
        return p
    def derivative(self, name):
        i = NAMES.index(name)
        out = {}
        for powers, coefficient in self.d.items():
            if powers[i]:
                exponent = list(powers); exponent[i] -= 1
                out[tuple(exponent)] = coefficient*powers[i]
        return P(out)
    def evaluate(self, values):
        answer = Q(0)
        for powers, coefficient in self.d.items():
            for name, n in zip(NAMES, powers):
                if n: coefficient *= Q(values[name])**n
            answer += coefficient
        return answer
    def cosine_average(self):
        i = NAMES.index('t')
        # Only powers at most four occur here; exact period averages.
        moments = {0: Q(1), 1: Q(0), 2: Q(1, 2), 3: Q(0), 4: Q(3, 8)}
        out = P()
        for powers, coefficient in self.d.items():
            n = powers[i]
            assert n in moments
            exponent = list(powers); exponent[i] = 0
            out += P({tuple(exponent): coefficient*moments[n]})
        return out

def variable(name):
    e = [0]*DIM; e[NAMES.index(name)] = 1
    return P({tuple(e): Q(1)})

s, r, alpha, c, h, p, g, eta, f, f1, r0, eps, k2, A, B, t = map(variable, NAMES)
checks = []
def identical(label, left, right):
    assert not (left-right).d, label
    checks.append(label)
def unequal(label, left, right):
    assert (left-right).d, label
    checks.append(label)

def joint(G):
    return s*(s-1)*p-(alpha*(s*p-h)+G)*(s-r)+c*s*(s-1)*(r-1)

slack = (s*f-f1)*(s-r)
new_g = g+eta*(r*f-f1)
identical('full joint absorption identity', joint(new_g), joint(g)-eta*slack+eta*f*(s-r)**2)
unequal('negative control: missing square remainder', joint(new_g), joint(g)-eta*slack)
unequal('negative control: wrong multiplier-shift sign', joint(g-eta*(r*f-f1)), joint(g)-eta*slack+eta*f*(s-r)**2)
# G's increment at the anchor is exactly eta*(F(1)-F(1)).
assert (eta*(r*f-f1)).evaluate({'eta': Q(3,7), 'r': 1, 'f': Q(8,3), 'f1': Q(8,3)}) == 0
checks.append('signal anchor')

v = r0+eps*t
u = r0+(1+k2)*eps*t
fv = A+B*v
left = ((u*fv-(A+B))*(u-v)).cosine_average()
right = ((fv+B*v)*eps**2*k2*(1-t**2)+fv*eps**2*k2**2*t**2).cosine_average()
formula = Q(1,2)*eps**2*k2*(A+2*B*r0+k2*(A+B*r0))
identical('affine elliptic integration identity after exact period average', left, right)
identical('affine sinusoidal closed formula', left, formula)

examples = [
    {'A': 2, 'B': -1, 'r0': Q(3,2), 'eps': Q(1,100), 'k2': Q(1,4), 'expected': Q(-7,640000),
     'range': (Q(1,2), Q(7,4)), 'condition': 'positive F; negative low-frequency integral'},
    {'A': Q(-3,2), 'B': 1, 'r0': Q(1), 'eps': Q(1,100), 'k2': Q(4), 'expected': Q(-3,10000),
     'range': (Q(3,4), Q(5,4)), 'condition': 'positive derivative of rF; negative high-frequency integral'},
]
records = []
for case in examples:
    values = {name: case[name] for name in ('A','B','r0','eps','k2')}
    answer = left.evaluate(values)
    assert answer == case['expected'] < 0
    lower, upper = case['range']
    for amplitude in (case['eps'], (1+case['k2'])*case['eps']):
        assert lower < case['r0']-amplitude < case['r0']+amplitude < upper
    if case['B'] < 0: assert case['A']+case['B']*upper > 0
    else: assert case['A']+2*case['B']*lower >= 0 and case['B'] > 0
    records.append({'description': case['condition'], 'volume_normalized_integral': str(answer)})
    checks.append(case['condition'])

# Check the chain-rule increment on a nonconstant symbolic affine F.
affine_increment = eta*(r*(A+B*r)-(A+B))
identical('modified-gradient increment for an affine multiplier', affine_increment.derivative('r'), eta*(A+2*B*r))


repository = Path(__file__).resolve().parents[3]
note = repository/'theory/elliptic-mixed-correlation-absorption.md'
receipt = {
    'status': 'PASS', 'arithmetic': 'fractions.Fraction formal polynomials',
    'checks': checks, 'examples': records,
    'scope': 'Displayed algebra and exact examples; the analytic sign characterization is proved in the note.',
    'note_sha256': sha256(note.read_bytes()).hexdigest(),
    'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
}
print(json.dumps(receipt, indent=2, sort_keys=True))
