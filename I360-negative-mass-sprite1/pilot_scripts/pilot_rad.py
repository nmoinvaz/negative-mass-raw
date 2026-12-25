import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes as MS
np.set_printoptions(linewidth=250, precision=4)
M=int(sys.argv[1]); mu=float(sys.argv[2]); rtol=float(sys.argv[3]); radii=[float(v) for v in sys.argv[4:]]
if M == 7:
    d = json.load(open(os.path.expanduser("~/cld360/solver/proof/data/M7_zero_mp.json")))
    x = [float(v) for v in d["zero"]]
else: x = json.load(open(os.path.expanduser(f"~/raw360/r/I34-mac/bg_M{M}_run01.json")))["x"]
st = MS.Stokes(M, x, "test", "odd", [], None)
t0=time.time()
out, info = st.jumps(mu, tuple(radii), rtol)
print("t", time.time()-t0, flush=True)
tk=st.tk
def schur(S):
    keep=list(range(len(tk)))
    for nu in range(M,1,-2):
        H=[p for p,i in enumerate(keep) if abs(tk[i])==nu]
        L=[p for p in range(len(keep)) if p not in H]
        S=S[np.ix_(L,L)]-S[np.ix_(L,H)]@np.linalg.solve(S[np.ix_(H,H)],S[np.ix_(H,L)])
        keep=[keep[p] for p in L]
    return S
for r in radii:
    S=st.demix(out[r][0], r)
    np.save(f"Sr_M{M}_mu{mu}_{rtol:g}_r{r}.npy", S)
    T=S/np.abs(S).max(axis=1)[:,None]
    sc=schur(T)
    print(r, "svT", np.linalg.svd(T,compute_uv=False)[-3:], "Schur(equil):", np.abs(sc).ravel(), flush=True)
