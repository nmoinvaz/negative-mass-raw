import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes as MS
np.set_printoptions(linewidth=250, precision=3)
M=7; mu=-1.0; rtol=1e-13; radii=(0.1,0.11)
d = json.load(open(os.path.expanduser("~/cld360/solver/proof/data/M7_zero_mp.json")))
x0 = np.array([float(v) for v in d["zero"]])
tk=np.array([-7,-5,-3,-1,1,3,5,7])
def schur(S):
    keep=list(range(len(tk)))
    for nu in range(M,1,-2):
        H=[p for p,i in enumerate(keep) if abs(tk[i])==nu]
        L=[p for p in range(len(keep)) if p not in H]
        S=S[np.ix_(L,L)]-S[np.ix_(L,H)]@np.linalg.solve(S[np.ix_(H,H)],S[np.ix_(H,L)])
        keep=[keep[p] for p in L]
    return S
def run(x, rt=rtol):
    st = MS.Stokes(M, list(x), "test", "odd", [], None)
    out, info = st.jumps(mu, radii, rt)
    res=[]
    for r in radii:
        S=st.demix(out[r][0], r); T=S/np.abs(S).max(axis=1)[:,None]
        res.append(schur(T))
    return res
base=run(x0)
print("base", [np.abs(b).ravel() for b in base])
for name,k in (("B7",6),("C7",7),("B5",4),("C5",5),("B3",2)):
    x=x0.copy(); x[k]=np.nextafter(x[k], 1.0)
    r=run(x)
    print(name, "+1ulp  |dSchur|/|Schur|:", [float(np.abs(a-b).max()/np.abs(b).max()) for a,b in zip(r,base)], flush=True)
r=run(x0, 1.1e-13); print("rtol 1.1e-13:", [float(np.abs(a-b).max()/np.abs(b).max()) for a,b in zip(r,base)])
r=run(x0, 5e-14); print("rtol 5e-14:", [float(np.abs(a-b).max()/np.abs(b).max()) for a,b in zip(r,base)])
