#!/usr/bin/env python3
"""K3 of this folder's README: the rpi5 rerun's located zeros against the logs of record.
    python k3cmp.py [--mutate=shift]     reads rpi5/*.log here and ../I532-rpi5/logs/real/<same>.log
"""
import glob, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
PAT = re.compile(r"^QNEWTON (\S+) .*?converged=(yes|no) its=(\d+) s = (\S+) (\S+)i .*?dist_ref=(\S+)", re.M)


def read(p):
    m = PAT.search(open(p).read())
    return m.group(1), m.group(2), int(m.group(3)), complex(float(m.group(4)), float(m.group(5))), float(m.group(6))


ok, n = True, 0
for f in sorted(glob.glob(os.path.join(HERE, "rpi5", "*.log"))):
    tag, cv, it, s, d = read(f)
    tag0, cv0, it0, s0, d0 = read(os.path.join(HERE, "..", "I532-rpi5", "logs", "real", os.path.basename(f)))
    s0 = s0 + (1e-12 if MUT == "shift" else 0)
    ds = abs(s - s0)
    good = ds <= 1e-15 and cv == cv0 and it == it0 and f"{d:.2e}" == f"{d0:.2e}"
    ok &= good; n += 1
    print(f"K3 {tag}: rerun converged={cv} its={it} offset {d:.2e}; record converged={cv0} its={it0} offset {d0:.2e}; |s - s_record| {ds:.1e} (bar 1e-15): {'PASS' if good else 'FAIL'}")
ok &= n == 2
print(f"K3 {'PASS' if ok else 'FAIL'} over {n} cells" + (f" (mutation {MUT})" if MUT else ""))
sys.exit(0 if ok else 1)
