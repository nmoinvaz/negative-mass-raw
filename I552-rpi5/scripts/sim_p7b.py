"""Offline arithmetic for plant P7b (A3): #518's quadratic predictor and r1 rule, the ring guard 0.39 (1 - w) and the jump bar 0.05. Run with the venv python from this folder."""
src = open("scripts/sim_p7.py").read().split("for a1,a3,c in")[0]
exec(src)
P = lambda al: complex(3e-5 * (al - 1.2813), 0.06 + 3.2 * (1.30 - al) + 250 * (1.30 - al) ** 3)
for fit in (0, 0.8):
    print("fit", fit)
    prev = P(1.30)
    for r in run(P, 0.39, fit, end=1.2625):
        al = r[0]
        mv = abs(P(al) - prev)
        prev = P(al)
        print("  al %.4f Im p %.5f move %.5f (bar 0.05) guess err %.2e r1_in %.4f r1 %.4f wring %.4f ring fits %s" % (al, r[1].imag, mv, r[3], r[4], r[5], r[6], r[7]))
