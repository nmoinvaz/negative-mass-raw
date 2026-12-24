import sys, os, time, math
sys.path.insert(0, os.path.expanduser("~/w250/notes/black_universe"))
import numpy as np
import linear as lin, horizon_sector as hs
c = -1.0; b = lin.ep.Member(c).kappa * math.sqrt(2)
for name, spec in (("R", dict(R=(1e-3, 3.0, 0.5))), ("L", dict(L=(1e-3, 3.0, 0.5)))):
    for h in (0.01, 0.005):
        t0 = time.time()
        su = lin.mksetup(c, h, 6.0, spec)
        U = lin.march_full(su.UL, su.UR, su.chart.par, su.chart.tab, su.hp, su.hs)
        ih = su.jh
        sl = {pj: hs.slice_V_derivative(U[0], int(round(pj / h)), ih, h) / (b * math.exp(b * pj)) for pj in (1.0, 2.0, 4.0)}
        p = h * np.arange(su.Np + 1)
        fit = hs.horizon_fit(U[0, :, ih], np.exp(b * p))
        print(name, h, {k: f"{v:.4e}" for k, v in sl.items()}, "fit c1,c2,res", [f"{x:.3e}" for x in fit], f"{time.time()-t0:.0f}s", flush=True)
