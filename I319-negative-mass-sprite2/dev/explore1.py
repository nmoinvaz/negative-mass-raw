import numpy as np
from load22 import *
rows = members()
print("name  t_dep  g1  rth-1  rdot  rms | near-dep rows: t, v, f, l, rms_m")
T=[]
for nm,e,mem,sp in rows:
    td=mem["t_dep"]; rr=e["m"]["rows"]
    near=[x for x in rr if abs(x["t"]-td)<=0.5]
    rms=max(x["rms_m"] for x in near)
    T.append((nm,td,mem["g1"],mem["r_th"],sp,rms))
    print(f"{nm:6s} {td:6.3f} {mem['g1']:.5f} {mem['r_th']-1:+.5f} {sp:+.3e} {rms:.2e} | "+"; ".join(f"{x['t']:.2f} v{x['v']:+.1e} f{x['f']:+.1e} l{x['l']:+.1e} {x['rms_m']:.1e}" for x in near))
