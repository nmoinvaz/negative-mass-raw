#!/usr/bin/env python3
"""#520: the accepted stars of runs/refine_track.json (and the real track below 1.0131) with 1 - w, Im s / (1 - w), kappa = a + i b (the k- continued from Re s > 0: principal k- where Re s > 0,
-k- principal where Re s < 0 and Im s > 1 - w; Re s ~ a b, Im s - (1 - w) ~ (b^2 - a^2) / 2 near the branch point), and the 1.0118 root against the stored one.  Reads files only.
Run from the raw folder:  python3 scripts/kappa_table.py [--md]   (system python3, no numpy needed)"""
import cmath
import json
import os
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md = "--md" in sys.argv
rt = {round(s["alpha"], 4): s for s in json.load(open(f"{R}/runs/real_track.json"))["stars"] if s.get("ok")}
ft = {round(s["alpha"], 4): s for s in json.load(open(f"{R}/runs/refine_track.json"))["stars"] if s.get("ok")}
rows = []
for al in sorted(set(rt) | set(ft), reverse=True):
    if al > 1.0131 + 1e-9:
        continue
    st = ft.get(al) or rt[al]
    s, w = complex(*st["s"]), st["ident"]["w"]
    km = cmath.sqrt(1 + (s + 1j * w) ** 2)
    if s.real < 0 and s.imag > 1 - w:
        km = -km
    rows.append((al, s, w, km, "refine" if al in ft else "real", "ok"))
hdr = ("alpha_0", "Re s", "Im s", "1 - w", "Im s/(1-w)", "kappa a", "kappa b", "track")
if md:
    print("| " + " | ".join(hdr) + " |\n|" + "---|" * len(hdr))
for al, s, w, km, tr, _ in rows:
    f = (f"{al:.4f}", f"{s.real:+.4e}", f"{s.imag:.6f}", f"{1 - w:.6f}", f"{s.imag / (1 - w):.4f}", f"{km.real:+.4e}", f"{km.imag:+.5f}", tr)
    print(("| " + " | ".join(f) + " |") if md else "  ".join(f))
if 1.0118 in ft and 1.0118 in rt:
    d = abs(complex(*ft[1.0118]["s"]) - complex(*rt[1.0118]["s"]))
    print(f"\n|refine 1.0118 - real track 1.0118| = {d:.2e} (bar 1e-8, a reading: the noise estimate of the declaration)")
