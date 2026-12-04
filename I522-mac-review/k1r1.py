#!/usr/bin/env python3
"""K1 and R1 of this folder's README.    python3 k1r1.py K1 [--mutate=hnext] | R1"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(H, "..", "I522-win", "runs")
MUT = next((a.split("=", 1)[1] for a in sys.argv[2:] if a.startswith("--mutate=")), None)
J = lambda p: json.load(open(p))
HS = ["0.000625", "0.0003125", "0.00015625", "0.000078125", "0.0000390625"]
ok = True
if sys.argv[1] == "K1":
    for c in ("mid", "small"):
        m = J(os.path.join(H, f"K1_{c}_h0.000625.json"))
        w = J(os.path.join(W, f"v_{c}_h{'0.0003125' if MUT == 'hnext' else '0.000625'}.json"))
        d = abs(m["rmin"] - w["rmin"]) / m["target"]
        ok &= d <= 1e-6
        print(f"K1 {c}: rmin Mac {m['rmin']:.12f}, laptop {w['rmin']:.12f} (h {w['h']}), |diff| / 2 M1 = {d:.2e} (bar 1e-6); x_c diff {m['x_c'] - w['x_c']:+.1e}")
    print(f"K1 {'PASS' if ok else 'FAIL'}" + (f" (mutation {MUT})" if MUT else ""))
else:
    print("R1 case h: bias (rmin - 2 M1) / 2 M1, last zoom change / bias, x+ of the least radius (dust ends at 3.5)")
    for c in ("mid", "small"):
        for h in HS:
            j = J(os.path.join(W, f"v_{c}_h{h}.json"))
            b = j["rmin"] - j["target"]
            print(f"R1 {c:5s} {h:>12s}: {b / j['target']:+.3e}, {(j['rmin_seq'][-1] - j['rmin_seq'][-2]) / b:+.1e}, {j['xpmin_seq'][-1]:.4f}")
sys.exit(0 if ok else 1)
