# Compares the chain of D = 6, h = 0.0025, delta = 1e-8 with dxp = 18 (dev/dxp18_ctl) against pass 1's (dxp = 14): every array of series.npz, bit for bit, and the summaries.
import json, os, sys
import numpy as np
raw = os.path.expanduser("~/Source/negative-mass-raw/I298-dh610/dev")
a = dict(np.load(raw + "/pass1/D6_G_k1/e8/chain/series.npz"))
b = dict(np.load(raw + "/dxp18_ctl/D6_G_k1/e8/chain/series.npz"))
ia = json.load(open(raw + "/pass1/D6_G_k1/e8/chain/summary.json"))
ib = json.load(open(raw + "/dxp18_ctl/D6_G_k1/e8/chain/summary.json"))
same = {k: bool(np.array_equal(a[k], b[k])) if a[k].shape == b[k].shape else False for k in a}
print("keys equal:", sorted(a) == sorted(b), "; arrays bitwise equal:", all(same.values()), same)
print("lengths", {k: (a[k].shape, b[k].shape) for k in a if a[k].shape != b[k].shape})
for k in ("status", "Np", "nm0", "Nc", "cols", "F_end", "M_end", "xp1", "levels"):
    print(f"summary {k}: dxp 14 {ia.get(k)}, dxp 18 {ib.get(k)}")
sys.exit(0 if all(same.values()) and sorted(a) == sorted(b) else 1)
