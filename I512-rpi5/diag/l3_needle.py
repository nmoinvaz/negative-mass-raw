"""D samples of the l = 3 determinant around #505's unpolished upper zero at alpha_0 = 1.30 (diagnostic of #512, not of record).
Usage: l3_needle.py OUT.json.  Writes every sample (s, D) and prints |D|, arg D along the two axes through the start, and the repeat noise of D at the start."""
import json, os, sys, time
out = sys.argv[1]
sys.argv = sys.argv[:1]
import compact_polar_dilute512 as D
F, CP = D.F, D.CP
rec = json.load(open(os.path.expanduser("~/Source/negative-mass-raw/I505-rpi5/runs/l3_hi.json")))["rec"]
z0 = complex(*rec["s"])
F.ensure_star(1.30)
st, ac = CP.make_star(F.spec_of(1.30, None), 1e-10)
P = CP.problem(st, 3, rtol=CP.RTOL, phi_cut=CP.PHICUT)
pts = [("c0", z0), ("c1", z0), ("c2", z0 * (1 + 1e-12))]
for d in (1e-7, 3e-7, 1e-6, 3e-6, 1e-5, 3e-5, 1e-4, 1e-3, 1e-2):
    for sg in (1, -1):
        pts.append((f"re{sg * d:+.0e}", z0 + sg * d))
        pts.append((f"im{sg * d:+.0e}", z0 + 1j * sg * d))
res = []
for name, s in pts:
    t = time.time()
    v = P.D(s)
    res.append(dict(name=name, s=[s.real, s.imag], D=[v.real, v.imag]))
    print(f"{name:>10} s = {s.real:+.9e} {s.imag:+.12f}i  D = {v.real:+.6e} {v.imag:+.6e}i  |D| {abs(v):.4e}  ({time.time() - t:.1f} s)", flush=True)
    json.dump(dict(z0=[z0.real, z0.imag], samples=res), open(out, "w"), indent=1)
