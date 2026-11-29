#!/usr/bin/env python3
"""dev scaffold 6 (#428): symbolic g (the field generator F of #347's Q(F, C, B)) on the F(0) = 1 family: time and result."""
import sys, os, runpy, time
sys.argv = [sys.argv[0], "--no-controls"]
HERE = os.path.expanduser("~/Source/negative-mass-i428/notes/warp")
sys.path.insert(0, HERE)
G = runpy.run_path(os.path.join(HERE, "conical_closure_eta0_ind2.py"), run_name="ind2")
e, cci, Ser, kf = G["e"], G["cci"], G["Ser"], G["kf"]
import sympy as sp
print("FV", cci.FV, "kfe F", cci.kfe("F").as_expr(), type(cci.kfe("F")))
K = 12
t0 = time.time()
gk = cci.kfe("F")
a, sl = G["jets_pm1"](1, gk, K)
print("jets", time.time() - t0)
print("a2", sp.factor(a[2].as_expr()), "a3", sp.factor(a[3].as_expr()))
print("slopes", [sp.factor(s.as_expr()) for s in sl])
Gs = Ser({(n, 0): c for n, c in a.items()}, K + 1)
en, ur = e.eval_block_eta(Gs)
print("block", time.time() - t0)
kb, ks, Delta, sq = e.pair_eta(en, ur)
print("pair", time.time() - t0, "Delta lead", Delta.c.get((0, 0)).as_expr() if (0,0) in Delta.c else None)
Om, Op = e.frob(kb), e.frob(ks)
print("frob", time.time() - t0, "prec", Om.prec, Op.prec)
for n in range(Om.val, Om.val + 1):
    print("Om", n, sp.factor(Om.c.get((n, 0), kf(0)).as_expr()))
