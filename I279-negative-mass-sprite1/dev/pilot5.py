import sys, os, time, math
sys.dont_write_bytecode=True
sys.path.insert(0, os.path.expanduser('~/w279/notes/black_universe'))
import numpy as np
sys.argv=[sys.argv[0], "--cache="+os.path.expanduser("~/out279/dev/cache_pilot")]
import late_growth as lg
k=lg.KAPPA
# T2
for h in (0.005,0.0025):
    J=int(round(lg.ALPHA/h)); ray=np.zeros((3,J+1))
    for kk in range(J+1): ray[:,kk]=lg.gauge_at(lg.ALPHA,(kk-J)*h)
    su=lg.lin.Setup(-1.0,h,lg.PMAX,{},rho_c=1.0,sig_star=lg.SS); Ns=su.Ns
    sig=np.arange(Ns+1)*h
    UL=lg.transfer_rayA(ray,J,h,sig)
    ex=np.array([lg.gauge_at(1.0,float(lg.U_of_sig(s))) for s in sig]).T
    # exclude the sliver U>0? compare all nodes with U<=0
    m=sig<=lg.SS
    print("T2a h",h,[float(np.max(np.abs(UL[q,m]-ex[q,m]))/np.max(np.abs(ex[q,m]))) for q in range(3)])
    sel=[i for i in range(Ns+1) if lg.U_of_sig(sig[i])<=-0.05]
    dd=np.array([lg.gauge_psig(0.0,sig[i]) for i in sel]).T
    print("T2b h",h,[float(np.max(np.abs(UL[q,sel]-dd[q]))/np.max(np.abs(dd[q]))) for q in range(3)], "scale",[float(np.max(np.abs(dd[q]))) for q in range(3)])
# T4
for nm in ("G","R"):
    for h in (0.005,0.0025):
        print("T4",nm,h,lg.kmarch_zero_line(lg.datum_fn(nm),h))
