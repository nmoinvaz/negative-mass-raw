import sys, numpy as np
sys.path.insert(0, '.')
import phantom_follow as F
from phantom_fd import star_of
for a in (1.5, 2.0, 3.0):
    P = star_of('/home/nathan/Source/negative-mass-raw/I10-rpi5/snap', a, -1)
    st = P.st
    rr = np.linspace(P.r0, P.R, 200001)
    al, am, phi, u = st.bg(rr)
    rh = F.half_radius(st)
    # wall: phi from 0.9 to 0.1 of phi_c
    ph0 = phi[0]
    r90 = rr[np.argmax(phi < 0.9*ph0)]; r10 = rr[np.argmax(phi < 0.1*ph0)]; r01 = rr[np.argmax(phi < 0.01*ph0)]
    iu = np.argmax(np.abs(u))
    print(f"a0={a} w={P.w:.6f} R={P.R} r0={P.r0} phic={ph0:.4f} r_half={rh:.4f} r90={r90:.3f} r10={r10:.3f} r1%={r01:.3f} rm={P.rm:.2f} max|u|={abs(u[iu]):.3f} at r={rr[iu]:.3f}; 1/max|u|={1/abs(u[iu]):.4f}; mesh nodes={st.sol.x.size}")
    for n in (250, 400, 550, 800):
        s = np.linspace(0,1,n); r = P.r0+(P.R-P.r0)*(0.6*s**2+0.4*s)
        h = np.diff(r); i = np.searchsorted(r, rh)
        print(f"   n={n}: h at r_half = {h[min(i,n-2)]:.4f}, pts in [r90,r10]={np.sum((r>r90)&(r<r10))}, pts in [0,r_half]={np.sum(r<rh)}, pts in [r_half,R] = {np.sum(r>rh)}")
