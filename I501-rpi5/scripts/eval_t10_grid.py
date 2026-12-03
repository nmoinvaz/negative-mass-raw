"""
#501: evaluates the acceptance bars A1-A7 of README Part 2 from logs/t10/{G,X}_*.log.  Bars are those of the README
(fixed before any eigenvalue run); nothing here is tuned.  Exit 1 when a required bar (A1, A2, A3, A6) fails.

Run from the raw folder:  python3 scripts/eval_t10_grid.py [logs/t10]
Reading of the table for the starts (A7): the README says "five box starts reach the same root"; the same bar as A5
(1e-7 from the base run G at L = 60, N = 541) is applied, and a start that does not converge counts as not reaching it.
"""
import glob, os, re, sys

S_REF = 9.92681e-5 + 0.0190681j
D = sys.argv[1] if len(sys.argv) > 1 else 'logs/t10'
pat = re.compile(r'RESULT .*?s = (\S+) ([+-]\S+)i constraint residual (\S+)')


itpat = re.compile(r'  it \d+: .*\|ds\| = (\S+)')


def read(path):
    """(s, constraint residual); None when there is no RESULT line or the last Newton step is not below 1e-9 (A1)."""
    ds, out = None, (None, None)
    for line in open(path):
        m = itpat.search(line)
        if m:
            ds = float(m.group(1))
        m = pat.search(line)
        if m:
            out = complex(float(m.group(1)), float(m.group(2))), float(m.group(3))
    return out if ds is not None and ds < 1e-9 else (None, None)


runs = {}
for f in sorted(glob.glob(os.path.join(D, '[GX]_*.log'))):
    runs[os.path.basename(f)[:-4]] = read(f)

G = {k: v for k, v in runs.items() if k.startswith('G_')}
X = {k: v for k, v in runs.items() if k.startswith('X_')}
print(f"{'run':28s} {'Re s':>16s} {'Im s':>16s} {'|s - s_ref|':>12s} {'cres':>9s}")
for k, (s, c) in {**G, **X}.items():
    if s is None:
        print(f"{k:28s} {'NO ROOT':>16s}")
    else:
        print(f"{k:28s} {s.real:16.10e} {s.imag:16.10e} {abs(s - S_REF):12.3e} {c:9.2e}")

ok = True
Gs = {k: v for k, v in G.items() if v[0] is not None}
res = {}
res['A1'] = len(Gs) == 6 and all(abs(s - S_REF) <= 1e-6 for s, _ in Gs.values())
re_ = [s.real for s, _ in Gs.values()]
im_ = [s.imag for s, _ in Gs.values()]
if Gs:
    spre, spim = max(re_) - min(re_), max(im_) - min(im_)
    res['A2'] = len(Gs) == 6 and min(re_) > 0 and spre <= 0.1 * min(re_)
    res['A3'] = len(Gs) == 6 and spim <= 1e-6
    print(f"G: {len(Gs)}/6 runs with a root; Re s in [{min(re_):.10e}, {max(re_):.10e}] spread {spre:.2e} "
          f"(bar {0.1 * min(re_):.2e}); Im s spread {spim:.2e} (bar 1e-6)")
    base = Gs.get('G_L60_N541', (None,))[0]
    for L in (50, 60, 70):
        row = [(k, s) for k, (s, _) in Gs.items() if k.startswith(f'G_L{L}_')]
        if len(row) == 2:
            print(f"  fixed L = {L}: N-difference |ds| = {abs(row[0][1] - row[1][1]):.2e}")
    for N_, ks in (('9 L', ['G_L50_N451', 'G_L60_N541', 'G_L70_N631']), ('12 L', ['G_L50_N601', 'G_L60_N721', 'G_L70_N841'])):
        v = [Gs[k][0] for k in ks if k in Gs]
        if len(v) == 3:
            print(f"  N = {N_}: L-spread Re {max(x.real for x in v) - min(x.real for x in v):.2e}, "
                  f"Im {max(x.imag for x in v) - min(x.imag for x in v):.2e}")
else:
    base = None
    res['A2'] = res['A3'] = False
res['A6'] = bool(runs) and all(c is not None and c <= 1e-6 for _, c in runs.values())

ext = {k: v for k, v in X.items() if not k.startswith('X_L60_N541_start')}
sts = {k: v for k, v in X.items() if k.startswith('X_L60_N541_start')}
for name, grp, need in (('A5', ext, 3), ('A7', sts, 5)):
    if base is None or len(grp) < need:
        res[name] = None
        print(f"{name}: not complete ({len(grp)}/{need} runs)")
        continue
    diffs = {k: (abs(s - base) if s is not None else float('inf')) for k, (s, _) in grp.items()}
    res[name] = all(d <= 1e-7 for d in diffs.values())
    print(f"{name}: " + ", ".join(f"{k.split('L60_N541_')[1]} {d:.2e}" for k, d in diffs.items()) + "  (bar 1e-7)")

print()
for k in ('A1', 'A2', 'A3', 'A5', 'A6', 'A7'):
    print(f"{k}: {'not complete' if res[k] is None else ('MET' if res[k] else 'NOT MET')}")
req = all(res[k] for k in ('A1', 'A2', 'A3', 'A6'))
print("confirmed (A0-A3, A6):", 'YES' if req else 'NO')
sys.exit(0 if req else 1)
