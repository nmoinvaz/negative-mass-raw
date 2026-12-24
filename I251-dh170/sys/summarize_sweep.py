#!/usr/bin/env python3
"""Summarize the log of the ignored test `weak_sweep` of multisolver's tests/locate.rs.

usage: python3 sys/summarize_sweep.py <log> [--all]

For each grid in the log, prints one table per grid: a row per cell (singularity, m, lane) where the signal off or on
resolved at least one series, with resolved, right, confidently wrong, unresolved and none for each. Then the totals, the
cells with at least 20 resolved results and the share of them that are wrong, and the log's own lines on the moves of
the verdict, the broken cells and the noise estimate.
"""
import re
import sys

CELL = re.compile(
    r"^(W\d) m\s+(\S+) (F64|Dd|Qd) (on |off): resolved\s+(\d+) right\s+(\d+) wrong\s+(\d+) unresolved\s+(\d+) none\s+(\d+)"
    r".*wrong seeds \[(.*)\]"
)


def main():
    path = sys.argv[1]
    every = "--all" in sys.argv[2:]
    grids = []
    other = []
    for line in open(path, errors="replace"):
        line = line.rstrip("\n")
        if "== " in line and "grid" in line:
            title = line[line.index("== ") :]
            grids.append((title, {}))
            other.append((title, []))
            continue
        m = CELL.match(line)
        if m and grids:
            sing, mm, lane, sw, res, right, wrong, unres, none, seeds = m.groups()
            grids[-1][1][(sing, mm, lane, sw.strip())] = (int(res), int(right), int(wrong), int(unres), int(none), seeds)
        elif grids and line.strip() and not line.startswith(("W", "test ", "running", "   Finished", "   Running")):
            other[-1][1].append(line)
    for (title, cells), (_, rest) in zip(grids, other):
        print(title)
        keys = sorted({k[:3] for k in cells}, key=lambda k: (k[0], float(k[1]), k[2]))
        print(f"{'cell':<16} | {'signal off: res right wrong unres':<34} | signal on: res right wrong unres | wrong seeds on")
        tot = {"off": [0, 0, 0, 0], "on": [0, 0, 0, 0]}
        over = {"off": [], "on": []}
        for k in keys:
            off, on = cells.get(k + ("off",)), cells.get(k + ("on",))
            for name, c in (("off", off), ("on", on)):
                if c:
                    for i in range(4):
                        tot[name][i] += c[i]
                    if c[0] >= 20 and c[2] * 20 > c[0]:
                        over[name].append((k, c[0], c[2]))
            if every or (off and off[0]) or (on and on[0]):
                f = lambda c: f"{c[0]:4d} {c[1]:5d} {c[2]:5d} {c[3]:5d}" if c else "     -"
                print(f"{k[0]} m {k[1]:>4} {k[2]:<3} | {f(off):<34} | {f(on):<32} | [{on[5] if on else ''}]")
        for name in ("off", "on"):
            t = tot[name]
            print(f"total signal {name}: resolved {t[0]} right {t[1]} wrong {t[2]} unresolved {t[3]}")
            cells20 = sum(1 for k in keys if cells.get(k + (name,)) and cells[k + (name,)][0] >= 20)
            print(f"  cells with at least 20 resolved: {cells20}; above 5 % wrong: {over[name]}")
        for line in rest:
            print(line)
        print()


main()
