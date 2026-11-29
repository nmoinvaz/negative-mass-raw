import sys, time, os
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i372/notes/warp"))
sys.argv = [sys.argv[0], "--sercache=/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/b0ab973f-1b44-4a95-95bc-dd827f13f4f8/scratchpad/ser13.txt"]
import mpmath as mp, sympy as sp
t0 = time.time()
import conical_actual_ind as ca
print("import", time.time() - t0, flush=True)
t0 = time.time()
e = ca.n_expr(); print("n_expr", time.time() - t0, len(sp.Poly(e, ca.EG, ca.GG, ca.F1G, ca.F2G).terms()), flush=True)
t0 = time.time()
qt = ca.q_terms(); print("q_terms", time.time() - t0, {k: len(v) for k, v in qt.items()}, flush=True)
# typed form
p, q, nu = sp.symbols("p q nu"); G = ca.GG
th = sp.expand(e.subs({ca.F1G: nu*p, ca.F2G: nu**2*(q-p), ca.EG: 1/nu}))
A0 = p**2*(p**2-q)*(p**2+q)
A1 = G**2*p**2*q**2 + 4*G*p**4*q - 2*G*q**3 + 4*p**6 - 3*p**2*q**2
A2 = 2*(G*(q-p)+p**2)*(G**2*q**2 + 2*G*p**3 + 2*G*p**2*q + 2*p**4 - q**2)
print("typed diff", sp.expand(th - (A0 + nu**2*A1 + nu**4*A2)))
t0 = time.time()
tab = ca.series_table(); print("series_table", time.time() - t0, len(tab), flush=True)
