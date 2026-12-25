"""exploratory (no declared rule): mu_1 evaluated off the zero, M = 5, background B, r1 0.2, rtol 1e-12:
how much of the grid spread of mu_1 comes from the 2e-4 noise of mu_0?"""
import sys, os, json
sys.path.insert(0, os.path.expanduser("~/w361/notes/wormhole_next"))
import numpy as np, mu_first_order as m
M = 5
x = m.load_bg(M, "cld")
c = m.Ctx(M, x, 0.2, 1e-12)
c.refine()
o = c.omega1()
base = -1.0018995
for d in (-4e-4, -2e-4, 0.0, 2e-4, 4e-4):
    S, dS, a = c.smatrix(base + d, True)
    sh = c.shift(base + d, S, a, True, o["dx"])
    print(json.dumps(dict(mu=base + d, mu1=float(sh["lam1"]), sv=sh["sv"])), flush=True)
