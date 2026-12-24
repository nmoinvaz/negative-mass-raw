import numpy as np
from load22 import *
rows = members()
for nm,e,mem,sp in rows:
    td=mem["t_dep"]; rr=e["m"]["rows"]
    out=[]
    for x in rr:
        if abs(x["t"]-td)<=1.01:
            sd=m.speed_at(e["loc"], x["t"])
            out.append(f"t{x['t']:.2f} rd{sd:+.2e} g1 {x['g1_m']:.4f} rms{x['rms_m']:.2e} R{x['rms_m']/(abs(sd)*abs(x['g1_m'])+1e-30):.2f}")
    print(f"{nm:6s} tdep {td:.2f} | "+" | ".join(out))
