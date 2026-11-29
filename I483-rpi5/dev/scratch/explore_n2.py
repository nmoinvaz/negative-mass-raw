import sys
sys.path.insert(0, "/home/nathan/Source/negative-mass-i483/notes/warp")
sys.argv = [sys.argv[0]]
import sympy as sp
import conical_closure_ind as ci
a, Fs = sp.symbols("a F")
X, R = sp.symbols("X R", positive=True)
eta, v = sp.symbols("eta nu", positive=True)
u = Fs + a * (R / X) ** 2
jets = dict(zip(ci.JETS, [u, u.diff(X), u.diff(R), u.diff(X, 2), u.diff(X, R), u.diff(R, 2)]))
Rb = ci.block3().subs(ci.rho, R).subs(jets, simultaneous=True).subs({R: 1, X: 1 / v}).applyfunc(sp.cancel)
d = sp.factor(sp.cancel(Rb.det()))
print(d)
print(sp.series(d, v, 0, 10))
