import sys, os, time
exec(open(os.path.join(os.path.dirname(__file__), "d1.py")).read().split("t0 = time.time()")[0])
cci = load347()
import sympy as sp
G, F1, F2, e = sp.symbols("G F1 F2 es")
jets = dict(zip(cci.JETS, cci.jets_rho1(G, F1, F2, e)))
Rb = cci.block3().subs(cci.rho, 1).subs(jets, simultaneous=True).applyfunc(sp.expand)
det8 = sp.expand(8 * Rb.det())
F, Fp, Fpp = G, F1, F2
a3 = 2*F*e**2*(F**2-e**2-1)
a2 = Fp*e*(4*F**3 + F**2*Fp*e**3 + 6*F**2*Fp*e - 6*F*e**2 - 4*F - Fp*e**5 - 3*Fp*e**3 - 2*Fp*e)
a1 = 2*Fp**2*(F**3 + F**2*Fp*e**3 + 6*F**2*Fp*e + 2*F*Fp**2*e**4 + 4*F*Fp**2*e**2 - 3*F*e**2 - F - Fp*e**5 - 3*Fp*e**3 - 2*Fp*e)
a0 = Fp**3*(F**2*Fp*e**2 + 2*F**2*Fp + 4*F*Fp**2*e**3 + 8*F*Fp**2*e - 2*F*e + Fp**3*e**6 + 4*Fp**3*e**4 + 4*Fp**3*e**2 - Fp*e**4 - 3*Fp*e**2 - 2*Fp)
Nt = sp.expand(a3*Fpp**3 + a2*Fpp**2 + a1*Fpp + a0)
r = sp.cancel(det8/Nt)
print("ratio", r)
print("diff", sp.expand(det8 - Nt) == 0)
