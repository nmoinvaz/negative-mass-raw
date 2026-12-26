import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes as MS
np.set_printoptions(linewidth=250, precision=4)
M=int(sys.argv[1]); rtol=float(sys.argv[2]); lo,hi,n=float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); radii=[float(v) for v in sys.argv[6:]]
if M == 7:
    d = json.load(open(os.path.expanduser("~/cld360/solver/proof/data/M7_zero_mp.json")))
    x = [float(v) for v in d["zero"]]
else: x = json.load(open(os.path.expanduser(f"~/raw360/r/I34-mac/bg_M{M}_run01.json")))["x"]
st = MS.Stokes(M, x, "test", "odd", [], None)
tk=st.tk
def schur(S):
    keep=list(range(len(tk)))
    for nu in range(M,1,-2):
        H=[p for p,i in enumerate(keep) if abs(tk[i])==nu]
        L=[p for p in range(len(keep)) if p not in H]
        S=S[np.ix_(L,L)]-S[np.ix_(L,H)]@np.linalg.solve(S[np.ix_(H,H)],S[np.ix_(H,L)])
        keep=[keep[p] for p in L]
    return S
for mu in np.linspace(lo,hi,n):
    out, info = st.jumps(mu, tuple(radii), rtol)
    row=[]
    for r in radii:
        S=st.demix(out[r][0], r)
        T=S/np.abs(S).max(axis=1)[:,None]
        sc=schur(T); d=np.linalg.det(sc)
        row.append(f"r{r}: det {d.real:+.3e} {d.imag:+.1e}")
    print(f"mu {mu:+.4f} "+" | ".join(row), flush=True)
