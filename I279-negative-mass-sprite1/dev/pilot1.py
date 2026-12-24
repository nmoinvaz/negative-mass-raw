import sys, os, time, math
sys.dont_write_bytecode=True
sys.path.insert(0, os.path.expanduser('~/w279/notes/black_universe'))
import numpy as np
import late_growth as lg
t0=time.time()
d=lg.fs.G_datum(); print("G datum", d.c2, time.time()-t0, flush=True)
pts=[(0.3,0.4),(1.0,5.0),(2.0,12.0),(5.0,15.0),(8.0,15.9),(3.0,16.0),(0.0,3.0),(14.0,16.0),(10,2)]
print("T1", lg.jets_compare(pts))
for h in (0.01,0.005):
    t0=time.time()
    c=lg.run_case("G",h)
    t,Y=lg.series(c)
    print("h",h,"wall",c["wall"], "cA",c["cA"],"cB",c["cB"],"rayA scale",c["rayA_scale"])
    c1,c2,res=lg.jh_c2(c["Yh"],c["p"])
    print(" c1 c2",c1,c2,"rel to 258",(c2-lg.C2_258)/lg.C2_258, "res",res)
    r=lg.reader(t,Y); print(" reader",r, "kappa",lg.KAPPA)
    print(" Y at t=8,12,16,20:",[Y[np.argmin(abs(t-x))] for x in (8,12,16,20)])
