#!/usr/bin/env python3
"""Diagnostic (not a declared check), written after the track of record was read: where Im s1 meets the edges of the
decaying-plane method. Reads runs/down_s1.json only; evaluates no D.   Usage: diag_threshold.py [TRACK_JSON]
Edges per star: 1 - w (the branch point s = i (1 - w) of k_- = sqrt(1 + (s + i w)^2), where Re k_- -> 0), the window
0.88 (1 - w) (#505's WIN_IM, capped at 0.5), and 0.23 (the top edge of #5's boxes and of the sweep region)."""
import json, sys, os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
tr = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "runs", "down_s1.json")))
acc = [a for a in tr["attempts"] if a.get("ok")]
rej = [a for a in tr["attempts"] if not a.get("ok")]
print("accepted stars (alpha_0, w, 1 - w, window, Re s, Im s, Im s / (1 - w), Im s / window):")
for a in acc:
    w = a["ident"]["w"]
    print(f"  {a['alpha']:.4f}  w {w:.6f}  1-w {1 - w:.6f}  window {a['wim']:.6f}  Re {a['s'][0]:+.4e}  Im {a['s'][1]:.6f}  "
          f"{a['s'][1] / (1 - w):.4f}  {a['s'][1] / a['wim']:.4f}")
print("rejected or given-up attempts (alpha_0, w, 1 - w, window, status, reason, found s, guess start_err):")
for a in rej:
    w = a["ident"]["w"]
    print(f"  {a['alpha']:.4f}  w {w:.6f}  1-w {1 - w:.6f}  window {a['wim']:.6f}  {a['status']}/{a['reason']}  "
          f"s {a['s'][0]:+.4e} {a['s'][1]:+.6f}i  start_err {a['start_err']:.3e}")
# quadratic predictor through the last three accepted stars in tracking order (as the track used it);
# w(alpha) interpolated through the idents of the tracked stars (cubic, used only inside their range 1.0125 .. 1.0575)
al_t = np.array([a["alpha"] for a in acc]); ims_t = np.array([a["s"][1] for a in acc]); res_t = np.array([a["s"][0] for a in acc])
ws = {a["alpha"]: a["ident"]["w"] for a in tr["attempts"]}
ka = np.array(sorted(ws)); kw = np.array([ws[k] for k in ka])
cw = np.polyfit(ka, kw, 3)
W_C = 0.7603                       # the dilute star's w, quoted from #512 (alpha_c = 1.0095759485); not fitted
pim = np.polyfit(al_t[-3:], ims_t[-3:], 2); pre = np.polyfit(al_t[-3:], res_t[-3:], 2)
print(f"\nquadratic predictor through the last three accepted stars {[float(x) for x in al_t[-3:]]}")
print("alpha_0       predicted Re s   predicted Im s   1 - w     window 0.88 (1 - w)   Im - (1 - w)   Im - window")
for x in (1.0200, 1.0175, 1.0150, 1.0125, 1.0095759485):
    wx = W_C if x < 1.0125 else (ws[x] if x in ws else np.polyval(cw, x))
    im = np.polyval(pim, x)
    print(f"  {x:.10g}  {np.polyval(pre, x):+.4e}  {im:.6f}  {1 - wx:.6f}  {0.88 * (1 - wx):.6f}  {im - (1 - wx):+.6f}  {im - 0.88 * (1 - wx):+.6f}")
f1 = lambda x: np.polyval(pim, x) - (1 - np.polyval(cw, x))
f2 = lambda x: np.polyval(pim, x) - 0.88 * (1 - np.polyval(cw, x))
for name, f in (("Im s = 1 - w", f1), ("Im s = window 0.88 (1 - w)", f2)):
    xs = np.linspace(1.0125, 1.0200, 3001); v = np.array([f(x) for x in xs])
    k = np.where(np.sign(v[:-1]) != np.sign(v[1:]))[0]
    print(f"the predictor curve meets {name} at alpha_0 = " + (", ".join(f"{xs[i]:.4f}" for i in k) if len(k) else "(no crossing in [1.0125, 1.02])"))
# the accepted Im s against 0.23 (linear interpolation between the two accepted stars that straddle it)
o = np.argsort(al_t); al, ims = al_t[o], ims_t[o]
for i in range(len(al) - 1):
    if (ims[i] - 0.23) * (ims[i + 1] - 0.23) < 0:
        a0, a1, y0, y1 = al[i], al[i + 1], ims[i], ims[i + 1]
        print(f"accepted Im s crosses 0.23 between alpha_0 = {a0:.4f} (Im {y0:.6f}) and {a1:.4f} (Im {y1:.6f}); linear interpolation {a0 + (0.23 - y0) * (a1 - a0) / (y1 - y0):.4f}")
# scalar decay: Re k_- of the tracked root and of the 1.0125 guess, and the fixed start radius R_s - r_m = 40 / Re k_- that winding2 uses
print("\nRe k_-(s) = Re sqrt(1 + (s + i w)^2) at the accepted roots and at the given-up star's guess (r_m from the records):")
for a in acc + [r for r in rej if r["status"] == "timeout"]:
    s = complex(*a["s"]); w = a["ident"]["w"]
    km = np.sqrt(1 + (s + 1j * w) ** 2 + 0j)
    print(f"  {a['alpha']:.4f}  s = {s.real:+.4e} {s.imag:+.6f}i  k_- = {km.real:.4e} {km.imag:+.6f}i  decay length 1/Re k_- = {1 / km.real:9.1f}  40/Re k_- = {40 / km.real:10.0f}")
