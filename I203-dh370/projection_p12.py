"""Projection of the 126-record pass at rtol 1e-12 (#203) from the rows done so far.
  python3 projection_p12.py rows_p12.jsonl ../negative-mass/notes/warp/conical_kappa_ends_records.json NOW_UTC_HHMM
Each remaining record costs T2(C) f(F_inf): T2 the mean time of the F_inf = +-2 records at the same |C| (interpolated in log C),
f a factor per F_inf taken from the six (rows_amended_six.jsonl, scaled by the load ratio) with a low and a high value; |C| below the smallest |C| of the F_inf = +-2 records takes that record's time."""
import json, math, statistics as st, sys

rows = [json.loads(l) for l in open(sys.argv[1])]
recs = json.load(open(sys.argv[2]))
recs = recs if isinstance(recs, list) else recs.get("records", recs)
keys = [(float(r["fi"]), float(r["c"][0] if isinstance(r["c"], list) else r["c"])) for r in recs]
t = {(float(r["fi"]), float(r["c"])): r["amended"]["runs"]["1e-12"]["t"] for r in rows}
done = [k for k in keys if k in t]
ts = [t[k] for k in done]
print(f"records done {len(done)} of {len(keys)}; total {sum(ts):.0f} s = {sum(ts)/3600:.2f} h")
print(f"time per record: mean {st.mean(ts):.0f} s, median {st.median(ts):.0f} s, min {min(ts):.0f} s, max {max(ts):.0f} s, sd {st.pstdev(ts):.0f} s")
print("| F_inf | records done | total | mean | min | max |\n|---|---|---|---|---|---|")
for fi in sorted({k[0] for k in done}):
    g = [t[k] for k in done if k[0] == fi]
    print(f"| {fi:g} | {len(g)} | {sum(g):.0f} s | {st.mean(g):.0f} s | {min(g):.0f} s | {max(g):.0f} s |")

mir = [(c, t.get((2.0, c)), t.get((-2.0, -c))) for c in sorted({abs(k[1]) for k in done if abs(k[0]) == 2})]
bad = []
by = {(float(r["fi"]), float(r["c"])): r["amended"]["runs"]["1e-12"] for r in rows}
for c in sorted({abs(k[1]) for k in done if abs(k[0]) == 2}):
    a, b = by.get((2.0, c)), by.get((-2.0, -c))
    if a and b and not all(a[x] == b[x] for x in ("acc", "rej", "complex", "bound_rej", "eta_end", "kappa_end", "eta_e")):
        bad.append(c)
print(f"mirror pairs (2, C) and (-2, -C) done: {sum(1 for m in mir if m[1] and m[2])}; pairs whose step counts and eta_end, kappa_end, eta_e differ: {bad or 'none'}")

T2 = sorted((abs(k[1]), st.mean([t[x] for x in ((2.0, abs(k[1])), (-2.0, -abs(k[1]))) if x in t])) for k in done if abs(k[0]) == 2)
T2 = sorted(set(T2))

def t2(c):
    x = math.log10(max(c, T2[0][0]))
    pts = [(math.log10(a), b) for a, b in T2]
    if x <= pts[0][0]:
        return pts[0][1]
    if x >= pts[-1][0]:
        return pts[-1][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

# (low, central, high): F_inf = 3 from the two done; 4 to 16 from (5, 3e4) and (16, 1e6) of the six; 24, 32 between 16 and 64; 64, 128 from (64, 1e6) and (128, -3e4)
F = {3.0: (0.76, 0.85, 0.94), 4.0: (0.5, 0.7, 0.9), 5.0: (0.4, 0.55, 0.8), 6.0: (0.4, 0.55, 0.8), 8.0: (0.4, 0.55, 0.8), 12.0: (0.4, 0.55, 0.8),
     16.0: (0.4, 0.55, 0.8), 24.0: (0.02, 0.2, 0.55), 32.0: (0.02, 0.2, 0.55), 64.0: (0.01, 0.03, 0.05), 128.0: (0.01, 0.03, 0.05)}
rem = [k for k in keys if k not in t]
tot = [sum(t2(abs(k[1])) * F[k[0]][i] for k in rem) for i in range(3)]
done_s = sum(ts)
print(f"remaining records {len(rem)}; remaining time low/central/high {tot[0]/3600:.1f} / {tot[1]/3600:.1f} / {tot[2]/3600:.1f} h; all 126 {(done_s+tot[0])/3600:.1f} / {(done_s+tot[1])/3600:.1f} / {(done_s+tot[2])/3600:.1f} h of run time")
now = sys.argv[3]
h, m = int(now[:2]), int(now[2:])
import datetime
base = datetime.datetime(2026, 12, 24, h, m)
for name, v in zip(("low", "central", "high"), tot):
    print(f"projected end {name}: {(base + datetime.timedelta(seconds=v)).strftime('%Y-%m-%d %H:%M')} UTC")
