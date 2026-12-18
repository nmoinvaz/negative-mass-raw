import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i29/notes/wormhole_largeD/general")
import sympy as sp
import derive_general as d
import master_general as mg

t0 = time.time()
a2, a1, a0, first, Ls, Ns = mg.master_coeffs()
y = d.x
x = sp.Symbol("x", positive=True)      # 1/N1
e, w = sp.symbols("e w", positive=True)
N1 = 1 / x
n = N1 + 1
eps2 = e * x**2
nu = -sp.log(sp.cos(sp.sqrt(e) * x * y))
cc = sp.log(x)                              # e^c = 1/N1, so r(0) = 1
beta = (-sp.log(N1 * sp.exp(cc) * sp.cos(y)) - nu) * x
lam = nu + n * beta + cc
r = sp.exp(beta)
P = sp.sqrt(n * (1 - eps2) / (n - 1))
qq = sp.sqrt(n * eps2 * sp.exp(-2 * cc) / (n - 1))
W = sp.sqrt(w / x)
sub = {d.nu0: nu, d.lam0: lam, d.r0: r, d.P: P, d.q: qq, d.W: W}
def S(a):
    return a.subs(sub).doit().subs(d.n, n)
A2, A1, A0 = S(a2), S(a1), S(a0)
print("substituted", f"{time.time()-t0:.1f}s", flush=True)
for name, expr in (("p = A1/A2", A1 / A2), ("q = A0/A2", A0 / A2)):
    ser = sp.series(expr, x, 0, 3).removeO()
    print(name, f"{time.time()-t0:.1f}s", flush=True)
    for k in range(-2, 3):
        c = sp.simplify(ser.coeff(x, k))
        if c != 0:
            print(f"  x^{k}: {c}", flush=True)
