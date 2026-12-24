import sys, os, time, math
sys.dont_write_bytecode=True
sys.path.insert(0, os.path.expanduser('~/w279/notes/black_universe'))
import numpy as np
sys.argv=[sys.argv[0], "--cache="+os.path.expanduser("~/out279/dev/cache_pilot")]
import late_growth as lg
exec(open(os.path.expanduser("~/out279/dev/pilot3.py")).read().split("import sys\nname=")[0].split("import late_growth as lg")[1])
print("==G"); G=show("G",(0.0025,0.00125))
print("==mode"); M=show("mode",(0.01,0.005,0.0025))
print("==R"); R=show("R",(0.01,0.005,0.0025))
# mode exact comparison
for h,c in M.items():
    t,Y=lg.series(c)
    ex=(lg.BETA/2)*np.exp(lg.KAPPA*t)*math.sqrt(2)
    m=(t>=8)&(t<=20)
    print("mode h",h,"max rel err Y/Yex-1 on [8,20]:",np.max(np.abs(Y[m]/ex[m]-1)), "at t=20:",Y[np.argmin(abs(t-20))]/ex[np.argmin(abs(t-20))]-1)
# richardson of R
Rr=lg.rich(R[0.005]["Y"][1],R[0.0025]["Y"][1]); t=R[0.0025]["t"][1]
for x in (4,8,12,16,20): i=np.argmin(abs(t-x)); print("R rich t",x,Rr[i], "raw",R[0.005]["Y"][1][np.argmin(abs(R[0.005]["t"][1]-x))],R[0.0025]["Y"][1][i])
