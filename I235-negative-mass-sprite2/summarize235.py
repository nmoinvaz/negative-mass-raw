#!/usr/bin/env python3
"""summary.txt of the raw folder: every number quoted in taylor_radial.md section 13.8 and REPORT.md comes from this script's output.
Run from the raw folder: python3 summarize235.py > summary.txt"""
import glob
import json
import os
import re
import statistics

CHUNK = re.compile(r"^chunk (\d+): (\d+) points, refused (\d+), stalled (\w+), alpha_c ([\d.]+) omega ([\d.]+) t ([\d.]+)s")


def chunks(prefix):
    out = []
    if not os.path.exists(prefix + ".err"):
        return out
    for line in open(prefix + ".err"):
        m = CHUNK.match(line)
        if m:
            out.append(dict(chunk=int(m[1]), points=int(m[2]), refused=int(m[3]), stalled=m[4] != "false", alpha=float(m[5]), t=float(m[7])))
    return out


def points_to(ch, lim):
    n = 0
    r = 0
    for c in ch:
        n += c["points"]
        r += c["refused"]
        if c["alpha"] >= lim:
            return n, r, c["chunk"], c["alpha"]
    return None


def rc(prefix):
    return open(prefix + ".rc").read().strip() if os.path.exists(prefix + ".rc") else "running"


def steps(prefix):
    ds, th = [], []
    if not os.path.exists(prefix + ".jsonl"):
        return ds, th, []
    al = []
    for line in open(prefix + ".jsonl"):
        if line.startswith('{"cmd":"arc_steps"'):
            d = json.loads(line)
            ds += d["ds"]
            th += d["theta0"]
            al += d["alpha_c"]
    return ds, th, al


print("== points to alpha_c >= 2.0 (sum of chunk points to the first chunk end at or above it), refused steps in those chunks")
print(f"{'run':34s} {'rc':>8s} {'chunks':>6s} {'points':>6s} {'refused':>7s} {'alpha_end':>9s} {'median ds':>9s} {'median th0':>10s}")
runs = ["run_01_pilot"] + sorted(glob.glob("dev_01_floor*.err")) + sorted(glob.glob("dev_03_floor*.err")) + sorted(glob.glob("dev_04_*.err")) + sorted(glob.glob("dev_05_*.err")) + sorted(glob.glob("dev_06_*.err")) + sorted(glob.glob("dev_07_*.err")) + sorted(glob.glob("run_0[2-9]*.err")) + sorted(glob.glob("ctl_*.err"))
seen = []
for r in runs:
    r = r[:-4] if r.endswith(".err") else r
    if r in seen:
        continue
    seen.append(r)
    ch = chunks(r)
    p = points_to(ch, 2.0)
    ds, th, _ = steps(r)
    ms = f"{statistics.median(ds):9.3f}" if ds else "        -"
    mt = f"{statistics.median(th):10.3f}" if th else "         -"
    if p:
        print(f"{r:34s} {rc(r):>8s} {len(ch):6d} {p[0]:6d} {p[1]:7d} {p[3]:9.6f} {ms} {mt}")
    else:
        print(f"{r:34s} {rc(r):>8s} {len(ch):6d} {'-':>6s} {'-':>7s} {ch[-1]['alpha'] if ch else 0:9.6f} {ms} {mt}   (not at 2.0)")

print("\n== the pilot (default norm, layout=1 tailbc=1): points and refused steps at the chunk end that first reaches each alpha_c")
ch = chunks("run_01_pilot")
for lim in (1.5, 2.0, 2.5, 3.0, 3.5, 3.7):
    p = points_to(ch, lim)
    print(f"alpha_c >= {lim}: " + (f"{p[0]} points, {p[1]} refused, chunk {p[2]}, alpha_end {p[3]:.6f}" if p else f"not reached ({len(ch)} chunks, {sum(c['points'] for c in ch)} points, alpha_c {ch[-1]['alpha'] if ch else 0})"))
