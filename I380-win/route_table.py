# route_table.py <raw folder> [--jobs=jobs.txt] [--lanes=lane] [--mutate=rc|stop|status]
# Closing table and check of #297's groups (jobs.txt, "B XC W H LO HI"; runs/R_B<B>_xc<XC>_w<W>/h<H>/{pstar,chain,member,logs}). Run:
#   python -I -X utf8 route_table.py C:\...\I297-win
# Checks (exit 1 if any fails): every stage of every group has its output file and a last rc of 0; every bisection ends with
# hi - lo <= 1e-14 and no stop; every chain ends with status "limit"; every member has the - side collapsing and the + side expanding.
# Prints per group the three rc, the bisection (ps, hi - lo, stopped, runs), the chain (status, F_end, M_end) and the member's t_dep,
# and each lane's stage time. Mutations break one input on purpose, each must add a FAIL line:
#   --mutate=rc      pretends the first group's last chain rc is 1
#   --mutate=stop    pretends the first group's bisection stopped ("static through X")
#   --mutate=status  pretends the first group's chain status is "columns exhausted"
import json
import os
import re
import sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = lambda k, d: next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--" + k + "=")), d)   # noqa: E731
JOBS, LANES, mut = opt("jobs", "jobs.txt"), opt("lanes", "lane"), opt("mutate", None)
raw = args[0]


def last_rc(logs, stem):
    if not os.path.isdir(logs):
        return None
    rcs = sorted((f for f in os.listdir(logs) if f.startswith(stem) and f.endswith(".rc")), key=lambda f: (len(f), f))
    return int(open(os.path.join(logs, rcs[-1])).read().strip()) if rcs else None


groups = [l.split() for l in open(os.path.join(raw, JOBS)) if l.strip() and not l.startswith("#")]
bad, rows = [], []
for i, (B, XC, W, H, LO, HI) in enumerate(groups):
    tag = f"R_B{float(B):g}_xc{float(XC):g}_w{float(W):g}"
    d = os.path.join(raw, "runs", tag, f"h{float(H):g}")
    rc = {st: last_rc(os.path.join(d, "logs"), st) for st in ("pstar", "job", "member")}
    if mut == "rc" and i == 0:
        rc["job"] = 1
    for st, r in rc.items():
        if r != 0:
            bad.append(("rc", tag, H, st, r))
    files = {"pstar": os.path.join(d, "pstar", "summary.json"), "chain": os.path.join(d, "chain", "summary.json"),
             "series": os.path.join(d, "chain", "series.npz"), "member": os.path.join(d, "member", "member.json"),
             "locus": os.path.join(d, "member", "locus.npz")}
    miss = [k for k, f in files.items() if not os.path.isfile(f)]
    if miss:
        bad.append(("missing", tag, H, miss))
        continue
    ps = json.load(open(files["pstar"]))
    ch = json.load(open(files["chain"]))
    me = json.load(open(files["member"]))
    stopped = "static through X" if (mut == "stop" and i == 0) else ps["stopped"]
    status = "columns exhausted" if (mut == "status" and i == 0) else ch["status"]
    hl = ps["hi"] - ps["lo"]
    if not (hl <= 1e-14 and stopped is None):
        bad.append(("bisection", tag, H, hl, stopped))
    if status != "limit":
        bad.append(("chain", tag, H, status))
    if not ("collapse" in me["ev40_a"] and "expand" in me["ev40_b"] and len(me["ev40_a"]) == 1 and len(me["ev40_b"]) == 1):
        bad.append(("pair", tag, H, me["ev40_a"], me["ev40_b"]))
    rows.append((tag, float(H), rc, ps["ps"], hl, stopped, ps["runs"], status, ch["F_end"], ch["M_end"], me["t_dep"]["0.001"]))
rows.sort(key=lambda r: (r[0], r[1]))
print("route                   h       rc p/j/m   p*_h                   hi-lo    stopped runs chain   F_end       M_end                t_dep(1e-3)")
for tag, H, rc, p, hl, stp, runs, st, fe, me_, t3 in rows:
    print(f"{tag:<23} {H:<7g} {rc['pstar']}/{rc['job']}/{rc['member']}      {p!r:<22} {hl:.2e} {str(stp):<7} {runs:<4} {st:<7} {fe:<11.6g} {me_:<20.16g} {t3:.8g}")
print(f"groups {len(groups)}, rows {len(rows)}, stages rc 0: {sum(1 for r in rows for v in r[2].values() if v == 0)} of {3 * len(groups)}, failed checks {len(bad)}")
for b in bad:
    print("  FAIL", b)
logdir = os.path.join(raw, "logs")
for f in sorted(os.listdir(logdir)):
    if re.fullmatch(re.escape(LANES) + r"\d+(\.\d+)?\.log", f):
        n = tot = nz = 0
        last = ""
        for line in open(os.path.join(logdir, f), encoding="utf-8", errors="replace"):
            m = re.match(r"(\S+ \S+) lane \d+: \S+ h \S+ (pstar|job|member) rc=(-?\d+) (\d+) s", line)
            if m:
                n += 1
                tot += int(m.group(4))
                nz += int(m.group(3)) != 0
                last = m.group(1)
        print(f"{f}: {n} stages, {tot} s ({tot / 60:.1f} min) of stage time, nonzero rc {nz}, last ended {last}")
sys.exit(1 if bad else 0)
