# D = 6, delta = 1e-11: pass 1's chain (dxp = 14, ended 'columns exhausted' at e^{-f} = 3.4e8) against dev/pass1b's (dxp = 18, reaches the limit): is the first a bit-identical prefix of the second?
import json, os
import numpy as np
raw = os.path.expanduser("~/Source/negative-mass-raw/I298-dh610/dev")
for k in (1, 2):
    a = dict(np.load(f"{raw}/pass1/D6_G_k{k}/e11/chain/series.npz"))
    b = dict(np.load(f"{raw}/pass1b/D6_G_k{k}/e11/chain/series.npz"))
    n = len(a["xp"])
    pref = {key: bool(np.array_equal(a[key], b[key][:n])) if a[key].ndim == 1 else None for key in a}
    print(f"k = {k}: columns dxp 14 {n}, dxp 18 {len(b['xp'])}; 1-d arrays equal on the common prefix: {all(v for v in pref.values() if v is not None)}; "
          f"first differing keys {[key for key, v in pref.items() if v is False]}")
