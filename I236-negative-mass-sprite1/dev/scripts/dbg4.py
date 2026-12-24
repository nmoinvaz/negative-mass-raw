import sys, os, numpy as np, math, time
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe")); sys.argv=[sys.argv[0]]
import bounce_complex as C
mid=sys.argv_extra if False else os.environ.get("MID","B3_q0.09")
C.FD["h0_member"]=float(os.environ.get("H0","0.002")); C.FD["alpha_member"]=float(os.environ.get("AL","0.01"))
prob,bg=C.member_prob(mid)
print(mid,"n1",prob.n1,"xh",bg.xh,"A1",bg.A1,flush=True)
t=time.time()
lev=C.fd_levels(prob,0.5)
for l in lev: print(l["n"],l["E"],round(l["seconds"]),"s",flush=True)
E=[l["E"][0] for l in lev]
for i in range(2):
    print("Richardson",i, math.sqrt(-(4*E[i+1]-E[i])/3), "ref",C.REF_RATE[mid], "unextrap", math.sqrt(-E[i]))
