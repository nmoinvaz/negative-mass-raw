# method calibration of route C: time only, print the leading order found (not the closed form)
import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i483/notes/warp")
sys.argv = [sys.argv[0]]
import sympy as sp
import conical_closure_ind as ci
t0 = time.time()
n, Fs, eps = sp.symbols("n F epsilon")
X, R = sp.symbols("X R", positive=True)
nu = R / X
u = Fs - 2 * Fs * nu**2 + eps * nu**n
jets = dict(zip(ci.JETS, [u, u.diff(X), u.diff(R), u.diff(X, 2), u.diff(X, R), u.diff(R, 2)]))
Rb = ci.block3().subs(ci.rho, R).subs(jets, simultaneous=True)
print("block", time.time() - t0, flush=True)
eta, v = sp.symbols("eta nu", positive=True)
R0 = Rb.subs(eps, 0).subs({R: 1, X: eta}).applyfunc(sp.cancel)
R1 = Rb.diff(eps).subs(eps, 0).subs({R: 1, X: eta}).applyfunc(lambda e: sp.cancel(sp.powsimp(sp.expand(e * eta**n), force=True)))
print("R0,R1", time.time() - t0, flush=True)
lam = sp.cancel((R0.adjugate() * R1).trace())
print("lam", time.time() - t0, flush=True)
lamv = sp.cancel(lam.subs(eta, 1 / v))
num, den = sp.fraction(lamv)
Pn, Pd = sp.Poly(num, v), sp.Poly(den, v)
on, od = min(m[0] for m in Pn.monoms()), min(m[0] for m in Pd.monoms())
print("order of nu: ", on - od, "time", time.time() - t0, flush=True)
