import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i29/notes/wormhole_largeD/general")
import sympy as sp
import derive_general as d
import master_general as mg

t0 = time.time()
a2, a1, a0, first, Ls, Ns = mg.master_coeffs()
print("coeffs", f"{time.time()-t0:.1f}s", flush=True)
y = d.x
N1, e, w = sp.symbols("N1 e w", positive=True)
n = N1 + 1
eps2 = e / N1**2
k = sp.sqrt(eps2)
nu = -sp.log(sp.cos(k * y))
cc = -sp.log(N1)
beta = (-sp.log(N1 * sp.exp(cc) * sp.cos(y)) - nu) / N1
lam = nu + n * beta + cc
r = sp.exp(beta)
P = sp.sqrt(n * (1 - eps2) / (n - 1))
qq = sp.sqrt(n * eps2 * sp.exp(-2 * cc) / (n - 1))
W = sp.sqrt(N1 * w)
sub = {d.nu0: nu, d.lam0: lam, d.r0: r, d.P: P, d.q: qq, d.W: W}
def S(a):
    return a.subs(sub).doit().subs(d.n, n)
A2, A1, A0 = S(a2), S(a1), S(a0)
p = A1 / A2
q = A0 / A2
f = sp.lambdify((y, N1, e, w), [p, q], "mpmath")
import mpmath as mp
mp.mp.dps = 60
yv = mp.mpf("0.6")
for ev in (0, 1):
    print("e =", ev)
    for Nv in (50, 100, 200, 400, 800):
        pv, qv = f(yv, mp.mpf(Nv), mp.mpf(ev), mp.mpf(2))
        print(f"  N1={Nv}: p={mp.nstr(pv, 12)} q={mp.nstr(qv, 12)}  q/N1^2={mp.nstr(qv/Nv**2, 10)}")
