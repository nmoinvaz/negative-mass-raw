import math, sys
sys.path.insert(0, ".")
argv, sys.argv = sys.argv, sys.argv[:1]
import numpy as np
import bh_phantom_endstate as be
import settled_mass as sm
sys.argv = argv
h = float(argv[1]); XP = 14.0
for w3, C in ((0.0125, 0.0506), (0.00625, 0.0358), (0.0125, 0.0)):
    Np = int(round(XP / h))
    d, eps, meta = be.g_data(dict(C=C, w3=w3, eps3=-1.0), Np, int(round(3.0 / h)), h)
    M = be.March(2, eps, h, Np, be.cubic_left(d.Sm, h), 0.02)
    Sp = np.ascontiguousarray(d.Sp[:, :Np + 1])
    rows = [Sp.copy()]
    old, dold = Sp.copy(), np.zeros(Np + 1, np.uint8)
    for j in (1, 2):
        new, dnew = np.empty_like(old), np.zeros_like(dold)
        new[:, 0] = M.left(j * h)
        sm.row_step2(old, new, dold, dnew, h, h, M.par, M.eps, M.rcut, 1e300)
        rows.append(new.copy()); old, dold = new, dnew
    r0, r1, r2 = rows[0][0], rows[1][0], rows[2][0]
    rm = (-3 * r0 + 4 * r1 - r2) / (2 * h)
    rp = np.gradient(r0, h, edge_order=2)
    Mr = 0.5 * r0 * (1 + 2 * np.exp(rows[0][1]) * rp * rm)
    dv = 2 * rp / (1 - 2 * Mr / r0)
    for x in (4.0, 5.0, 5.5 - 3 * w3, 5.5, 5.5 + 3 * w3, 6.0, 8.0):
        i = int(round(x / h))
        print(f"w3 {w3} C {C}: x+ {x:.4f}: r {r0[i]:.6f}, r_+ {rp[i]:+.6f}, M {Mr[i]:.6f}, dv/dx+ {dv[i]:.6f}")
