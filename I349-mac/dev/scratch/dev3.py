import sys, time
sys.path.insert(0, "/Users/nathan/Source/negative-mass-i349/notes/warp")
_a = sys.argv; sys.argv = _a[:1]
import conical_closure_eta0 as ce
sys.argv = _a
for kind in ("generic", "pm1", "even"):
    ob, K = ce.obs(kind, nmax={"generic": 8, "pm1": 8, "even": 10}[kind])
    print("==", kind)
    kp = [ob["L2"][i] + ob["w"] * ob["L1"][i] for i in range(3)]
    mp_ = [ob["L2"][i] - ob["w"] * ob["L1"][i] for i in range(3)]
    for nm, comps in (("k'", kp), ("m'", mp_)):
        for i, c in enumerate(comps):
            if c.d:
                n0 = min(c.d)
                print(nm, "comp", i, "prec", c.prec, [(n, ce.sp.factor(c.d[n].as_expr())) for n in sorted(c.d)[:3]])
            else:
                print(nm, "comp", i, "prec", c.prec, "zero")
