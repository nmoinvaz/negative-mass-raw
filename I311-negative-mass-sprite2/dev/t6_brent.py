import sys, os
sys.argv = [sys.argv[0]]
sys.path.insert(0, os.path.expanduser('~/w311/notes/black_universe'))
import numpy as np
from scipy.optimize import brentq
import eh_area as E
hs, fs, scm = E.hs, E.fs, E.scm
m = scm.member(E.TAG); ch = scm.solver_chart(m)
def gam(V, U): return hs.gaugeK(ch.par, ch.tab, V, U, *fs.XI(V), *fs.ETA(U))[0]
def gamV(V, U, d=1e-4): return (-gam(V+2*d,U)+8*gam(V+d,U)-8*gam(V-d,U)+gam(V-2*d,U))/(12*d)
for Vs in (0.5, 2.9):
    r0 = hs.jetsK(Vs, 0.0, ch.par, ch.tab, 0.0)[2]
    for ep in (1.0, 0.25, 1/16, 1/64, 1/256, 1/1024):
        f = lambda U: hs.jetsK(Vs, U, ch.par, ch.tab, 0.0)[3] + ep*gamV(Vs, U)
        Us = brentq(f, -0.06, 0.06, xtol=1e-16)
        rt = hs.jetsK(Vs, Us, ch.par, ch.tab, 0.0)[2] - r0 + ep*gam(Vs, Us)
        print(Vs, ep, 'U*/eps', Us/ep, 'e', rt/ep)
