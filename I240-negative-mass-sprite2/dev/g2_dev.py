import sys, math
import an_dev as a, numpy as np
c=-1.5; h=0.002; X=12.0; Nn=int(round(X/h))
mut = tuple(sys.argv[1:])
P = a.Profile(c, X=X, mut=mut)
dR, dL = P.rays(h, Nn)
mem = P.mem
# linearized C++ along the + ray: dr_ss + f0_s dr_s + (r0/2) eps 2 phi0_s dphi_s + (dr/2) eps phi0_s^2 ; eps=-1, s = x+ ; delta f = 0
def cres(d, sg):
    s = np.arange(Nn+1)*h; x = sg*s/a.SQ2
    rho, A, f = a.ev.tortoise_rho(mem, 1.0, x)
    R = mem.R(rho); phis = sg*(a.SQ2/(rho**2+1))*A/a.SQ2        # dphi0/ds
    fs = np.gradient(-np.log(A), h, edge_order=2)               # f0 = -ln A
    dr, dph = d[0], d[2]
    drs = np.gradient(dr, h, edge_order=2); drss = np.gradient(drs, h, edge_order=2); dphs = np.gradient(dph, h, edge_order=2)
    res = drss + fs*drs + (dr/2)*(-1)*phis**2 + R*(-1)*phis*dphs
    sc = np.abs(drss).max() + np.abs(fs*drs).max() + np.abs(R*phis*dphs).max()
    sl = slice(5, Nn-5)
    return np.abs(res[sl]).max()/sc
print("C++ residual (relative to the largest term), + ray:", cres(dR, +1), " C-- on - ray:", cres(dL, -1))
