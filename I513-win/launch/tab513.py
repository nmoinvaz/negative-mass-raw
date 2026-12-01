"""tab513.py: class, x_c, ESC r_min and b of each run, copied from the last '  class' line of its log, by C, sign, h and rcut.

Usage: python -I -X utf8 tab513.py <I513-win folder>   (prints markdown to stdout, no interpretation).
"""
import os
import re
import sys

raw = sys.argv[1]
H = {"hA": "0.000625", "hB": "0.0003125", "hC": "0.00015625"}
rows = {}
for fn in sorted(os.listdir(os.path.join(raw, "logs"))):
    m = re.match(r"(h[ABC])_C([\d.]+)_e(-?1)_rc([\d.]+)\.log$", fn)
    if not m:
        continue
    tag, C, e, rc = m.groups()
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
    rows.setdefault((rc, e, float(C)), {})[tag] = cell

print("| rcut | pulse | C | h = 0.000625 | h = 0.0003125 | h = 0.00015625 |")
print("|---|---|---|---|---|---|")
for (rc, e, C) in sorted(rows, key=lambda k: (-float(k[0]), k[1] == "1", k[2])):
    r = rows[(rc, e, C)]
    print("| %s | %s | %g | %s | %s | %s |" % (rc, "normal" if e == "1" else "phantom", C,
                                               r.get("hA", ""), r.get("hB", ""), r.get("hC", "")))
