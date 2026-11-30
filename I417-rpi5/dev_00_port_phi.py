import sys, os, time, math
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i417/notes/warp"))
import conical_params_starts as ps
mp = ps.mp; cp = ps.cp
ps.set_dps(ps.DPS)
# K1: port vs float64 huge_state
for G, sg, y in [(1.0, 1e-4, 4.1), (0.3, 2e-5, 3.9), (4.0, 1e-6, 4.2), (0.05, 1e-3, 4.0)]:
    x, eh = cp.huge_state(G, sg, y)
    e, a = ps.e_solve(mp.mpf(G), mp.mpf(sg), mp.mpf(y))
    x2 = (1-e)/(2*a); eh2 = y*y*e
    print(G, sg, y, float(abs(x2-x)/x), float(abs(eh2-eh)/abs(eh)))
# phi_mp vs phi float
for G0, z0, e0 in [(1.0, 0.2, 45.0), (0.5, -0.2, 60.0)]:
    t=time.time()
    Gi, c, cp_, T = cp.phi("real", G0, z0, e0)
    log = ps.IntLog()
    Gm, cm, log = ps.phi_mp(mp.mpf(G0), mp.mpf(z0), e0, log)
    print(G0, z0, e0, "float", Gi, c, "mp", mp.nstr(Gm, 20), mp.nstr(cm, 20), "steps", log.steps, "evals", log.evals, "rej", log.rejected, time.time()-t, "s")
