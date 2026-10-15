#!/usr/bin/env python3
"""Independent Fourier diagnostics for the analytic identities in the note.

Requirements: numpy. Run: python check_identities.py
These floating-point diagnostics check identities on smooth periodic states.
The inequalities on entire value rectangles are certified separately by
certify_joint.py, using exact rational arithmetic.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import legendre as leg

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / 'joint_coefficients.json').read_text())

class Periodic:
    def __init__(self, dimension: int, points: int):
        self.dimension = dimension
        self.shape = (points,) * dimension
        coord = 2 * np.pi * np.arange(points) / points
        self.x = np.meshgrid(*([coord] * dimension), indexing='ij', sparse=True)
        freq = np.fft.fftfreq(points, 1 / points)
        self.k = np.meshgrid(*([freq] * dimension), indexing='ij', sparse=True)
        self.k2 = sum(ki * ki for ki in self.k)
    def multiplier(self, f: np.ndarray, symbol: np.ndarray) -> np.ndarray:
        return np.fft.ifftn(np.fft.fftn(f) * symbol).real
    def B(self, f: np.ndarray) -> np.ndarray:
        return self.multiplier(f, 1 / (1 + self.k2))
    def lap(self, f: np.ndarray) -> np.ndarray:
        return self.multiplier(f, -self.k2)
    def grad(self, f: np.ndarray) -> list[np.ndarray]:
        return [self.multiplier(f, 1j * ki) for ki in self.k]
    def div(self, fields: list[np.ndarray]) -> np.ndarray:
        return sum(self.multiplier(fi, 1j * ki) for fi, ki in zip(fields, self.k))
    def hess2(self, f: np.ndarray) -> np.ndarray:
        return sum(self.multiplier(f, -ki * kj) ** 2 for ki in self.k for kj in self.k)

def rel_error(left, right) -> float:
    return float(np.max(np.abs(left - right)) / max(1., float(np.max(np.abs(left))), float(np.max(np.abs(right)))))

def h_values(s: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    a, M = .27, 4.
    h, hp, hpp = (np.empty_like(s) for _ in range(3))
    q = s - 1
    for key, mask, length, sign in [('lo', s <= 1, 1-a, -1), ('hi', s > 1, M-1, 1)]:
        if not np.any(mask):
            continue
        c = np.array(DATA[key], dtype=float) / DATA['denominator']
        t = 2 * sign * q[mask] / length - 1
        dt = 2 * sign / length
        A = leg.legval(t, c)
        Aq = dt * leg.legval(t, leg.legder(c))
        Aqq = dt**2 * leg.legval(t, leg.legder(c, 2))
        h[mask] = q[mask]**2 * A
        hp[mask] = 2*q[mask]*A + q[mask]**2*Aq
        hpp[mask] = 2*A + 4*q[mask]*Aq + q[mask]**2*Aqq
    return h, hp, hpp

def G_values(v: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    a, V = .27, 1.19
    c = np.array(DATA['G'], dtype=float) / DATA['denominator']
    t = 2 * (v-a)/(V-a) - 1
    C = leg.legval(t, c)
    Cp = 2/(V-a) * leg.legval(t, leg.legder(c))
    return (v-1)*C, C+(v-1)*Cp

def check_trace(d: int) -> dict:
    g = Periodic(d, 24 if d <= 2 else 16)
    u = np.full(g.shape, 1.1)
    for j, x in enumerate(g.x):
        u += (.018 + .002*j)*np.cos(x)
    u += .012*np.cos(g.x[0]+g.x[-1])
    v = g.B(u); alpha = .8
    dv = g.grad(v); grad2 = sum(t*t for t in dv); hess2 = g.hess2(v); lap = g.lap(v)
    direct = g.B(u*u) + alpha*g.B(g.div([u*t for t in dv]))
    Q = (1-alpha)*g.B(u*u) + alpha/2*(v*v+g.B(v*v)+grad2) + 3*alpha/2*g.B(grad2) + alpha*g.B(hess2)
    r = (1+np.sqrt(5))/2; kappa = (2+np.sqrt(5))/5
    trace = kappa*v*v+.4*g.B((u-r*v)**2)+(2*kappa+.4)*g.B(grad2)+.4*grad2+.8*g.B(hess2-.25*lap*lap)
    errors = {'native_vs_Q': rel_error(direct, Q), 'Q_vs_trace': rel_error(Q, trace)}
    assert max(errors.values()) < 2e-11, errors
    assert np.min(hess2-.25*lap*lap) > -2e-12
    return {'dimension':d, 'grid':g.shape, **errors}

def check_entropy(d: int, center: float) -> dict:
    g = Periodic(d, 256 if d == 1 else 128)
    u = np.full(g.shape, center)
    for j, x in enumerate(g.x):
        u += .025*np.cos(x)+.008*np.sin(2*x)
    v = g.B(u)
    phi = np.exp(sum(.07*np.cos(x+.2) for x in g.x)) * np.ones(g.shape)
    du, dv, dphi = g.grad(u),g.grad(v),g.grad(phi)
    alpha, lam = .8, 2.3
    ut = g.lap(u)-alpha*lam*g.div([u*z for z in dv])+lam*u*(1-u)
    h, hp, hpp = h_values(u); H = u*hp-h; R=u*(u-1)*hp
    left = np.mean(phi*hp*ut)
    right = (-np.mean(phi*hpp*sum(z*z for z in du))-lam*np.mean(phi*R)
             +alpha*lam*np.mean(phi*H*(u-v))+np.mean(g.lap(phi)*h)
             +alpha*lam*np.mean(h*sum(a*b for a,b in zip(dphi,dv))))
    G,Gp=G_values(v)
    ell_left=np.mean(phi*G*(u-v))
    ell_right=np.mean(phi*Gp*sum(z*z for z in dv))+np.mean(G*sum(a*b for a,b in zip(dphi,dv)))
    errors={'density_identity':rel_error(left,right), 'elliptic_identity':rel_error(ell_left,ell_right)}
    # Below and above equilibrium states avoid relying on spectral convergence at a C^2 join.
    assert max(errors.values()) < 2e-11, errors
    return {'dimension':d,'center':center,**errors}

def main() -> None:
    result={'trace_tests':[check_trace(d) for d in (1,2,3,4)],
            'weighted_entropy_tests':[check_entropy(d,c) for d in (1,2) for c in (.7,1.1)]}
    print(json.dumps(result, indent=2))
    print('PASS: independent periodic Fourier identity diagnostics.')
    print('These are numerical identity diagnostics, not interval-positivity certificates.')
    (ROOT/'identity_checks.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':
    main()
