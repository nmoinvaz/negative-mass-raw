import sys, os, numpy as np, math, time
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe")); sys.argv=[sys.argv[0]]
import bounce_complex as C
X=3e4
for h0,al in [(1e-3,0.01)]:
    prob=C.Prob("P-B3", C.sinh_pole_ev(0.01), 0.0, -X, X, 1, 1, pole=0.0, h0=h0, alpha=al)
    t=time.time()
    lev=C.fd_levels(prob, 0.5, mult=(1,2,4))
    E=[l["E"][0] for l in lev]
    print(h0,al,"n1",prob.n1,[ (l["n"],["%.9g"%e for e in l["E"]]) for l in lev], round(time.time()-t),"s", flush=True)
    R12=(4*E[1]-E[0])/3; R23=(4*E[2]-E[1])/3
    print("Richardson E:",R12,R23,"W",math.sqrt(-R12),math.sqrt(-R23),"exact 0.01")
