"""
#501: evaluates T1 (README Part 2 addendum): each solver mutation at the T10 star, (L = 60, N = 541, rfar 2000) against the
unmutated base G_L60_N541, `lead` at rfar 100 against the unmutated run at rfar 100.  Bar (written before the runs):
a mutation fires when the converged root moves by >= 1e-7 or the constraint residual is >= 1e-6; a run whose Newton
iteration does not converge (last |ds| >= 1e-9) is reported as "no root", a different outcome from a shift.
Run from the raw folder:  python3 scripts/eval_t10_t1.py [logs/t10].  Exit 1 when a mutation is not seen.
"""
import os, re, sys

D = sys.argv[1] if len(sys.argv) > 1 else 'logs/t10'
pat = re.compile(r'RESULT .*?s = (\S+) ([+-]\S+)i constraint residual (\S+)')
itpat = re.compile(r'  it \d+: .*\|ds\| = (\S+)')


def read(tag):
    path = os.path.join(D, tag + '.log')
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


base = read('G_L60_N541')
base100 = read('T1_base_rfar100')
rows = [('qsign', base), ('omega', base), ('ell', base), ('kappa', base), ('moncrief', base), ('lead', base100)]
ok = True
print(f"base (rfar 2000): s = {base[0]:.12e}; base (rfar 100): s = {base100[0] if base100 else float('nan'):.12e}")
print(f"{'mutation':10s} {'dRe':>11s} {'dIm':>11s} {'|ds|':>10s} {'cres':>9s} {'last Newton |ds|':>17s}  verdict")
for name, b in rows:
    r = read('T1_' + name + ('_rfar100' if name == 'lead' else ''))
    if r is None or b is None:
        print(f"{name:10s} not complete")
        ok = False
        continue
    s, c, ds = r
    d = s - b[0]
    conv = ds is not None and ds < 1e-9
    if not conv:
        v = 'FIRES, no root (Newton not converged)'
    elif abs(d) >= 1e-7 or c >= 1e-6:
        v = 'FIRES (root moved or constraint residual)'
    else:
        v = 'NOT SEEN: T10 cannot see this ingredient'
        ok = False
    print(f"{name:10s} {d.real:11.3e} {d.imag:11.3e} {abs(d):10.3e} {c:9.2e} {ds:17.2e}  {v}")
print("T1:", "all six mutations seen" if ok else "at least one mutation not seen (reported, bar not changed)")
sys.exit(0 if ok else 1)
