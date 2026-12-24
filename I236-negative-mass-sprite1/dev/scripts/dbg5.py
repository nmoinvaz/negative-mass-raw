import sys, os, numpy as np, math, time
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe")); sys.argv=[sys.argv[0]]
import bounce_complex as C
mid=os.environ.get("MID","S_m0.6")
C.FD["h0_member"]=float(os.environ.get("H0","0.02")); C.FD["alpha_member"]=float(os.environ.get("AL","0.03"))
prob,bg=C.member_prob(mid)
print(mid,"n1",prob.n1,"xh",bg.xh,"A1",bg.A1,flush=True)
lev=C.fd_levels(prob,0.0)
for l in lev: print(l["n"],l["E"],round(l["seconds"]),"s",flush=True)
E=[l["E"][0] for l in lev]
for i in range(2):
    print("Richardson",i, math.sqrt(-(4*E[i+1]-E[i])/3), "ref",C.REF_RATE[mid], "rel", math.sqrt(-(4*E[i+1]-E[i])/3)/C.REF_RATE[mid]-1, "unextrap", math.sqrt(-E[i]))
