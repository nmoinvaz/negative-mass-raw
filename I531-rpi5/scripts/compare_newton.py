"""
#531: compare the NEWTON lines of two logs from indep_polar501_ell3.py, paired by start.
usage: python compare_newton.py A.log B.log --bar 1e-8
Exit 1 unless every start is in both logs, converged=yes in both, and |s_A - s_B| <= bar. Prints one line per start.
"""
import argparse, re, sys

def read(path):
    out = {}
    for ln in open(path):
        if ln.startswith('NEWTON'):
            m = re.search(r'start=(\S+) converged=(\w+) its=(\d+) s = (\S+) (\S+)i', ln)
            s = complex(float(m.group(4)), float(m.group(5)))
            out[m.group(1)] = (m.group(2) == 'yes', int(m.group(3)), s)
    return out

ap = argparse.ArgumentParser(); ap.add_argument('a'); ap.add_argument('b'); ap.add_argument('--bar', type=float, required=True)
x = ap.parse_args()
A, B = read(x.a), read(x.b)
bad = 0
for k in sorted(set(A) | set(B)):
    if k not in A or k not in B:
        print(f"COMPARE start {k}: missing in {'A' if k not in A else 'B'}"); bad += 1; continue
    d = abs(A[k][2] - B[k][2]); ok = A[k][0] and B[k][0] and d <= x.bar
    print(f"COMPARE start {k}: converged A {A[k][0]} B {B[k][0]}, its {A[k][1]}/{B[k][1]}, |s_A - s_B| = {d:.2e} (dRe {(A[k][2]-B[k][2]).real:+.2e}, dIm {(A[k][2]-B[k][2]).imag:+.2e}) bar {x.bar:g}: {'ok' if ok else 'FAIL'}")
    bad += (not ok)
print('ok' if not bad else 'FAIL'); sys.exit(1 if bad else 0)
