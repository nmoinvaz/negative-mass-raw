import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes as MS
M = int(sys.argv[1]); mu=float(sys.argv[2]); r1=float(sys.argv[3]); rtol=float(sys.argv[4])
if M == 7:
    d = json.load(open(os.path.expanduser("~/cld360/solver/proof/data/M7_zero_mp.json")))
    x = [float(v) for v in d["zero"]]
else: x = json.load(open(os.path.expanduser(f"~/raw360/r/I34-mac/bg_M{M}_run01.json")))["x"]
st = MS.Stokes(M, x, "test", "odd", [], None)
out, info = st.jumps(mu, (r1,), rtol)
Jm, Dt = out[r1]
S = st.demix(Jm, r1)
np.set_printoptions(linewidth=250, precision=1)
print("harmonics", st.tk)
print("log10|J raw| rows=harmonic, cols=seed"); print(np.log10(np.abs(Jm)+1e-300))
print("log10|S|"); print(np.log10(np.abs(S)+1e-300))
np.save(f"S_M{M}_mu{mu}_r{r1}_{rtol:g}.npy", S)
