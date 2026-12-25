import sys, json, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
x = json.load(open(os.path.expanduser("~/raw360/r/I34-mac/bg_M3_run01.json")))["x"]
st = M7.Comb(3, x, "test", "odd", [], None)
sd = st.seeds(-1.0)
R=0.2; rt=1e-12
out = st.traj(sd, np.eye(st.nt)[:2], [R], rt)
a = st.last_bg[R]
st2 = M7.Comb(3, x, "test", "odd", [], None)
sd2 = st2.seeds(0.0)
Y = sd2["Yb"]
Y = st2.integrate(Y, "ray", sd2["r0"], R, sd2["phi"], rt)
Ye = st2.integrate(Y, "arc", sd2["phi"], 0.0, R, rt)
print("bg end states equal:", np.array_equal(a, Ye), np.abs(a-Ye).max()/np.abs(Ye).max())
print("seeds Yb equal", np.array_equal(sd["Yb"], sd2["Yb"]))
