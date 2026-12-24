import numpy as np
from load22 import *
rows = members()
print("member: rms_at | window rows (t, rd, g1, rms) | pred_i=|rd|g1 ; ratios: rms_at/max_i pred_i ; rms_at/(|rd(tdep)| g1) ; rms_at/|rd(tdep)|")
for nm,e,mem,sp in rows:
    td=mem["t_dep"]; w=[x for x in e["m"]["rows"] if abs(x["t"]-td)<=0.5]
    ra=max(x["rms_m"] for x in w)
    pr=[abs(m.speed_at(e["loc"],x["t"]))*abs(x["g1_m"]) for x in w]
    print(f"{nm:6s} {ra:.2e} nwin {len(w)} win-max pred {max(pr):.2e} ratio {ra/max(pr):.2f} | at-dep pred {abs(sp)*abs(mem['g1']):.2e} ratio {ra/(abs(sp)*abs(mem['g1'])+1e-30):.2f} | g1 {mem['g1']:.4f}")
