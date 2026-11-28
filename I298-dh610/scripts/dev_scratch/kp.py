import os, sys, numpy as np
sys.path.insert(0, "/home/nathan/Source/negative-mass-i298/notes/wormhole_evolution")
raw = os.path.expanduser("~/Source/negative-mass-raw")
def kp(path):
    s = dict(np.load(path))
    v, F, r = s["xp"], s["F"], s["r"]
    m = v > v[-1] - 1.0
    c = np.polyfit(v[m], np.log(F[m]), 1)
    return c[0], float(r[m].mean()), float(s["M"][m].mean())
for tag in sys.argv[1:]:
    p = f"{raw}/{tag}/chain/series.npz" if "pass1" in tag or "pilot" in tag else f"{raw}/I246-dh610/runs/{tag}/series.npz"
    print(tag, "kp %.3f r_AH %.4f M %.5f" % kp(p))
