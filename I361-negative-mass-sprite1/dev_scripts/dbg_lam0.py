import sys, os, time, numpy as np
sys.path.insert(0, os.path.expanduser("~/w361/notes/wormhole_next"))
import mu_first_order as m
M=3; x=m.load_bg(M); c=m.Ctx(M,x,0.2,1e-12)
o=c.omega1(); print("w1",o["omega1"],flush=True)
t=time.time(); S,dS,a=c.smatrix(0.0, False); print("smatrix(0)",time.time()-t, c.hist, flush=True)
t=time.time(); sh=c.shift(0.0,S,a,False,o["dx"]); print("shift",time.time()-t, sh["lam1"], sh["defl"], flush=True)
