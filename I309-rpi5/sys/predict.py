#!/usr/bin/env python3
"""predict.py ARM: from walkfull_base_ARM.txt.gz (this machine's walk.rs, before the change) the walks each mutation of
#309 must change, written to predict_ARM.txt. A walk's states are x_0 .. x_n-1; the Walker's variable has the length
l_0 = 2^floor(log2|x_0|) (1 below |x_0| = 1) at the first state and 2^round(log2|x_i - x_i-1|) after that.

  walker-tiny    differs iff some taken step is shorter than TINY * max(|x|, 1e-6)
  walker-radius  differs iff an estimate is recorded at a state with l != 1
  walker-hscale  differs if two or more steps are taken; one step: not predicted; none: equal
  nonfinite      walks whose outcome before the change is `nonfinite` (the only ones that may change with the feature on)
"""
import gzip
import math
import struct
import sys
from pathlib import Path

TINY = 1e-9
RAW = Path(__file__).resolve().parent.parent


def f64(h):
    return struct.unpack(">d", bytes.fromhex(h))[0]


def scales(x):
    l = [2.0 ** math.floor(math.log2(abs(x[0]))) if abs(x[0]) >= 1 else 1.0]
    for a, b in zip(x, x[1:]):
        l.append(max(2.0 ** math.floor(math.log2(abs(b - a)) + 0.5), 1e-300))
    return l


def walks(path):
    with gzip.open(path, "rt") as f:
        lines = iter(f.read().split("\n"))
    for head in lines:
        if not head:
            continue
        name, outcome, n = head.split("|")
        rows = [next(lines).split() for _ in range(int(n))]
        yield name, outcome, [f64(r[0]) for r in rows], [r[1] == "1" for r in rows]


def main():
    arm = sys.argv[1]
    keys = ["walker-tiny", "walker-radius", "walker-hscale", "walker-hscale not predicted", "nonfinite"]
    sets = {k: [] for k in keys}
    total = 0
    shortest = math.inf
    for name, outcome, x, est in walks(RAW / f"walkfull_base_{arm}.txt.gz"):
        total += 1
        rel = [abs(b - a) / max(abs(a), 1e-6) for a, b in zip(x, x[1:])]
        shortest = min([shortest] + rel)
        if any(r < TINY for r in rel):
            sets["walker-tiny"].append(name)
        if any(e and l != 1.0 for e, l in zip(est, scales(x))):
            sets["walker-radius"].append(name)
        if len(x) >= 3:
            sets["walker-hscale"].append(name)
        elif len(x) == 2:
            sets["walker-hscale not predicted"].append(name)
        if outcome == "nonfinite":
            sets["nonfinite"].append(name)
    out = [f"# predict.py {arm}: {total} walks; shortest relative step {shortest:.3e}; TINY {TINY:e}"]
    out += [f"{k}: {len(v)} of {total}" for k, v in sets.items()]
    for k, v in sets.items():
        out += ["", f"[{k}]"] + v
    (RAW / f"predict_{arm}.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[: len(keys) + 1]))


main()
