#!/usr/bin/env python3
"""K3a, K3b, R1 of this folder's README from the rpi5 logs in rpi5/.
    python k3cmp.py K3a [--mutate=shift] | K3b [--mutate=old] | R1
"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(H, "..")
PAT = re.compile(r"^QNEWTON .*?converged=(yes|no) its=(\d+) s = (\S+) (\S+)i ", re.M)
MUT = next((a.split("=", 1)[1] for a in sys.argv[2:] if a.startswith("--mutate=")), None)


def z(p):
    m = PAT.search(open(p).read())
    return m.group(1) == "yes", complex(float(m.group(3)), float(m.group(4)))


mine = lambda t: z(os.path.join(H, "rpi5", t + ".log"))
cmd, ok = sys.argv[1], True
if cmd == "K3a":
    for t in ("p2_c_A_3a_L80_N721", "p2_c_B_3a_L80_N721"):
        (c1, s1), (c0, s0) = mine(t), z(os.path.join(RAW, "I541-rpi5", "logs", t + ".log"))
        s0 += 1e-12 if MUT == "shift" else 0
        good = c1 and c0 and abs(s1 - s0) <= 1e-15
        ok &= good
        print(f"K3a {t}: |s_rerun - s_record| = {abs(s1 - s0):.1e} (bar 1e-15): {'PASS' if good else 'FAIL'}")
    _, a = mine("p2_c_A_3a_L80_N721"); _, b = mine("p2_c_B_3a_L80_N721")
    print(f"    A - B: dRe {a.real - b.real:+.3e}, dIm {a.imag - b.imag:+.3e}")
elif cmd == "K3b":
    c, s = mine("K3b_A_u_plus1e-11_L80_N721")
    ref = z(os.path.join(RAW, "I532-rpi5", "logs", "real", "P1_3a_L80_N721.log"))[1] if MUT == "old" else mine("p2_c_A_3a_L80_N721")[1]
    ok = c and abs(s - ref) <= 1e-10
    print(f"K3b u + 1e-11 (smooth): converged {c}, |z - z_ref| = {abs(s - ref):.3e} (bar 1e-10){' against #532 old R130' if MUT == 'old' else ''}: {'PASS' if ok else 'FAIL'}")
elif cmd == "R1":
    c, s = mine("R1_A_u_alt1e-11_L80_N721"); _, a = mine("p2_c_A_3a_L80_N721")
    print(f"R1 u +-1e-11 at alternate stored nodes: converged {c}, z = {s.real:+.6e} {s.imag:+.9f} i, |z - z_A| = {abs(s - a):.3e} (reading, no bar)")
print(f"{cmd} {'PASS' if ok else 'FAIL'}" + (f" (mutation {MUT})" if MUT else ""))
sys.exit(0 if ok else 1)
