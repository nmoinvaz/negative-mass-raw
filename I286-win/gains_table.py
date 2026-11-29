# gains_table.py <raw folder> [--jobs=jobs.txt] [--lanes=lane] [--mutate=rc|hilo]
# Closing check and table of #286 part 2's stall scans (jobs.txt, one (h, B) per group). Run:
#   python -I -X utf8 gains_table.py C:\...\I286-win                                  (stage 1)
#   python -I -X utf8 gains_table.py C:\...\I286-win --jobs=jobs2.txt --lanes=lane2_   (stage 2)
# Checks (exit 1 if any fails): every group has runs/stallscan_B<B>_h<H>/stallscan_h<H>.json, its last stallscan rc is 0, the bisection
# ended with hi - lo <= 1e-12 and no stop, and all four lifetimes are present. Prints the table of the four T, both gains and the class
# by the declared threshold 2.0 (stall: both gains >= 2.0, prompt: both < 2.0, mixed otherwise), and each lane's stage time.
#   --mutate=rc    pretends the first group's last rc is 1 (the rc check must fire)
#   --mutate=hilo  pretends the first group's hi - lo is 2e-12 (the bisection check must fire)
import json
import os
import re
import sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mut = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
JOBS = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--jobs=")), "jobs.txt")      # stage 2: --jobs=jobs2.txt
LANES = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--lanes=")), "lane")        # stage 2: --lanes=lane2_
raw = args[0]
THR = 2.0


def last_rc(d, stem):
    if not os.path.isdir(d):
        return None
    rcs = sorted((f for f in os.listdir(d) if f.startswith(stem) and f.endswith(".rc")), key=lambda f: (len(f), f))
    return int(open(os.path.join(d, rcs[-1])).read().strip()) if rcs else None


groups = [l.split() for l in open(os.path.join(raw, JOBS)) if l.strip() and not l.startswith("#")]
rows, bad = [], []
for i, (H, B) in enumerate(groups):
    d = os.path.join(raw, "runs", f"stallscan_B{float(B):g}_h{float(H):g}")
    f = os.path.join(d, f"stallscan_h{float(H):g}.json")
    rc = last_rc(d, "stallscan")
    if mut == "rc" and i == 0:
        rc = 1
    if rc != 0:
        bad.append(("rc", H, B, rc))
    if not os.path.isfile(f):
        bad.append(("missing", H, B, f))
        continue
    r = json.load(open(f))[0]
    hl = 2e-12 if (mut == "hilo" and i == 0) else r["hi_lo"]
    if not (hl <= 1e-12 and r["stopped"] is None):
        bad.append(("bisection", H, B, hl, r["stopped"]))
    if set(r["T"]) != {"m6", "p6", "m8", "p8"}:
        bad.append(("T", H, B, sorted(r["T"])))
    gm, gp = r["gain_m"], r["gain_p"]
    cls = "stall" if (gm >= THR and gp >= THR) else "prompt" if (gm < THR and gp < THR) else "mixed"
    rows.append((float(H), float(B), r["ps"], hl, r["T"]["m6"]["T"], r["T"]["m8"]["T"], r["T"]["p6"]["T"], r["T"]["p8"]["T"], gm, gp, cls, r["secs"]))
rows.sort()
print("   h      B        p*_h          hi-lo     T(-1e-6) T(-1e-8)  T(+1e-6) T(+1e-8)  gain_m  gain_p  class   secs")
for h, B, ps, hl, a6, a8, b6, b8, gm, gp, cls, secs in rows:
    print(f"{h:<7g} {B:<6g} {ps:.10e} {hl:.1e} {a6:9.4f} {a8:8.4f} {b6:9.4f} {b8:8.4f} {gm:7.4f} {gp:7.4f}  {cls:<6} {secs:6.0f}")
print(f"groups {len(groups)}, rows {len(rows)}, failed checks {len(bad)}; classes: " + ", ".join(f"{c} {sum(1 for r in rows if r[10] == c)}" for c in ("stall", "prompt", "mixed")))
for b in bad:
    print("  FAIL", b)
logdir = os.path.join(raw, "logs")
for f in sorted(os.listdir(logdir)):
    if re.fullmatch(re.escape(LANES) + r"\d+(\.\d+)?\.log", f):
        n = tot = nz = 0
        last = ""
        for line in open(os.path.join(logdir, f), encoding="utf-8", errors="replace"):
            m = re.match(r"(\S+ \S+) lane \d+: h \S+ B \S+ rc=(-?\d+) (\d+) s", line)
            if m:
                n += 1
                tot += int(m.group(3))
                nz += int(m.group(2)) != 0
                last = m.group(1)
        print(f"{f}: {n} groups, {tot} s ({tot / 60:.1f} min) of stage time, nonzero rc {nz}, last ended {last}")
sys.exit(1 if bad else 0)
