import sys, os, numpy as np, math, time
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe")); sys.argv=[sys.argv[0]]
import bounce_complex as C
C.FD["ERANGE"]=(-1.0,-1e-9)
C.SHIFTS[:]=[-0.5,-0.1,-0.01]
for k in (0.5,0.1,0.03):
    X=40/k
    for h0 in (0.02,0.005):
        prob=C.Prob("x", C.sinh_pole_ev(k), 0.0, -X, X, 1, 1, pole=0.0, h0=h0, alpha=0.03)
        lev=C.fd_levels(prob, 0.5)
        print("k",k,"h0",h0,"exact",-k*k,[(l["n"],["%.6g"%e for e in l["E"]]) for l in lev], flush=True)
