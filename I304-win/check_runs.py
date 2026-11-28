# check_runs.py <raw folder>: closing check of #304's 48 groups. Every group has pstar/summary.json, e12/member/member.json
# and e12/member/locus.npz and its stage logs, every stage of the lane logs has rc 0, every bisection ends with
# hi - lo <= 1e-14 and no stop, and every pair collapses on the - side and expands on the + side. Exit 1 if any fails.
# Run: python -I -X utf8 check_runs.py C:\path\to\negative-mass-raw\I304-win
import json, os, re, sys

raw = sys.argv[1]
groups = [l.split() for l in open(os.path.join(raw, "jobs.txt")) if l.strip()]
missing, rows = [], []
for B, h, k in groups:
    base = os.path.join(raw, "runs" if k == "0" else "runs_k" + k, "G_B" + B, "h" + h)
    need = [
        os.path.join(base, "pstar", "summary.json"),
        os.path.join(base, "e12", "member", "member.json"),
        os.path.join(base, "e12", "member", "locus.npz"),
    ]
    for p in need:
        if not os.path.isfile(p):
            missing.append(p)
    # rc from the lane logs is checked separately; here the stage logs must exist and be non-empty
    for p in (os.path.join(base, "logs", "pstar.log"), os.path.join(base, "e12", "logs", "member.log")):
        if not os.path.isfile(p) or os.path.getsize(p) == 0:
            missing.append(p)
    if os.path.isfile(need[0]):
        s = json.load(open(need[0]))
        rows.append((B, h, k, s["hi"] - s["lo"], s["stopped"], s["runs"], s["secs"], s["ps"]))

print("groups:", len(groups), "missing files:", len(missing))
for m in missing:
    print("  MISSING", m)

# rc per stage from lane logs
rc = {}
for f in sorted(os.listdir(os.path.join(raw, "logs"))):
    if f.endswith(".log") and f.startswith("lane"):
        for line in open(os.path.join(raw, "logs", f), encoding="utf-8", errors="replace"):
            m = re.search(r"B (\S+) h (\S+) k(\d+) (pstar|member) rc=(-?\d+) (\d+) s", line)
            if m:
                rc[(m.group(1), m.group(2), m.group(3), m.group(4))] = (int(m.group(5)), int(m.group(6)))
bad = [(key, v) for key, v in rc.items() if v[0] != 0]
print("stages with rc:", len(rc), "nonzero:", len(bad), bad)
absent = [(B, h, k, st) for B, h, k in groups for st in ("pstar", "member") if (B, h, k, st) not in rc]
print("stages with no rc line:", len(absent), absent)

lane_secs = {}
for f in sorted(os.listdir(os.path.join(raw, "logs"))):
    if f.endswith(".log") and f.startswith("lane"):
        tot, n = 0, 0
        for line in open(os.path.join(raw, "logs", f), encoding="utf-8", errors="replace"):
            m = re.search(r"rc=-?\d+ (\d+) s", line)
            if m:
                tot += int(m.group(1)); n += 1
        lane_secs[f] = (n, tot)
for f, (n, tot) in lane_secs.items():
    print("%s: %d stages, %d s of stage time (%.1f min)" % (f, n, tot, tot / 60))

# pair outcomes: ev40_a is the - side (p* - 1e-12) and must collapse, ev40_b the + side and must not
badpair = []
for B, h, k in groups:
    base = os.path.join(raw, "runs" if k == "0" else "runs_k" + k, "G_B" + B, "h" + h, "e12", "member", "member.json")
    if os.path.isfile(base):
        m = json.load(open(base))
        a, b = list(m["ev40_a"]), list(m["ev40_b"])
        if not (a == ["collapse"] and b == ["expand"]):
            badpair.append((B, h, k, a, b))
print("pair outcomes (- collapses, + expands):", len(groups) - len(badpair), "of", len(groups), "ok; bad", badpair)

print("bisection gates: hi-lo <= 1e-14 and stopped is None")
fail = [r for r in rows if not (r[3] <= 1e-14 and r[4] is None)]
print("  checked", len(rows), "failing", len(fail))
for r in fail:
    print("  FAIL", r)
print("hi-lo max: %.3g, min %.3g" % (max(r[3] for r in rows), min(r[3] for r in rows)))
print("runs per bisection: min %d max %d" % (min(r[5] for r in rows), max(r[5] for r in rows)))
print("table B h: pstar secs range, member secs range")
for B in sorted({g[0] for g in groups}, key=float):
    for h in ("0.005", "0.01"):
        ps = [rc[(B, h, k, "pstar")][1] for b, hh, k in groups if b == B and hh == h]
        ms = [rc[(B, h, k, "member")][1] for b, hh, k in groups if b == B and hh == h]
        pstars = [r[7] for r in rows if r[0] == B and r[1] == h]
        print("  B=%-6s h=%-6s n=%d pstar %d-%d s, member %d-%d s, p* %.4e to %.4e" % (B, h, len(ps), min(ps), max(ps), min(ms), max(ms), min(pstars), max(pstars)))
sys.exit(1 if (missing or bad or absent or fail or badpair) else 0)
