import sys, os, numpy as np, math, time
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe")); sys.argv=[sys.argv[0]]
import bounce_complex as C
k=float(os.environ["K"]); al=float(os.environ["AL"]); h0=float(os.environ.get("H0","0.002"))
X=30/1e-3
prob=C.Prob("P-B3", C.sinh_pole_ev(k), 0.0, -X, X, 1, 1, pole=0.0, h0=h0, alpha=al)
t=time.time()
lev=C.fd_levels(prob, 0.5, mult=(1,2,4))
E=[l["E"][0] for l in lev]
print("k",k,"alpha",al,"n1",prob.n1,[(l["n"],"%.10g"%l["E"][0],len(l["E"])) for l in lev], round(time.time()-t),"s")
for i in range(2):
    R=(4*E[i+1]-E[i])/3
    print("Richardson",i,"W",math.sqrt(-R),"rel",math.sqrt(-R)/k-1,"unextrap rel",math.sqrt(-E[i])/k-1)
