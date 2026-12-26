# diagnostic: odd f near the boost at M = 5, value and other part
import sys, os
sys.path.insert(0, os.path.expanduser("~/w362/notes/wormhole_next"))
import numpy as np, mu_inf_sectors as T
M = 5
c = T.CSector(M, T.load_x(M), "test", "odd"); c.set_grid(0.2, 1e-12)
for mu in np.arange(-0.12, 0.1201, 0.03):
    v, o = c.real_val(mu); print(f"mu {mu:+.3f} value {v:+.4e} other {o:+.2e} ratio {abs(o/v):.1e}", flush=True)
zs, rej, _ = T.real_zeros(c, -0.12, 0.12, 0.06)
print("clean", zs, "rejected", rej)
