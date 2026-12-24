#!/usr/bin/env python3
"""Assemble the CELL lines of the sweep logs, check A1 and A2 of notes/warp/locate_rounding.md section 0.5 with its
own copy of the rule, write the table, and exit non-zero if A1 or A2 fails.
usage: assemble.py OUT.txt LOG [LOG ...]   (--mutate-rule shifts the rule to 10 per 100: the control of this script)"""
import re, sys

SERIES = ["W1p", "W1d", "W2p", "W2d", "W3p", "W3d", "E1", "E2", "E3", "N0"]
LANES = ["F64", "Dd", "Qd"]
GATED = ["j0", "j2", "j4", "j6", "j8", "a"]
STRESS = ["s6", "s4", "s2"]


def main():
    args = sys.argv[1:]
    per = 1
    if args and args[0] == "--mutate-rule":
        per, args = 10, args[1:]
    out, logs = args[0], args[1:]
    cells = {}
    pat = re.compile(r"(\w+)=(\[[^\]]*\]|\S+)")
    for p in logs:
        for line in open(p):
            i = line.find("CELL series=")
            if i < 0:
                continue
            d = dict(pat.findall(line[i + 5:]))
            key = (d["series"], d["lane"], d["col"])
            if key in cells:
                print("DUPLICATE", key)
                return 2
            cells[key] = d
    fail = []
    # A1: every cell present, the four counts sum to the seeds (1 for the baseline)
    expect = []
    for s in SERIES:
        for l in LANES:
            for c in (["z"] if s.startswith("W") else []) + GATED + STRESS:
                expect.append((s, l, c))
    for key in expect:
        d = cells.get(key)
        if d is None:
            fail.append(f"A1 missing cell {key}")
            continue
        n = 1 if key[2] == "z" else 100
        tot = sum(int(d[f]) for f in ("unresolved", "right", "wrong", "none"))
        if tot != n or int(d["resolved"]) != int(d["right"]) + int(d["wrong"]):
            fail.append(f"A1 counts of {key} sum to {tot}")
    lines = []
    w = lines.append
    w("# series lane col | unresolved right wrong none | resolved | rate (100 wrong <= %d resolved)" % per)
    for s in SERIES:
        for l in LANES:
            for c in (["z"] if s.startswith("W") else []) + GATED + STRESS:
                d = cells.get((s, l, c))
                if not d:
                    continue
                u, r, wr, nn, rs = (int(d[k]) for k in ("unresolved", "right", "wrong", "none", "resolved"))
                ok = wr * 100 <= rs * per
                tag = "gated" if c in GATED else ("stress" if c in STRESS else "baseline")
                w(f"{s:3} {l:3} {c:3} delta={float(d['delta']):.2e} | unres {u:3} right {r:3} wrong {wr:3} none {nn:3} | resolved {rs:3} | {'ok' if ok else 'FAIL'} ({tag}) wrong seeds {d['wrong_seeds']}")
                if c in GATED and not ok:
                    fail.append(f"A2 {s} {l} {c}: wrong {wr} of resolved {rs}")
                if c == "z" and r != 1:
                    fail.append(f"P1 baseline {s} {l} not right")
    # pooled, reported
    w("")
    w("# pooled over the gated columns of a row: resolved, wrong (rule: 100 wrong <= resolved)")
    tot_r = tot_w = 0
    for s in SERIES:
        for l in LANES:
            rs = sum(int(cells[(s, l, c)]["resolved"]) for c in GATED if (s, l, c) in cells)
            wr = sum(int(cells[(s, l, c)]["wrong"]) for c in GATED if (s, l, c) in cells)
            tot_r += rs
            tot_w += wr
            last = None
            for c in GATED:
                d = cells.get((s, l, c))
                if d and int(d["wrong"]) * 100 <= int(d["resolved"]) * per:
                    last = c
                else:
                    break
            w(f"{s:3} {l:3} resolved {rs:4} wrong {wr:3} pooled {'ok' if wr*100 <= rs*per else 'FAIL'}; cell rule holds up to column {last}")
    w(f"all gated cells: resolved {tot_r} wrong {tot_w} pooled {'ok' if tot_w*100 <= tot_r*per else 'FAIL'}")
    w("")
    w(f"verdict: {'MET' if not fail else 'NOT MET'}")
    for f in fail:
        w("  " + f)
    open(out, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines[-12:]))
    return 1 if fail else 0


sys.exit(main())
