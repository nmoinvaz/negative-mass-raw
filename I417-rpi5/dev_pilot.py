import sys, os, time, json
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i417/notes/warp"))
import conical_params_starts as ps
ps.set_dps(44)
U = ps.load_universe(); tab = ps.universe_table(U)
big = sorted(tab, key=lambda t: -t["etaR"])
want = [big[0], big[4], big[40], big[300]]
for t in want:
    t0 = time.time()
    r = ps.process_pair(t)
    print(float(t["f"]), float(t["C"]), "etaR", t["etaR"], "Ls", t["Ls"], "secs", r["secs"], "iters", r["germ_iters"], "evals", r["evals"], "steps", r["steps"], "resG", r["resG"], "resc", r["resc"], "err", r["inward_error"], flush=True)
    for p in r["points"]: print("   ", p["L"], p["cls"], "r", [round(x, 4) for x in p["r"]], "nser", p["nser"], "dC", p["dC"], flush=True)
