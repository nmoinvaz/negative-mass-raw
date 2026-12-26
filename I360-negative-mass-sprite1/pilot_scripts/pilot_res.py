import sys, json, time, os
sys.dont_write_bytecode = True
CLD = os.path.expanduser("~/cld360")
sys.path.insert(0, CLD + "/solver/inner_stokes")
import numpy as np
import hier_nb as HN
import hier as H
d = json.load(open(CLD + "/solver/proof/data/M7_zero_mp.json"))
x = np.array([float(v) for v in d["zero"]])
print("x", [repr(v) for v in x])
h = HN.LazyHier(7, 0.15, top=3, verbose=1)
h.predict, h.tol, h.fasttrial, h.floorstop, h.floor_max, h.schur = False, 0.0, False, True, float("inf"), True
h.approach, h.polish = {}, {}
for nu in range(5, 8, 2): h.mode[nu] = "top"
t0 = time.time()
r = h.res_raw(x)
print("raw res at mp zero (all polish, xi1 0.15)", r.tolist(), f"{time.time()-t0:.1f}s")
