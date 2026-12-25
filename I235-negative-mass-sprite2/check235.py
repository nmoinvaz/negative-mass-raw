#!/usr/bin/env python3
"""Checks of #235 (design: taylor_radial.md section 13). Exit 1 when any check fails.

  check235.py count  --run=PREFIX [--pilot=PREFIX] [--limit=3.7]     A1: points to the limit
  check235.py rows   --run=PREFIX [--pilot=PREFIX] [--mutate=rows_skew]  A2 (tokens) and A2b (against the pilot, 1e-20)
  check235.py same   --run=PREFIX --pilot=PREFIX                      A3: the chunk lines of RUN equal the pilot's over the chunks RUN has
  check235.py conv   --run=PREFIX                                     S: no stall, no arc_error, every row fnorm <= 1e-24
  check235.py cmp    A B                                              D: two stdout files equal but for the timing fields

PREFIX names PREFIX.jsonl (stdout) and PREFIX.err (stderr, verbose=1). Quoted numbers come from these files.
"""
import json
import os
import re
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60
I194 = os.path.expanduser("~/raw235/r/I194-mac")
REF = {2.0: "run_09_arc.jsonl", 3.0: "run_10_stepB.jsonl", 3.5: "run_07_stepC.jsonl"}
CHUNK = re.compile(r"^chunk (\d+): (\d+) points, refused (\d+), stalled (\w+), alpha_c ([\d.]+) omega ([\d.]+) t ([\d.]+)s")
FAILS = []


def fail(msg):
    FAILS.append(msg)
    print("FAIL", msg)


def ok(msg):
    print("ok  ", msg)


def chunks_err(prefix):
    out = []
    for line in open(prefix + ".err"):
        m = CHUNK.match(line)
        if m:
            out.append(dict(chunk=int(m[1]), points=int(m[2]), refused=int(m[3]), stalled=m[4], alpha=m[5], omega=m[6], t=float(m[7])))
    return out


def chunks_194():
    out = []
    for line in open(os.path.join(I194, "dev_02_family_arc.log")):
        if line.startswith('{"cmd":"arc_chunk"'):
            d = json.loads(line)
            out.append(dict(chunk=d["chunk"], points=d["points"], refused=d["refused"], alpha_end=d["alpha_end"]))
    return out


def points_to(chunks, limit, key):
    n = 0
    for c in chunks:
        n += c["points"]
        if float(c[key]) >= limit:
            return n, c["chunk"], float(c[key])
    return None


def rows(prefix):
    out = {}
    for line in open(prefix + ".jsonl"):
        if line.startswith('{"cmd":"row"'):
            d = json.loads(line)
            out[round(d["alpha_c"], 6)] = d
    return out


def tok(d, key, nd):
    return f"{Decimal(d[key]):.{nd}f}"


def cmd_count(a):
    limit = float(a.get("limit", 3.7))
    ch = chunks_err(a["run"])
    r = points_to(ch, limit, "alpha")
    c194 = points_to(chunks_194(), limit, "alpha_end")
    print(f"#194 dev_02: {c194[0]} points to alpha_c >= {limit} (chunk {c194[1]}, alpha_end {c194[2]:.6f}); the issue's 1370 is its count to 3.736")
    if r is None:
        fail(f"A1 {a['run']} did not reach {limit}: {len(ch)} chunks, {sum(c['points'] for c in ch)} points, last alpha_c {ch[-1]['alpha'] if ch else None}")
        return
    print(f"{a['run']}: {r[0]} points to alpha_c >= {limit} (chunk {r[1]}, alpha_end {r[2]:.6f}), refused {sum(c['refused'] for c in ch if c['chunk'] <= r[1])}")
    (ok if r[0] < 1370 else fail)(f"A1 points {r[0]} < 1370")
    if "pilot" in a:
        p = points_to(chunks_err(a["pilot"]), limit, "alpha")
        if p is None:
            fail(f"A1 the pilot {a['pilot']} did not reach {limit}")
        else:
            print(f"pilot {a['pilot']}: {p[0]} points (change {100 * (r[0] - p[0]) / p[0]:+.1f}%)")
            (ok if r[0] < p[0] else fail)(f"A1 points {r[0]} < the pilot's {p[0]}")


