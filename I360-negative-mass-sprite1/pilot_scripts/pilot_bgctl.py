import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
import hier as H
np.set_printoptions(linewidth=220, precision=4)
M=7; R=0.15
d = json.load(open(M7.ZERO_MP)); x = [float(v) for v in d["zero"]]
st = M7.Comb(M, x, "test", "odd", [], None)
t0=time.time(); r = st.bg_residual([R], 1e-12)[R]; print("mine", r, f"{time.time()-t0:.1f}s")
t0=time.time(); r2 = H.demixed_multi(np.array(x), M, [R])[R]; print("CLD ", r2, f"{time.time()-t0:.1f}s")
print("max |diff| over levels 3..7 :", np.abs(r[2:]-r2[2:]).max(), " rel to |r|:", np.abs(r[2:]-r2[2:]).max()/np.abs(r2[2:]).max())
