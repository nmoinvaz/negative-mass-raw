import sys, os, time, math
sys.dont_write_bytecode=True
sys.path.insert(0, os.path.expanduser('~/w279/notes/black_universe'))
import numpy as np
sys.argv=[sys.argv[0], "--cache="+os.path.expanduser("~/out279/dev/cache_pilot")]
import late_growth as lg
k=lg.KAPPA
def show(name, hl):
    cs={h: lg.run_case(name,h) for h in hl}
    for h in hl:
        c=cs[h]; t,Y=lg.series(c); p=c["p"]
        c1,c2,res=lg.jh_c2(c["Yh"],p)
        print(name,"h",h,"c1",c1,"c2",c2,"res",res,"cA",c["cA"][0])
        sel=lambda x: np.argmin(abs(t-x))
        print("   Y(t=4,8,12,16,20):",[float(Y[sel(x)]) for x in (4,8,12,16,20)])
        co,r=lg.fit3(t[(t>=8)&(t<=20)],Y[(t>=8)&(t<=20)],k,weighted=False); print("   fit(a,b,d) lam=kappa [8,20] unweighted:",co)
        if name in ("G","mode"): print("   reader",lg.reader(t,Y))
    return cs
import sys
name=sys.argv[1] if len(sys.argv)>1 else "R"
G=show("G",(0.01,0.005,0.0025,0.00125)) if os.path.exists(os.path.expanduser("~/out279/dev/cache_pilot/G_0.01.npz")) else show("G",(0.0025,0.00125))
