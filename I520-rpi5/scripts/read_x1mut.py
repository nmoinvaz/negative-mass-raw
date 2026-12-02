#!/usr/bin/env python3
"""#520: read the run-time mutation readings of the ray D (x1mut_<mut>_<star>.log): shift of the mutated ray root from the plain ray root.
Criterion declared in README (Part 3): live if the shift exceeds 1e-8.  Usage: python3 scripts/read_x1mut.py   (from the raw folder)"""
import glob
import re
import sys

BAR = 1e-8
RX = re.compile(r"alpha_0 = ([0-9.]+): s0 ([-+0-9.e]+) ([-+0-9.e]+)i\s+ray ([-+0-9.e]+) ([-+0-9.e]+)i")


def first_line(path):
    with open(path) as f:
        return f.readline()


def main():
    rows = []
    ref = {}
    for p in ("logs/x1_1.0118.log", "logs/x1_1.0112.log", "logs/x1_1.0100.log"):
        m = RX.match(first_line(p))
        ref[float(m.group(1))] = complex(float(m.group(4)), float(m.group(5)))
    for p in sorted(glob.glob("logs/x1mut_*.log")):
        name = p.split("x1mut_")[1][:-4]
        mut, star = name.rsplit("_", 1)
        m = RX.match(first_line(p))
        if m is None:
            rows.append((mut, star, None, None, "NO READING"))
            continue
        al = float(m.group(1))
        root = complex(float(m.group(4)), float(m.group(5)))
        sh = abs(root - ref[al])
        rows.append((mut, star, root, sh, "live" if sh > BAR else "DEAD"))
    print(f"{'mutation':14s} {'alpha0':7s} {'mutated ray root':32s} {'shift from plain ray root':26s} verdict")
    n_live = 0
    for mut, star, root, sh, v in rows:
        if root is None:
            print(f"{mut:14s} {star:7s} {'-':32s} {'-':26s} {v}")
            continue
        n_live += v == "live"
        print(f"{mut:14s} {star:7s} {root.real:+.9e} {root.imag:+.9e}i {sh:.3e}                  {v}")
    print(f"{n_live} of {len(rows)} readings live (shift > {BAR:g})")
    return 0 if n_live == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
