#!/usr/bin/env python3
"""Markdown tables of the reach rows (REACH ...) in the raw logs: main_reach.log (R0, main, uncapped) and
br_base_mutate.log (branch: Jets = capped, Bare = uncapped, NoLimit = the control). Usage: tables.py <rawdir>"""
import re, sys, os
raw = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
pat = re.compile(r"^REACH (\w+) (?:(\w+) )?last (\d) fraction ([\d.]+): table steps (\d+), plane steps (\d+), past w (\d+), "
                 r"max reach/w ([\d.]+), plane error ([\de.+-]+) \(bar ([\de.+-]+)\), ln_vol error ([\de.+-]+) \(bar ([\de.+-]+)\), bars (\w+), digest (\w+)")
def rows(fn):
    out = {}
    for line in open(os.path.join(raw, fn)):
        m = pat.match(line)
        if m:
            lane, via, last, fr, ts, ps, past, reach, pe, pb, le, lb, bars, dg = m.groups()
            out[(lane, via or "Main", int(last), float(fr))] = dict(ts=ts, ps=ps, past=past, reach=reach, le=le, lb=lb, bars=bars, dg=dg)
    return out
main = rows("main_reach.log")
br = rows("br_base_mutate.log")
def table(src, via, title):
    print(f"\n{title}\n")
    print("| lane | last | fraction | table steps | plane steps | past w | max reach / w | ln_vol error (bar) | bars |")
    print("|---|---|---|---|---|---|---|---|---|")
    for lane in ("f64", "dd", "qd"):
        for last in (2, 4):
            for fr in (0.3, 0.5, 0.7, 1.0):
                r = src.get((lane, via, last, fr))
                if r:
                    print(f"| {lane} | {last} | {fr} | {r['ts']} | {r['ps']} | {r['past']} | {r['reach']} | {r['le']} ({r['lb']}) | {r['bars']} |")
table(main, "Main", "R0: main, no override of `limit` (`main_reach.log`)")
table(br, "Jets", "Branch, `TableJets` with its limit (`br_base_mutate.log`)")
# identity: NoLimit rows equal Bare rows (steps, past, reach, digest)
bad = [k for k, v in br.items() if k[1] == "NoLimit" and (br.get((k[0], "Bare") + k[2:]) or {}).get("dg") != v["dg"]]
n = sum(1 for k in br if k[1] == "NoLimit")
print(f"\nNoLimit rows: {n}; digests different from the Bare row of the same cell: {len(bad)}")
# main R0 against branch Bare (same code path, different build)
diff = [k for k, v in main.items() if (br.get((k[0], "Bare") + k[2:]) or {}).get("dg") != v["dg"]]
print(f"R0 (main) rows: {len(main)}; digests different from the branch's Bare row: {len(diff)}")
