# structure-only exploration: time perturbed_det symbolic at K=13, print which symbols appear and the T-degree profile
import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i483/notes/warp")
sys.argv = [sys.argv[0]]
import sympy as sp
import conical_closure_ind_k13 as k
ci = k.ci
t0 = time.time()
with k.civ():
    G = ci.series_input(13)
    print("series_input", time.time() - t0, flush=True)
    for key in [(10, 0), (10, 4), (12, 0), (12, 5)]:
        t1 = time.time()
        D2 = k.perturbed_det(G, key)
        p = D2.coeff(key[0] + 6)
        print(key, "val", D2.val, "time %.1f" % (time.time() - t1), "symbols", sorted(map(str, p.free_symbols)), "Tdeg", sp.degree(sp.expand(p), ci.ST) if p != 0 else None, flush=True)
