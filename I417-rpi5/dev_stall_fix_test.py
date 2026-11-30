import sys, os, time, json
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i417/notes/warp"))
mode = sys.argv[1]; sys.argv = [sys.argv[0]]
import conical_params_starts as ps
ps.set_dps(44)
if mode == "checks":
    ps.c_stall_guard(); ps.c_cap_timer(); print(ps.RESULTS)
else:
    U = ps.load_universe(); tab = ps.universe_table(U)
    want = [t for t in tab if float(t["f"]) == -128.0 and str(t["C"]) in ("100000000", "30000000")]
    for t in want:
        t0 = time.time(); r = ps.process_pair(t)
        print(float(t["f"]), t["C"], "etaR", t["etaR"], "secs", r["secs"], "wall", round(time.time() - t0, 1), "steps", r["steps"], "rejected", r["rejected"], "\n   inward_error", r["inward_error"], "\n   eta_stop", r["inward_eta_stop"], flush=True)
        for p in r["points"]: print("   ", p["L"], p["cls"], [round(x, 4) for x in p["r"]], flush=True)
