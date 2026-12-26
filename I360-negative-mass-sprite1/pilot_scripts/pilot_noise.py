import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
M=7; R=0.15; rtol=1e-12
x = json.load(open(sys.argv[1]))["x"]
st = M7.Comb(M, x, "test", "odd", [], None)
S = M7.Schur(st, {1:R,3:R,5:R,7:R}, True, rtol)
sd = st.seeds(0.0)
nt = st.nt
# same background, perturbed test-field start: scale seeds by (1 + 1e-9 e_i) pattern -> change roundoff of the test integration only
rng = np.random.default_rng(int(sys.argv[2]))
orig = st.traj
def traj(sd_, A, radii, rt):
    A = np.asarray(A, complex) * (1 + 1e-13*int(sys.argv[2]))
    return orig(sd_, A, radii, rt)
st.traj = traj
f, info = S.evaluate_raw(0.0)
print("seed", sys.argv[2], f"f {f:+.4e}")
