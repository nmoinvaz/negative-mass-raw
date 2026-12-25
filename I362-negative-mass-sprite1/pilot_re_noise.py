# pilot: conjugate mismatch at Re mu = 1, 3, 6 and Im mu = 0.5, 2, 3.5 (not a run of record)
import sys, os
sys.path.insert(0, os.path.expanduser("~/w362/notes/wormhole_next"))
import numpy as np, mu_inf_sectors as T
M = int(sys.argv[1]); par = sys.argv[2]; kmax = None if sys.argv[3] == "-" else int(sys.argv[3])
st = T.CSector(M, T.load_x(M), "test", par, (), kmax)
for x in (-0.3, 1.0, 3.0, 6.0):
    for y in (0.5, 2.0, 3.5):
        z = complex(x, y); print(f"mu {x:+.1f}{y:+.1f}i mismatch {st.mismatch(z):.1e} log|f| {st.pair(z)[1]:.1f}", flush=True)
