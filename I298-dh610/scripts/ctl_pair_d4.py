# Control: the pair job path of settled_mass_delta_d56 (member_cmd, ND = 2) rerun at D = 4, h = 0.02, delta = 1e-8 from #267's p*_h, against #267's stored pair and member rows.
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i298/notes/wormhole_evolution"))
import settled_mass_delta_d56 as dd
out = sys.argv[1]
src = os.path.expanduser("~/Source/negative-mass-raw/I267-mac/runs/G_B0.1/h0.02")
ps = json.load(open(src + "/pstar/summary.json"))
pdir = os.path.join(out, "pstar")
os.makedirs(os.path.join(pdir, "G_B0.1", "h0.02", "pstar"), exist_ok=True)
json.dump(dict(h=0.02, ps=ps["ps"]), open(os.path.join(pdir, "pstar_D4_G_k0.json"), "w"))
json.dump(dict(h=0.02, ps=ps["ps"]), open(os.path.join(pdir, "G_B0.1", "h0.02", "pstar", "summary.json"), "w"))
dd.member_cmd(2, 0, 8, os.path.join(out, "member"), pdir)
a = dict(np.load(os.path.join(out, "member", "locus.npz")))
b_ = dict(np.load(src + "/e8/member/locus.npz"))
same = all(np.array_equal(a[k], b_[k]) for k in b_)
print("locus.npz bitwise equal to #267's (it was run on the Mac, aarch64; this is x86-64):", same, "; keys", sorted(b_))
ma = dd.member_reading(os.path.join(out, "member"), 0.02, 2)
mb = dd.member_reading(src + "/e8/member", 0.02, 2)
print("reading new", ma)
print("reading #267", mb)
d = dict(t_dep=abs(ma["t_dep"] - mb["t_dep"]), r_th=abs(ma["r_th"] / mb["r_th"] - 1), g1=abs(ma["g1"] / mb["g1"] - 1))
print("differences (t_dep absolute, r_th and g1 relative):", d)
# criterion (declared before the runs of record): the same code on another machine agrees to 1e-4 in t_dep and 1e-6 in r_th and gamma_1
ok = d["t_dep"] <= 1e-4 and d["r_th"] <= 1e-6 and d["g1"] <= 1e-6
print("CONTROL", "pass" if ok else "FAIL")
sys.exit(0 if ok else 1)
