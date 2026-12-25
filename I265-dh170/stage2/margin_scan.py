import math
LMAX = math.log10(1.7976931348623157e308)
L2 = math.log10(2.0)
def accepted(d, nb, W, q0):
    # rungs q0, q0-W, ... floor -1000; finite when max_k log10|c_k 2^(qk)| < LMAX
    q = q0
    while True:
        lg = max(-(k + 1) * math.log10(d) + k * q * L2 for k in (0, nb - 1))
        if lg < LMAX or q <= -1000:
            return q, LMAX - lg
        q = max(q - W, -1000)
for name, nb in (("dd", 30), ("qd", 60)):
    W = max(1, 512 // nb)
    best = []
    x = 5.0
    # geometric scan over f64 grid points x = 5 + d, pole behind the start, path on to 10 (limit 10 - x -> q0 = 2)
    d = 2e-14
    while d < 1e-5:
        xa = 5.0 + d
        dd_ = xa - 5.0
        q, m = accepted(dd_, nb, W, 2)
        best.append((m, dd_, q))
        d *= 1.0005
    ovf = [b for b in best if b[0] > 0]
    ovf.sort()
    print(name, "nb", nb, "W", W, "closest to overflow (margin in decades, d, q):")
    for b in ovf[:4]:
        print("   ", f"{b[0]:.3f}", f"{b[1]:.6e}", b[2])
    # plain overflow distance
    print("   plain overflows below d =", f"{(1.7976931348623157e308) ** (-1 / nb):.4e}")
