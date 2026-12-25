import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes as MS
d = json.load(open(os.path.expanduser("~/cld360/solver/proof/data/M7_zero_mp.json")))
x = [float(v) for v in d["zero"]]
M = int(sys.argv[1]); 
if M != 7: x = json.load(open(sys.argv[2]))["x"]
st = MS.Stokes(M, x, "test", "odd", [], None)
print("r0", st.r0_for(), "nt", st.nt, "nb", st.nb, flush=True)
for mu in [float(v) for v in sys.argv[3:]]:
    t0 = time.time()
    v, off, sv, info = st.det(mu, 0.2, 1e-12)
    print(f"mu {mu:+.4f} det {v:+.4e} other {off:+.2e} sv {sv.min():.2e}..{sv.max():.2e} info {info} nfev {st.nfev} {time.time()-t0:.1f}s", flush=True)
