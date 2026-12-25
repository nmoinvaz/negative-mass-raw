import sys, json, numpy as np, os
sys.path.insert(0, os.path.expanduser("~/w361/notes/wormhole_next"))
import mu_first_order as m
M = 5
xI = np.array(m.load_bg(M))
xC = np.array(json.load(open(os.path.expanduser("~/cld360/solver/inner_pert/data/first_order_hier_M5_xi0.2.json")))["x"])
print("x I34 ", xI.tolist()); print("x CLD ", xC.tolist()); print("diff", (xI - xC).tolist(), flush=True)
for name, x in (("CLD", xC), ("I34", xI)):
    for r1 in (0.2, 0.19):
        c = m.Ctx(M, x, r1, 1e-12)
        R = c._pass_params(np.zeros(4), np.zeros(4), np.zeros(4), False)
        K = R[1:7].T; r = R[0]
        X = np.linalg.solve(K[2:, 2:], np.column_stack([K[2:, :2], r[2:]]))
        rc = r[:2] - K[:2, 2:] @ X[:, 2]
        o = c.omega1()
        print(f"{name} r1 {r1}: raw r_l {r[:2]}, r_H {np.abs(r[2:]).max():.1e}, Schur-corrected r_l {rc}; omega1 {o['omega1']:.5f}; defl {['%.2e' % v for v in o['defl']]}", flush=True)
