import sys, time, os
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i372/notes/warp"))
sys.argv = [sys.argv[0], "--sercache=/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/b0ab973f-1b44-4a95-95bc-dd827f13f4f8/scratchpad/ser13.txt"]
import mpmath as mp, sympy as sp
import conical_actual_ind as ca
mp.mp.dps = 40
pr = ca.PAIRS[0]
co = ca.coeffs(pr[0], pr[1], 13)
G, p, q = ca.start_jets(co, 1000)
nu = mp.mpf(1)/1000
t0 = time.time()
for _ in range(20): qr = ca.REAL.q_root(G, p, nu)
print("q root", qr, "reld", abs(qr-q)/abs(q), "time per", (time.time()-t0)/20)
import cProfile, pstats
cProfile.run("for _ in range(5): ca.REAL.q_root(G, p, nu)", "prof.out")
pstats.Stats("prof.out").sort_stats("cumtime").print_stats(8)
