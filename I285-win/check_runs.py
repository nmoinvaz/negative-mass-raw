# check_runs.py <raw folder> <I267 runs folder> [--mutate=missing|rc|bit]
# Closing check of #285's 36 groups (jobs.txt). Run: python -I -X utf8 check_runs.py C:\...\I285-win C:\...\I267-mac\runs
#   1. every group has chain/series.npz, chain/summary.json, member/member.json, member/locus.npz;
#   2. the last numbered rc of its job and member stage logs is 0 (job.rc is the first launch's failure, job.2.rc the rerun);
#   3. every member.json has the - side collapsing and the + side expanding (ev40_a, ev40_b);
#   4. gate of the README: the noise-free groups (U = 0) reproduce #267's stored chain/series.npz, member/locus.npz and
#      member/member.json (without secs) bit for bit.
# Exit status: 1 if 1 to 3 fail, plus 2 if the gate in 4 fails (so 0, 1, 2 or 3). Mutations break one input on purpose:
#   --mutate=missing  pretends the first group's series.npz is absent (1 must fire)
#   --mutate=rc       pretends the first group's last job rc is 1 (2 must fire)
#   --mutate=bit      moves one value of a noise-free array by one ulp before the comparison (4 must fire)
import json
import os
import re
import sys

import numpy as np

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mut = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
raw, p267 = args[0], args[1]


def last_rc(logs, stem):
    if not os.path.isdir(logs):
        return None
    rcs = sorted((f for f in os.listdir(logs) if f.startswith(stem) and f.endswith(".rc")), key=lambda f: (len(f), f))
    return int(open(os.path.join(logs, rcs[-1])).read().strip()) if rcs else None


groups = [l.split() for l in open(os.path.join(raw, "jobs.txt")) if l.strip() and not l.startswith("#")]
missing, badrc, badpair, first_fail = [], [], [], 0
for i, (U, S, H, E) in enumerate(groups):
    d = os.path.join(raw, "runs", f"n{float(U):g}_s{int(S)}", "G_B0.1", f"h{float(H):g}", f"e{int(E)}")
    for rel in ("chain/series.npz", "chain/summary.json", "member/member.json", "member/locus.npz"):
        p = os.path.join(d, *rel.split("/"))
        if (mut == "missing" and i == 0 and rel == "chain/series.npz") or not os.path.isfile(p):
            missing.append(p)
    logs = os.path.join(d, "logs")
    for st in ("job", "member"):
        rc = last_rc(logs, st)
        if mut == "rc" and i == 0 and st == "job":
            rc = 1
        if rc != 0:
            badrc.append((U, S, H, E, st, rc))
    if os.path.isfile(os.path.join(logs, "job.rc")) and open(os.path.join(logs, "job.rc")).read().strip() != "0":
        first_fail += 1
    mj = os.path.join(d, "member", "member.json")
    if os.path.isfile(mj):
        m = json.load(open(mj))
        if not ("collapse" in m["ev40_a"] and "expand" in m["ev40_b"] and len(m["ev40_a"]) == 1 and len(m["ev40_b"]) == 1):
            badpair.append((U, S, H, E, m["ev40_a"], m["ev40_b"]))
print("groups:", len(groups), "| missing files:", len(missing), "| last rc != 0:", len(badrc), "| bad pair outcomes:", len(badpair))
for x in missing:
    print("  MISSING", x)
for x in badrc:
    print("  RC", x)
for x in badpair:
    print("  PAIR", x)
print("groups whose first job stage failed (job.rc != 0, the POSIX-only import): %d (reruns are job.2.*)" % first_fail)


def arrays_equal(a, b, flip):
    if a.shape != b.shape or a.dtype != b.dtype:
        return False
    if flip and a.dtype.kind == "f" and a.size:
        a = a.copy()
        a.flat[a.size // 2] = np.nextafter(a.flat[a.size // 2], np.inf)
    return bool(np.array_equal(a, b, equal_nan=True) if a.dtype.kind == "f" else np.array_equal(a, b))


print("gate: noise-free groups against #267's stored files (the same cell, bit for bit)")
gate_fail, n_gate = 0, 0
for U, S, H, E in groups:
    if float(U) != 0:
        continue
    n_gate += 1
    d = os.path.join(raw, "runs", f"n{float(U):g}_s{int(S)}", "G_B0.1", f"h{float(H):g}", f"e{int(E)}")
    m = os.path.join(p267, "G_B0.1", f"h{float(H):g}", f"e{int(E)}")
    res = []
    for rel in ("chain/series.npz", "member/locus.npz"):
        a, b = np.load(os.path.join(d, *rel.split("/"))), np.load(os.path.join(m, *rel.split("/")))
        keys = sorted(set(a.files) | set(b.files))
        eq = [k for k in keys if k in a.files and k in b.files and arrays_equal(a[k], b[k], mut == "bit")]
        res.append((rel, len(eq), len(keys), a[a.files[0]].shape[0] if a.files else 0, b[b.files[0]].shape[0] if b.files else 0))
    ja, jb = json.load(open(os.path.join(d, "member", "member.json"))), json.load(open(os.path.join(m, "member", "member.json")))
    ja.pop("secs", None)
    jb.pop("secs", None)
    jeq = ja == jb
    ok = jeq and all(r[1] == r[2] for r in res)
    gate_fail += 0 if ok else 1
    print("  h=%-6s e=%-3s %s | %s | member.json equal: %s | t_dep(1e-3) win %.9g, #267 %.9g" % (
        H, E, "BITWISE" if ok else "DIFFERS",
        "; ".join("%s %d/%d arrays equal, first array len %d vs %d" % r for r in res), jeq,
        ja["t_dep"]["0.001"], jb["t_dep"]["0.001"]))
print("gate: %d of %d noise-free groups bitwise equal to #267" % (n_gate - gate_fail, n_gate))

# stage times from the lane logs (both launches)
logdir = os.path.join(raw, "logs")
for f in sorted(os.listdir(logdir)):
    if re.fullmatch(r"lane\d+(\.\d+)?\.log", f):
        n, tot, last = 0, 0, ""
        for line in open(os.path.join(logdir, f), encoding="utf-8", errors="replace"):
            mm = re.match(r"(\S+ \S+) lane \d+: .* (job|member) rc=(-?\d+) (\d+) s", line)
            if mm:
                n += 1
                tot += int(mm.group(4))
                last = mm.group(1)
        print("%s: %d stages, %d s (%.1f min) of stage time, last stage ended %s" % (f, n, tot, tot / 60, last))
sys.exit((1 if (missing or badrc or badpair) else 0) + (2 if gate_fail else 0))
