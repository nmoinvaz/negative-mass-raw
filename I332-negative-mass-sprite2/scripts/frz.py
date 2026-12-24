import os, sys, json
sys.argv=["x","analyze","--raw="+os.path.expanduser("~/raw332/r")]
sys.path.insert(0, os.path.expanduser("~/w332/notes/wormhole_evolution"))
import settled_mass_trajectory as T
import numpy as np
P,B0 = T.S.load("record")
Pk = {1e-2: T.states_real(P,B0,1e-2)}
f = T.B.make_fit(Pk[1e-2], T.FOURTEEN, 1e-2, True, "P3", T.M0)
fz = json.load(open(os.path.expanduser("~/raw332/r/I317-mac/frozen_v3.json")))["fits"]["V3_1e-2"]
print([repr(x) for x in f["co"]]); print([repr(x) for x in fz["co"]])
print([a-b for a,b in zip(f["co"],fz["co"])])
print("m0 in json", fz["m0"], T.E.m0_const(T.H), repr(T.E.r.CRITR["M0"]))
Pv = T.B.apply_offsets(Pk[1e-2], **T.B.offsets_of(Pk[1e-2]["B0"]))
A = T.E.design(T.B.arr(Pv,T.FOURTEEN,"g1"), T.B.arr(Pv,T.FOURTEEN,"rdot"),"P3")
print("cond", np.linalg.cond(A), "svals", np.linalg.svd(A,compute_uv=False))
rng=np.random.default_rng(1)
y = T.B.arr(Pv,T.FOURTEEN,"M")/T.B.arr(Pv,T.FOURTEEN,"rth")-T.M0
co0 = np.linalg.lstsq(A,y,rcond=None)[0]
for rel in (1e-14,1e-12,1e-10):
    d=[]
    for k in range(20):
        yy = y + rng.normal(size=y.shape)*rel*0.2
        d.append(np.max(np.abs(np.linalg.lstsq(A,yy,rcond=None)[0]-co0)))
    print("noise in y", rel*0.2, "coef change max", max(d))
# what M0 shift reproduces the json?
for m0 in (0.223086, E:=T.E.r.CRITR["M0"][0.005]):
    pass
