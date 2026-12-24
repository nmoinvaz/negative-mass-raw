import sys, os, numpy as np, math
sys.path.insert(0, os.path.expanduser("~/w319/notes/wormhole_evolution"))
import fitq_rms as F
F.set_raw(F.RAW_DEFAULT)
mems=F.training_members(F.RAW_DEFAULT)
orig=F.m.speed_at
for lag in (0.0,0.25,0.5,0.75,1.0,-0.25,-0.5):
    F.m.speed_at=lambda loc,t,lag=lag: orig(loc,t-lag)
    data=F.asym_data(mems)
    c=F.fit_c(data)
    ins={k:F.factor(F.predict(data[k][0],c),data[k][1]) for k in data}
    loo={k:F.factor(F.predict(data[k][0],F.fit_c(data,excl=(k,))),data[k][1]) for k in data}
    print(f"lag {lag:+.2f} c {c} in-sample max {max(ins.values()):.2f} ({max(ins,key=ins.get)}), n<=1.5 {sum(v<=1.5 for v in ins.values())}, LOO max {max(loo.values()):.2f} ({max(loo,key=loo.get)})",flush=True)
