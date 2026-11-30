import sys, os
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i417/notes/warp"))
import conical_params_starts as ps
mp = ps.mp
ps.set_dps(44)
U = ps.load_universe(); tab = ps.universe_table(U)
sample = ps.sample_pairs(tab)
for t in sample: print("sample", float(t["f"]), float(t["C"]), t["etaR"], t["Ls"])
sub = sample + tab[::56]
n = 0
for t in sub:
    for r in U[t["key"]]:
        L = r["L"]; mine = ps.start_rung(t["f"], t["C"])
        if mine != L:
            n += 1
            if n <= 12:
                res = [mp.nstr(ps.n_resid(*ps.ser_state(t["f"], t["C"], x), x), 3) for x in ps.LADDER]
                print(float(t["f"]), float(t["C"]), "stored", L, "resid", r["resid"], "file", r["file"], "mine", mine, "resids mine", res, "stored resids", r["resids"])
