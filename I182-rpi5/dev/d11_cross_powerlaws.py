"""Independent route for explicit rho-sides: expand E' for R = rho^g in the Laurent monomials of rho and ask for the unit ideal of the class
coefficients in the x-jets, saturated by t A A' (Singular, char 0). Shares only E' with the proof of Theorem C; no Zariski, valuation or weight argument."""
import sys, time
sys.argv = ['x']
sys.path.insert(0, '/home/nathan/Source/negative-mass-i182/notes/warp')
import sum_products_c as C
import sympy as sp
w, t = sp.symbols('w t', positive=True)
XJ = [t, C.A0, C.A1, C.A2, C.B0, C.B1, C.B2]
def classes_power(g):
    # rho = w^N with g = p/N
    g = sp.Rational(g); N = g.q if g.q > 1 else 1
    p = int(g * N)
    R = w**p                     # rho^g = w^(g N), rho = w^N
    rho = w**N
    Rp = sp.diff(R, w) / sp.diff(rho, w)
    Rpp = sp.diff(Rp, w) / sp.diff(rho, w)
    S = Rpp + Rp / rho
    e = sp.expand(sp.simplify(C.EP.subs({C.Rr: R, C.Pp: Rp**2, C.Ss: S}, simultaneous=True)))
    M = 40 * N
    e = sp.expand(e * w**(M))
    return [c for m, c in sp.Poly(e, w).terms()]
for g in ['2', '3', '1', '1/2', '2/3', '3/2', '4', '1/3', '5/2']:
    t0 = time.time()
    cl = classes_power(g)
    ok = C.singular_unit([sp.expand(c) for c in cl] + [t * C.A0 * C.A1 - 1], XJ)
    print(f"R = rho^{g}: {len(cl)} classes, unit ideal with t A A' - 1: {ok}  ({time.time()-t0:.1f} s)", flush=True)
