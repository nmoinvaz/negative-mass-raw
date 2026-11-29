import sys, time
sys.path.insert(0, ".")
import order8_masters_mzv as Z
t = time.time()
VAL, infos = Z.reduce_all(7)
# weight 8: count unknowns, relations, rank (the solver returns early with info when more than zeta(w) stays free)
out, info = Z.solve_weight(8, VAL)
print("weight 8:", info, f"{time.time()-t:.1f}s")
