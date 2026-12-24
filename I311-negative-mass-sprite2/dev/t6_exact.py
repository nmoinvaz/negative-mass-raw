import sys, os
sys.argv = [sys.argv[0]]
sys.path.insert(0, os.path.expanduser('~/w311/notes/black_universe'))
import numpy as np
import eh_area as E
hs, fs, scm = E.hs, E.fs, E.scm
m = scm.member(E.TAG); ch = scm.solver_chart(m)
h = 0.0025
nw = int(round(E.WIN / h))
Uw = h * np.arange(-nw, nw + 1)
def gam(V, U): return hs.gaugeK(ch.par, ch.tab, V, U, *fs.XI(V), *fs.ETA(U))[0]
for Vs in E.VSHOOT:
    drw = np.array([gam(Vs, U) for U in Uw])
    drVw = np.array([(-gam(Vs + 2*h, U) + 8*gam(Vs + h, U) - 8*gam(Vs - h, U) + gam(Vs - 2*h, U)) / (12*h) for U in Uw])
    E._RD[('exg', h)] = dict(win={Vs: (drw, drVw)}, Uw=Uw) if ('exg', h) not in E._RD else E._RD[('exg', h)]
    E._RD[('exg', h)]['win'][Vs] = (drw, drVw)
    out = [E.shoot('exg', h, ep, Vs) for ep in E.EPSL]
    print(Vs, ['%.2e' % x for x in out])
