#!/usr/bin/env python3
"""RR1: per-box P-X ratio and correction error of the Mac rerun against the rpi5 log of record, to 3 significant digits."""
import re, sys, os
H = os.path.dirname(os.path.abspath(__file__))
pat = re.compile(r"^(\S+)\s+P-X: dX .*? ratio (\S+) angle .*?correction error (\S+) \(bar (\S+)\)", re.M)
mac = {m.group(1): m.groups()[1:] for m in pat.finditer(open(os.path.join(H, "logs", "RR1c_real_px_comp.log")).read())}
rec = {m.group(1): m.groups()[1:] for m in pat.finditer(open(os.path.join(H, "..", "I539-rpi5", "logs", "real539y_none.log")).read())}
ok = len(rec) > 0 and set(mac) == set(rec)
for k in sorted(rec):
    a, b = mac.get(k), rec[k]
    same = a is not None and all(f"{float(x):.3g}" == f"{float(y):.3g}" for x, y in zip(a, b))
    ok &= same
    print(f"{k:24s} Mac ratio {a[0] if a else '-'} err {a[1] if a else '-'} bar {a[2] if a else '-'} | record ratio {b[0]} err {b[1]} bar {b[2]}: {'equal' if same else 'DIFFERENT'}")
print(f"RR1 per-box {'PASS' if ok else 'FAIL'} over {len(rec)} boxes")
sys.exit(0 if ok else 1)