if ch:
    print(f"chunk wall times (s): first {ch[0]['t']:.1f}, median {statistics.median(c['t'] for c in ch):.1f}, last {ch[-1]['t']:.1f}; total {sum(c['t'] for c in ch):.0f}")

print("\n== #194 dev_02 (layout 0, old Newton), from raw I194-mac")
c194 = [json.loads(l) for l in open(os.path.expanduser("~/raw235/r/I194-mac/dev_02_family_arc.log")) if l.startswith('{"cmd":"arc_chunk"')]
n = 0
rf = 0
for c in c194:
    n += c["points"]
    rf += c["refused"]
    for lim in (2.0, 3.0, 3.5, 3.7):
        if c["alpha_end"] >= lim and not any(False for _ in []):
            pass
for lim in (2.0, 3.0, 3.5, 3.7):
    n = 0
    rf = 0
    for c in c194:
        n += c["points"]
        rf += c["refused"]
        if c["alpha_end"] >= lim:
            print(f"alpha_c >= {lim}: {n} points, {rf} refused, chunk {c['chunk']}, alpha_end {c['alpha_end']:.6f}")
            break
print(f"all: {sum(c['points'] for c in c194)} points, {sum(c['refused'] for c in c194)} refused, last alpha_end {c194[-1]['alpha_end']:.6f}")

print("\n== planted cases (arcplant)")
for f in sorted(glob.glob("plant_*.jsonl")):
    print(f)
    for line in open(f):
        if line.startswith('{"cmd":"arcplant'):
            d = json.loads(line)
            if d["cmd"] == "arcplant_run":
                print(f"   toy {d.get('toy', 1)} {d['norm']:8s} floor {d['floor']:.0e} points {d['points']:3d} refused {d['refused']:2d} stalled {d['stalled']} p_end {d['p_end']:.4f} max|x-p^2| {d['max_x_err']:.1e} max rel y {d['max_y_rel']:.1e}")
            else:
                print(f"   verdict P1 {d['P1']} P2 {d['P2']} ratio {d['ratio']}")

print("\n== steps taken at the cap ds_max, and theta_0, by group of chunks (arcdiag=1 runs to alpha_c 2.0; 9 accepted steps per chunk)")
for name, cap in (("dev_05_default_diag", 5.0), ("dev_07_dsmax10", 10.0), ("dev_07_dsmax20", 20.0), ("dev_07_dsmax50", 50.0)):
    ds, th = [], []
    for line in open(name + ".jsonl"):
        if line.startswith('{"cmd":"arc_steps"'):
            d = json.loads(line)
            ds += d["ds"]
            th += d["theta0"]
    print(f"{name} (ds_max {cap:g}): {len(ds)} steps, {sum(1 for x in ds if abs(x - cap) < 1e-9 * cap)} at the cap")
    for a, b in ((1, 4), (5, 8), (9, 12), (13, 16), (17, 21)):
        s_ds, s_th = ds[(a - 1) * 9:b * 9], th[(a - 1) * 9:b * 9]
        if s_ds:
            print(f"   chunks {a:2d}-{b:2d}: at the cap {sum(1 for x in s_ds if abs(x - cap) < 1e-9 * cap):3d} of {len(s_ds):3d}; median ds {statistics.median(s_ds):6.2f}; median theta_0 {statistics.median(s_th):.3f}")

print("\n== wall time of the runs of the table above (start to end of the script), seconds")
import datetime
for f in sorted(glob.glob("*.start")):
    e = f[:-6] + ".end"
    if os.path.exists(e):
        t0 = datetime.datetime.fromisoformat(open(f).read().strip().replace("Z", "+00:00"))
        t1 = datetime.datetime.fromisoformat(open(e).read().strip().replace("Z", "+00:00"))
        print(f"{f[:-6]:30s} {(t1 - t0).total_seconds():8.0f}")
