import os, sys
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i349/notes/warp"))
_a = sys.argv; sys.argv = _a[:1]
import conical_closure as cc
import sympy as sp
H = cc.hats().subs(cc.rho, 1)
N = sp.expand(8 * H.det())
eta = cc.eta
g = sp.Symbol('g')
a = sp.symbols('a2:8')
for fv in (1, -1):
    Fs = fv + g*eta + sum(a[i]*eta**(i+2) for i in range(6))
    Nn = sp.expand(N.subs({cc.F0: Fs, cc.F1: sp.diff(Fs, eta), cc.F2: sp.diff(Fs, eta, 2)}, simultaneous=True))
    print("f =", fv)
    for j in range(0, 6):
        c = sp.factor(Nn.coeff(eta, j))
        print(" order", j, ":", c, flush=True)
