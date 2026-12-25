import sys, time, json
sys.path.insert(0, '/home/nathan/Source/negative-mass-i355/phase2/nonradial')
import taylor_drift as TD
W = 0.4328271212979357
RM = 51.685825267344455
st = TD.CrateStar(sys.argv[1], w=W, eps=-1.0, R=62.0)
DP = TD.make_problem_class()
def mk(**kw):
    base = dict(rtol=1e-10, phi_cut=1e-9, atol=1e-14, extra_chunks=0, vac_scalar=False, noise_ulp=0.0, noise_seed=0, noise_row=0.0)
    base.update(kw)
    return DP(st, 2, rm=RM, **base)
g = float(sys.argv[2])
for tag, kw, m0 in (("crate", {}, False),):
    t = time.time()
    pp = mk(**kw)
    if m0: pp.Mext = 0.0
    D = pp.D(g)
    print(tag, "gamma", g, "D", repr(float(D)), "Mext", pp.Mext, "rm", pp.rm, "t %.1f" % (time.time()-t), flush=True)
