"""A15: the shooting's rs and r_class series against the qd BVP star (eps = +1, omega = 0.75), rules P1 and P2.

Run from this folder: python3 series_p1p2.py [--mutate=scale]   (exit 1 if P1 or P2 fails)
--mutate=scale multiplies every relative difference by 1e10 before the rules are applied; both rules must then fail.
"""
import json
import sys

BAR, SLACK, ANCHOR = 1e-45, 1e4, 5.4e-37
MUT = 1e10 if "--mutate=scale" in sys.argv else 1.0


def s3q(path, eps=1):
    for line in open(path):
        if line.strip():
            r = json.loads(line)
            if r.get("eps") == eps and r.get("s3q"):
                return r["s3q"]
    raise SystemExit(f"{path}: no s3q record")


# name, file, r_norm, rs, r_class
RUNS = [
    ("declared", "run_04_rnorm100.jsonl", 100, 1e-8, 130),
    ("rs 1e-7", "run_06_n100_rs1e-7.jsonl", 100, 1e-7, 130),
    ("rs 3e-8", "run_06_n100_rs3e-8.jsonl", 100, 3e-8, 130),
    ("rs 3e-9", "run_06_n100_rs3e-9.jsonl", 100, 3e-9, 130),
    ("r_class 160", "run_06_n100_rclass160.jsonl", 100, 1e-8, 160),
    ("r_class 190", "run_06_n100_rclass190.jsonl", 100, 1e-8, 190),
    ("declared", "s3q.jsonl", 60, 1e-8, 90),
    ("rs 1e-7", "run_06_n60_rs1e-7.jsonl", 60, 1e-7, 90),
    ("r_class 120", "run_06_n60_rclass120.jsonl", 60, 1e-8, 120),
]
rows = []
print(f"{'r_norm':>6} {'setting':12} {'rs':>6} {'r_class':>7} {'rel P_c':>10} {'rel Z_c':>10} {'rel M':>10} {'shoot s':>8}")
for name, f, rn, rs, rc in RUNS:
    s = s3q(f)
    r = {k: s[k] * MUT for k in ("rel_pc", "rel_zc", "rel_m")}
    rows.append((name, rn, rs, rc, r))
    print(f"{rn:6d} {name:12} {rs:6.0e} {rc:7d} {r['rel_pc']:10.3e} {r['rel_zc']:10.3e} {r['rel_m']:10.3e} {s['wall_s']:8.0f}")

n100 = [r for r in rows if r[1] == 100]
ref = max(n100[0][4].values())
worst = max(max(r[4].values()) for r in n100)
p1_bar = all(max(r[4].values()) <= BAR for r in n100)
p1_slack = worst <= SLACK * ref
print(f"\nP1 (r_norm 100): largest relative P_c, Z_c, M over the {len(n100)} runs {worst:.2e}; every value <= {BAR:g}: "
      f"{'yes' if p1_bar else 'NO'}; largest <= {SLACK:g} x the declared run's largest ({ref:.2e}): {'yes' if p1_slack else 'NO'}")
p1 = p1_bar and p1_slack
p2 = True
for name, rn, rs, rc, r in rows:
    if rn == 60 and name != "declared":
        ratio = r["rel_m"] / ANCHOR
        ok = 0.1 <= ratio <= 10
        p2 &= ok
        print(f"P2 (r_norm 60, {name}): relative M {r['rel_m']:.3e}, ratio to {ANCHOR:g} = {ratio:.4f}: {'yes' if ok else 'NO'}")
print(f"\nP1 {'PASS' if p1 else 'FAIL'}   P2 {'PASS' if p2 else 'FAIL'}")
sys.exit(0 if p1 and p2 else 1)
