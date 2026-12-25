# pilot: phase of g along the right edge Re mu = 1 at fine spacing (not a run of record)
import sys, os
sys.path.insert(0, os.path.expanduser("~/w362/notes/wormhole_next"))
import numpy as np, mu_inf_sectors as T
M = int(sys.argv[1]); par = sys.argv[2]; kmax = int(sys.argv[3]) if len(sys.argv) > 3 else None
st = T.CSector(M, T.load_x(M), "test", par, (), kmax)
h = 1.5 * st.w
ys = np.arange(0, h + 1e-9, 0.1)
prev = None; tot = 0.0
for y in ys:
    z = complex(1.0, y); g = st.g(z); ph, la, pb, lb = st.pair(z)
    raw = np.angle(ph)
    d = 0 if prev is None else np.angle(g/prev)
    tot += d; prev = g
    print(f"y {y:5.2f} arg g {np.angle(g):+.3f} step {d:+.3f} cum {tot:+.3f} log|f| {la:.2f} mism {st.mismatch(z):.1e}", flush=True)
