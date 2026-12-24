import os, sys, json
sys.argv=["x","analyze","--raw="+os.path.expanduser("~/raw332/r")]
sys.path.insert(0, os.path.expanduser("~/w332/notes/wormhole_evolution"))
import settled_mass_trajectory as T
import numpy as np
P,B0 = T.S.load("record")
Pk = {e: T.states_real(P,B0,e) for e in (1e-3,1e-2)}
J = json.load(open(os.path.expanduser("~/raw332/r/I317-mac/frozen_v3.json")))
print(J["inputs_sha256"], T.B.inputs_hash({n:Pk[1e-3][n] for n in (T.REF,)+T.FOURTEEN},{n:Pk[1e-2][n] for n in (T.REF,)+T.FOURTEEN},T.FOURTEEN))
for key, eps, sub, kind in T.B.FITS:
    f = T.B.make_fit(Pk[eps], T.FOURTEEN, eps, sub, kind, T.M0)
    g = J["fits"][key]
    print(key, "dco", max(abs(x-y) for x,y in zip(f["co"],g["co"])), "dins", f["ins_max"]-g["ins_max"], "dloo", f["loo_max"]-g["loo_max"], "ins", g["ins_max"])
