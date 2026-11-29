# The runs of record against the development set (dev/pass1b over dev/pass1): chain series.npz and the pair's locus.npz, bit for bit, per (D, k, e).
import json, os, sys
import numpy as np
raw = os.path.expanduser("~/Source/negative-mass-raw/I298-dh610")
roots = [raw + "/dev/pass1b", raw + "/dev/pass1"]
def find(n, k, e, part):
    for r in roots:
        b = f"{r}/D{n + 2}_G_k{k}/e{e}"
        if os.path.exists(f"{b}/logs/{'job' if part == 'chain' else 'member'}.rc") and open(f"{b}/logs/{'job' if part == 'chain' else 'member'}.rc").read().strip() == "0":
            return b
    return None
tot = dict(chain=[0, 0], pair=[0, 0]); bad = []
for n in (3, 4):
    for k in (0, 1, 2):
        for e in (11, 10, 9, 8, 7, 6):
            rec = f"{raw}/runs/D{n + 2}_G_k{k}/e{e}"
            for part, fn in (("chain", "chain/series.npz"), ("pair", "member/locus.npz")):
                dev = find(n, k, e, "chain" if part == "chain" else "member")
                a, b = dict(np.load(f"{rec}/{fn}")), dict(np.load(f"{dev}/{fn}"))
                same = sorted(a) == sorted(b) and all(a[x].shape == b[x].shape and np.array_equal(a[x], b[x]) for x in a)
                tot[part][0] += 1
                tot[part][1] += int(same)
                if not same:
                    bad.append((n + 2, k, e, part, "dxp 18 vs 14" if (n, e, part) == (4, 11, "chain") else ""))
print("bit for bit equal to the development set (equal / compared):", {k: f"{v[1]} / {v[0]}" for k, v in tot.items()})
print("different:", bad)
