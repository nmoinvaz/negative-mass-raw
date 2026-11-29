import sys, time, os
sys.path.insert(0, os.path.dirname(__file__))
exec(open(os.path.join(os.path.dirname(__file__), "d1.py")).read().split("t0 = time.time()")[0])
cci = load347()
import sympy as sp
from sympy import QQ
Ser, kf, INF, JETS = cci.Ser, cci.kf, cci.INF, cci.JETS
Z = Ser({(1, 0): kf(1)}, INF)
def d(S):
    c = {}
    for (n, j), v in S.c.items():
        if n:
            c[(n - 1, j)] = v * n
    return Ser(c, S.prec - 1 if S.prec < INF else INF)
Gs, F1s, F2s, es = sp.symbols("G F1 F2 es")
jets_s = dict(zip(JETS, cci.jets_rho1(Gs, F1s, F2s, es)))
Rb = cci.block3().subs(cci.rho, 1).subs(jets_s, simultaneous=True).applyfunc(sp.expand)
Npoly = sp.Poly(sp.expand(8 * Rb.det()), Gs, F1s, F2s, es, domain=QQ)
def Nser(G):
    F1 = d(G); F2 = d(F1)
    base = [G, F1, F2, Z]
    pw = {}
    def power(i, k):
        if (i, k) not in pw:
            pw[(i, k)] = base[i] ** k
        return pw[(i, k)]
    acc = Ser.of(0)
    for mon, co in Npoly.terms():
        term = Ser.of(kf(co))
        for i, k in enumerate(mon):
            if k:
                term = term * power(i, k)
        acc = acc + term
    return acc
def jets_taylor(f, g, K):
    a = {0: kf(f), 1: kf(g)}
    for j in range(0, K - 1):
        vals = []
        for xv in (0, 1, 2):
            c = {(n, 0): a[n] for n in range(0, j + 2)}
            c[(j + 2, 0)] = kf(xv)
            S = Nser(Ser(c, j + 3))
            assert S.prec >= j + 1, (j, S.prec)
            cf = S.c.get((j, 0), kf(0))
            vals.append(cf)
        slope = vals[1] - vals[0]
        assert vals[2] - vals[1] == slope, f"nonlinear at j={j}"
        a[j + 2] = -vals[0] / slope
    return a
t0 = time.time()
a = jets_taylor(sp.Rational(2), sp.Rational(1), 8)
print(time.time() - t0)
print({n: str(v) for n, v in a.items()})
