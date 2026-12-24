import os, sys, json, numpy as np
sys.path.insert(0, os.path.expanduser("~/w319/notes/wormhole_evolution"))
import settled_mass_route4 as s4
RAW = os.path.expanduser("~/raw319/r")
s3, r, m, b = s4.s3, s4.r, s4.m, s4.b
s3.RAW_ROOT = RAW; s3.I267 = RAW + "/I267-mac"; s3.I283 = RAW + "/I283-mac"; s3.I266 = RAW + "/I266-mac"
m.I266 = RAW + "/I266-mac"; s4.I295 = RAW + "/I295-mac"; s4.I283 = RAW + "/I283-mac"
H = 0.005
def members():
    rows = []
    R266 = m.load266(H)
    for B_ in (0.0,) + tuple(s3.B_266):
        x = R266[B_]; rows.append((f"B{B_:g}", x["e"], x["mem"], x["speed"]))
    for ee in s3.E_267:
        base = os.path.join(s3.I267, "runs", m.TAG, f"h{H:g}", f"e{ee:g}")
        d = dict(e=ee, h=H, m=json.load(open(base + "/member/member.json")), loc=dict(np.load(base + "/member/locus.npz")))
        mem_ = b.member_at(d, 1e-3, "m")
        rows.append((f"e{ee}", d, mem_, m.speed_at(d["loc"], mem_["t_dep"])))
    for nm_, spec_ in s3.POINTS_283:
        e_ = r.load_point(os.path.join(s3.I283, "runs"), spec_, H); x_ = r.read_point(e_)
        rows.append((nm_, e_, x_["mem"], x_["sp"]))
    for nm_, spec_, _ in s3.POINTS3:
        e_ = r.load_point(os.path.join(s4.I295, "runs"), spec_, H); x_ = r.read_point(e_)
        rows.append((nm_, e_, x_["mem"], x_["sp"]))
    for nm_, spec_, _ in s4.POINTS4:
        e_ = r.load_point(os.path.join(RAW, "I305-mac", "runs"), spec_, H); x_ = r.read_point(e_)
        rows.append((nm_, e_, x_["mem"], x_["sp"]))
    return rows
if __name__ == "__main__":
    rows = members()
    print(len(rows))
    nm, e, mem, sp = rows[-1]
    print(mem)
    print(e["m"].keys())
    for x in e["m"]["rows"][:3]: print({k:(v if not isinstance(v,list) else f"list{len(v)}") for k,v in x.items()})
    print([ (x["t"], x["rms_m"]) for x in e["m"]["rows"]])
    print(e["loc"].keys())
