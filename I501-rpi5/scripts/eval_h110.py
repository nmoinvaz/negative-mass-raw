"""
#501 follow-on: evaluates F1-F7 and the U1 controls of README Addendum 3 (alpha_0 = 1.10) from logs/t10/{H,HX,U1}_*.log.
Bars are those of the README, fixed before any run at that star; nothing here is tuned.  Exit 1 when a required bar
(F1, F2, F3, F6) or a control fails.
Run from the raw folder:  python3 scripts/eval_h110.py [logs/t10]
"""
import glob, os, re, sys

RE_REF, IM_REF = 1.4415e-4, 0.0528
D = sys.argv[1] if len(sys.argv) > 1 else 'logs/t10'
pat = re.compile(r'RESULT .*?s = (\S+) ([+-]\S+)i constraint residual (\S+)')
itpat = re.compile(r'  it \d+: .*\|ds\| = (\S+)')


def read(path):
    """(s, cres, last |ds|) or None."""
    if not os.path.exists(path):
        return None
    ds, out = None, None
    for line in open(path):
        m = itpat.search(line)
        if m:
            ds = float(m.group(1))
        m = pat.search(line)
        if m:
            out = (complex(float(m.group(1)), float(m.group(2))), float(m.group(3)))
    return None if out is None else (out[0], out[1], ds)


def conv(r):
    return r is not None and r[2] is not None and r[2] < 1e-9


H = {os.path.basename(f)[:-4]: read(f) for f in sorted(glob.glob(os.path.join(D, 'H_*.log')))}
HX = {os.path.basename(f)[:-4]: read(f) for f in sorted(glob.glob(os.path.join(D, 'HX_*.log')))}
print(f"{'run':26s} {'Re s':>16s} {'Im s':>16s} {'cres':>9s} {'last |ds|':>10s}")
for k, r in {**H, **HX}.items():
    print(f"{k:26s} " + ("NO RESULT" if r is None else f"{r[0].real:16.10e} {r[0].imag:16.10e} {r[1]:9.2e} {r[2]:10.2e}"))
res = {}
Hc = {k: r for k, r in H.items() if conv(r)}
res['F1'] = len(Hc) == 6 and all(abs(r[0].real - RE_REF) <= 1e-7 and abs(r[0].imag - IM_REF) <= 1e-4 for r in Hc.values())
if Hc:
    re_ = [r[0].real for r in Hc.values()]
    im_ = [r[0].imag for r in Hc.values()]
    print(f"H: {len(Hc)}/6 converged; Re s in [{min(re_):.10e}, {max(re_):.10e}] spread {max(re_) - min(re_):.2e} "
          f"(bar {0.1 * min(re_):.2e}); Im s spread {max(im_) - min(im_):.2e} (bar 1e-6); "
          f"worst |Re - ref| {max(abs(x - RE_REF) for x in re_):.2e} (bar 1e-7), worst |Im - ref| {max(abs(x - IM_REF) for x in im_):.2e} (bar 1e-4)")
    res['F2'] = len(Hc) == 6 and min(re_) > 0 and max(re_) - min(re_) <= 0.1 * min(re_)
    res['F3'] = len(Hc) == 6 and max(im_) - min(im_) <= 1e-6
    for L in (40, 50, 60):
        row = [r[0] for k, r in Hc.items() if k.startswith(f'H_L{L}_')]
        if len(row) == 2:
            print(f"  fixed L = {L}: N-difference |ds| = {abs(row[0] - row[1]):.2e}")
else:
    res['F2'] = res['F3'] = False
allr = [r for r in {**H, **HX}.values()]
res['F6'] = bool(allr) and all(r is not None and r[1] <= 1e-6 for r in allr)
base = H.get('H_L50_N451')
for name, keys in (('F5', ['HX_L50_N451_rfar1000', 'HX_L50_N451_rfar4000', 'HX_L50_N451_drop350']),
                   ('F7', [f'HX_L50_N451_start_{c}' for c in ('c1', 'c2', 'c3', 'c4', 'ctr')])):
    if not conv(base) or any(k not in HX for k in keys):
        res[name] = None
        print(f"{name}: not complete")
        continue
    diffs = {k: (abs(HX[k][0] - base[0]) if conv(HX[k]) else float('inf')) for k in keys}
    res[name] = all(d <= 1e-7 for d in diffs.values())
    print(f"{name}: " + ", ".join(f"{k.split('N451_')[1]} {d:.2e}" for k, d in diffs.items()) + "  (bar 1e-7)")

print("controls U1 (against H_L50_N451; bar: shift >= 1e-7 or cres >= 1e-6; no root counted separately):")
ctl = True
for m in ('qsign', 'omega', 'ell', 'moncrief'):
    r = read(os.path.join(D, f'U1_{m}.log'))
    if r is None or not conv(base):
        print(f"  {m}: not complete")
        ctl = False
        continue
    d = r[0] - base[0]
    if not conv(r):
        v = 'FIRES, no root (Newton not converged)'
    elif abs(d) >= 1e-7 or r[1] >= 1e-6:
        v = 'FIRES'
    else:
        v = 'NOT SEEN'
        ctl = False
    print(f"  {m:9s} dRe {d.real:10.3e} dIm {d.imag:10.3e} |ds| {abs(d):9.3e} cres {r[1]:8.2e}  {v}")
print()
for k in ('F1', 'F2', 'F3', 'F5', 'F6', 'F7'):
    print(f"{k}: {'not complete' if res[k] is None else ('MET' if res[k] else 'NOT MET')}")
print("controls:", 'all fire' if ctl else 'a control is missing or not seen')
req = all(res[k] for k in ('F1', 'F2', 'F3', 'F6')) and ctl
print("confirmed at 1.10 (F1-F3, F6; F0 and the noise test are read from their logs):", 'YES' if req else 'NO')
sys.exit(0 if req else 1)
