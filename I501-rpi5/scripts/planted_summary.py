"""Table of the planted mini-BS mode against the reference (-5.35350e-5 + 0.11951908i, #6 via RESULTS.md l. 491).
Reads logs/planted/scan3.log (L-scan, N ~ 7-9 L) and the L = 50, N = 351 development run; prints the differences."""
import re, sys
ref = complex(-5.35350e-5, 0.11951908)
rows = []
for path in sys.argv[1:]:
    for line in open(path):
        m = re.match(r"L=\s*([\d.]+) N=\s*(\d+): s = ([-+\d.e]+) ([-+\d.e]+)i\s+cres=([\d.e+-]+)", line)
        if m:
            L, N = float(m.group(1)), int(m.group(2))
            s = complex(float(m.group(3)), float(m.group(4)))
            rows.append((L, N, s, float(m.group(5))))
print(f"reference s = {ref.real:.5e} {ref.imag:+.8f}i")
print(f"{'L':>5} {'N':>4} {'Re s':>15} {'Im s':>15} {'dRe':>10} {'dIm':>10} {'cres':>8}")
for L, N, s, c in rows:
    d = s - ref
    print(f"{L:5.0f} {N:4d} {s.real:15.9e} {s.imag:15.9f} {d.real:10.2e} {d.imag:10.2e} {c:8.1e}")
