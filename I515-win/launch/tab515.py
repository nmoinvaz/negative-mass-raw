"""tab515.py: class, x_c, ESC r_min and b of each run, copied from the last '  class' line of its log, by width, rcut,
sign, C and h.

Usage: python -I -X utf8 tab515.py <I515-win folder>   (prints markdown to stdout, no interpretation).
"""
import os
import re
import sys

raw = sys.argv[1]
HS = ["0.000625", "0.0003125", "0.00015625"]
rows = {}
for fn in sorted(os.listdir(os.path.join(raw, "logs"))):
    m = re.match(r"w([\d.]+)_h([\d.]+)_C([\d.]+)_e(-?1)_rc([\d.]+)\.log$", fn)
    if not m:
        continue
    w, h, C, e, rc = m.groups()
    last = [l for l in open(os.path.join(raw, "logs", fn), encoding="utf-8", errors="replace").read().splitlines()
            if l.strip()][-1]
    cls = re.match(r"  class (\S)", last)
    xc = re.search(r"x_c (\S+?);", last)
    rm = re.search(r"ESC rmin (\S+?);", last)
    b = re.search(r"; b (\S+)", last)
    cell = "%s, x_c %s, r_min %s, b %s" % (
        cls.group(1) if cls else "?",
        "%.5f" % float(xc.group(1)) if xc and xc.group(1) != "nan" else "-",
        "%.4f" % float(rm.group(1)) if rm and rm.group(1) != "None" else "-",
        b.group(1) if b else "-")
    rows.setdefault((w, rc, e, float(C)), {})[h] = cell

print("| w3 | rcut | pulse | C | h = 0.000625 | h = 0.0003125 | h = 0.00015625 |")
print("|---|---|---|---|---|---|---|")
for (w, rc, e, C) in sorted(rows, key=lambda k: (-float(k[0]), -float(k[1]), k[2] == "1", k[3])):
    r = rows[(w, rc, e, C)]
    print("| %s | %s | %s | %g | %s |" % (w, rc, "normal" if e == "1" else "phantom", C,
                                           " | ".join(r.get(h, "") for h in HS)))
