# the options-off output of the new offgrid binary against the one built from the unmodified HEAD offgrid.rs (same pins): every line of `scan` over the 818 grid points, byte for byte
import json, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import select27
new, old = sys.argv[2], sys.argv[3]
recs, main, floor, rising, small = select27.select(sys.argv[1])
by = {}
for (f, c) in main: by.setdefault(f, []).append(c)
n = bad = 0
for f, cs in sorted(by.items()):
    outs = []
    for b in (new, old):
        p = subprocess.run(["nice", "-n", "10", b, "scan", "--prec", "dd", "--mode", "conserve", "--fi", repr(f), "--c", ",".join(repr(c) for c in cs)], capture_output=True, text=True,
                           env=dict(os.environ, OMP_NUM_THREADS="1", RAYON_NUM_THREADS="1"))
        outs.append(p.stdout.splitlines())
    for a, b in zip(*outs):
        n += 1
        bad += a != b
    if len(outs[0]) != len(outs[1]):
        bad += 1
print(f"{n} lines; {bad} differ")
sys.exit(1 if bad or n != 818 else 0)
