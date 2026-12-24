#!/usr/bin/env python3
"""A3: per-cell counts of the held-out #252 sweep, signal on and off, against #252's own logs.

usage: compare_a3.py <i252_heldout dir> <I252 raw dir>
Prints: whether the signal-off CELL lines equal #252's (series, lane, col, unresolved, right, wrong, none, resolved);
the gated cells that break #252's rule (100 x wrong <= resolved) with the signal on and off; every cell whose verdicts
differ between on and off; null series (E1, E2, E3, N0) cells with a resolved result with the signal on.
"""
import re
import sys
from pathlib import Path

KEYS = ("unresolved", "right", "wrong", "none", "resolved")


def cells(path):
    out = {}
    for line in Path(path).read_text().splitlines():
        m = re.search(r"CELL (.*)", line)
        if not m:
            continue
        d = dict(kv.split("=", 1) for kv in m.group(1).split() if "=" in kv)
        out[(d["series"], d["lane"], d["col"])] = d
    return out


def load(dirname, pattern):
    allc = {}
    for i in range(3):
        allc.update(cells(Path(dirname) / pattern.format(i=i)))
    return allc


def counts(d):
    return tuple(int(d[k]) for k in KEYS)


def main():
    here, ref = sys.argv[1], sys.argv[2]
    on = load(here, "run_2{i}_a3_on.log")
    off = load(here, "run_2{i}_a3_off.log")
    base = load(ref, "run_06_sweep_shard{i}.log")
    print(f"cells: on {len(on)}, off {len(off)}, #252 {len(base)}")
    diff = [k for k in base if k not in off or counts(off[k]) != counts(base[k])]
    print(f"signal off differs from #252's counts in {len(diff)} cells: {diff}")
    for name, c in (("on", on), ("off", off), ("#252", base)):
        bad = [(k, c[k]["resolved"], c[k]["wrong"]) for k in c if c[k]["gated"] == "1" and 100 * int(c[k]["wrong"]) > int(c[k]["resolved"])]
        print(f"gated cells above 1 wrong per 100 resolved, {name}: {bad}")
    print("cells where the counts differ between on and off (series lane col: off -> on as unres/right/wrong/none/resolved):")
    for k in sorted(on):
        if k in off and counts(on[k]) != counts(off[k]):
            print(f"  {' '.join(k)}: {counts(off[k])} -> {counts(on[k])}")
    null = [(k, on[k]["resolved"]) for k in sorted(on) if k[0] in ("E1", "E2", "E3", "N0") and int(on[k]["resolved"]) > 0]
    print(f"null series cells with a resolved result, signal on: {null}")
    nulloff = [(k, off[k]["resolved"]) for k in sorted(off) if k[0] in ("E1", "E2", "E3", "N0") and int(off[k]["resolved"]) > 0]
    print(f"null series cells with a resolved result, signal off: {nulloff}")
    tot = lambda c: tuple(sum(int(v[k]) for v in c.values()) for k in KEYS)
    print("totals (unresolved, right, wrong, none, resolved): on", tot(on), "off", tot(off), "#252", tot(base))
    for name, sel in (("gated", "1"), ("not gated (stress columns)", "0")):
        a = {k: v for k, v in on.items() if v["gated"] == sel}
        b = {k: v for k, v in off.items() if v["gated"] == sel}
        print(f"{name}: {len(a)} cells; (unresolved, right, wrong, none, resolved) on {tot(a)} off {tot(b)}")
    lost = sorted((int(off[k]["resolved"]) - int(on[k]["resolved"]), k) for k in on if k in off)
    print("cells that lose the most resolved results (off minus on):", [(n, " ".join(k)) for n, k in lost[-8:][::-1]])
    wrong_on = [(" ".join(k), on[k]["wrong"], on[k]["resolved"], on[k]["gated"]) for k in sorted(on) if int(on[k]["wrong"]) > 0]
    print("cells with a confidently wrong result, signal on (cell, wrong, resolved, gated):", wrong_on)


main()
