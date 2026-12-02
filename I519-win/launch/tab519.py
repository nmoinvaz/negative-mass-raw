"""tab519.py: class, ESC r_min, x_c and b of each run, copied from the last '  class' line of its log, by width, E-sign, C,
rcut and h. Numbers are rounded to 5 significant digits; the full line is in the README's run history.

Usage: python -I -X utf8 tab519.py <I519-win folder>   (prints markdown to stdout, no interpretation).
"""
import os
import re
import sys

raw = sys.argv[1]
rows = []
for fn in sorted(os.listdir(os.path.join(raw, "logs"))):
    m = re.match(r"w([\d.]+)_h([\d.]+)_C([\d.]+)_e(-?1)_rc([\d.]+)\.log$", fn)
    if not m:
        continue
    w, h, C, e, rc = m.groups()
    lines = [l for l in open(os.path.join(raw, "logs", fn), encoding="utf-8", errors="replace").read().splitlines()
             if l.strip()]
    last = lines[-1]
    cls = re.match(r"  class (\S)", last)
    xc = re.search(r"x_c (\S+?);", last)
    rm = re.search(r"ESC rmin (\S+?);", last)
    b = re.search(r"; b (\S+)", last)
    wall = re.search(r"; (\d+) s$", last)

    def g(v):
        return "-" if v is None or v.group(1) in ("nan", "None") else "%.5g" % float(v.group(1))

    rows.append((-float(w), e == "1", float(C), -float(rc), -float(h), w, h, e, C, rc,
                 cls.group(1) if cls else "?", g(rm), g(xc), g(b), wall.group(1) if wall else "-"))

print("| w3 | pulse | C | rcut | h | class | ESC rmin | x_c | b | wall s |")
print("|---|---|---|---|---|---|---|---|---|---|")
for r in sorted(rows):
    w, h, e, C, rc, cl, rm, xc, b, wall = r[5:]
    print("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
        w, "normal" if e == "1" else "phantom", C, rc, h, cl, rm, xc, b, wall))