def cmd_rows(a):
    new = rows(a["run"])
    skew = a.get("mutate") == "rows_skew"
    for al, f in REF.items():
        ref = None
        for line in open(os.path.join(I194, f)):
            if line.startswith('{"cmd":"row"') and abs(json.loads(line)["alpha_c"] - al) < 1e-9:
                ref = json.loads(line)
                break
        d = new.get(round(al, 6))
        if d is None:
            print(f"-- no row at {al} in {a['run']}")
            continue
        d = dict(d)
        if skew:
            d["N"] = str(Decimal(d["N"]) * Decimal("1.000001"))
        for key, nd in (("omega", 8), ("N", 5), ("M", 5)):
            t_new, t_ref = tok(d, key, nd), tok(ref, key, nd)
            rel = abs(Decimal(d[key]) - Decimal(ref[key])) / abs(Decimal(ref[key]))
            (ok if t_new == t_ref else fail)(f"A2 alpha_c {al} {key}: {t_new} against #194's {t_ref} (relative {float(rel):.2e})")
    if "pilot" in a:
        pr = rows(a["pilot"])
        for al in sorted(set(new) & set(pr)):
            for key in ("omega", "N", "M"):
                x = Decimal(new[al][key])
                if skew and key == "N":
                    x *= Decimal("1.000001")
                rel = abs(x - Decimal(pr[al][key])) / abs(Decimal(pr[al][key]))
                (ok if rel <= Decimal("1e-20") else fail)(f"A2b alpha_c {al} {key}: relative {float(rel):.2e} against the pilot's, bar 1e-20")


def cmd_same(a):
    x, y = chunks_err(a["run"]), chunks_err(a["pilot"])
    n = min(len(x), len(y))
    if n == 0:
        fail("A3 no chunks to compare")
        return
    bad = [i for i in range(n) if {k: v for k, v in x[i].items() if k != "t"} != {k: v for k, v in y[i].items() if k != "t"}]
    (ok if not bad else fail)(f"A3 {n} chunks compared, {len(bad)} differ" + (f" (first: chunk {bad[0] + 1}: {x[bad[0]]} against {y[bad[0]]})" if bad else ""))


def cmd_conv(a):
    ch = chunks_err(a["run"])
    st = [c["chunk"] for c in ch if c["stalled"] != "false"]
    (ok if not st else fail)(f"S stalled chunks: {st}")
    err = [l for l in open(a["run"] + ".jsonl") if '"cmd":"arc_error"' in l]
    (ok if not err else fail)(f"S arc_error lines: {len(err)} {err[:1]}")
    for al, d in sorted(rows(a["run"]).items()):
        (ok if d["fnorm"] <= 1e-24 else fail)(f"S row {al} fnorm {d['fnorm']:.2e}")


def strip(line):
    return re.sub(r'"(t|wall|t_star|t_table|t_prep|seconds)":[-0-9.e+]+', '"\\1":0', line)


def cmd_cmp(a):
    x = [strip(l) for l in open(a["A"])]
    y = [strip(l) for l in open(a["B"])]
    (ok if x == y else fail)(f"D {a['A']} against {a['B']}: {len(x)} and {len(y)} lines, {sum(1 for p, q in zip(x, y) if p != q)} differ")


def main():
    cmd = sys.argv[1]
    a = {}
    pos = []
    for s in sys.argv[2:]:
        if s.startswith("--") and "=" in s:
            k, v = s[2:].split("=", 1)
            a[k] = v
        else:
            pos.append(s)
    if cmd == "cmp":
        a["A"], a["B"] = pos
    {"count": cmd_count, "rows": cmd_rows, "same": cmd_same, "conv": cmd_conv, "cmp": cmd_cmp}[cmd](a)
    sys.exit(1 if FAILS else 0)


main()
