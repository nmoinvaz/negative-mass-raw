import numpy as np
from p1 import A_nu, graded
R1, R2 = 0.5, 1.5; D = R2 - R1
C = 1.3
g  = lambda r: -C*np.sin(np.pi*(r-R1)/D)**2
g1 = lambda r: -C*np.pi/D*np.sin(2*np.pi*(r-R1)/D)
g2 = lambda r: -2*C*(np.pi/D)**2*np.cos(2*np.pi*(r-R1)/D)
xg, wg = np.polynomial.legendre.leggauss(400)
r = (R2-R1)/2*xg + (R2+R1)/2; w = (R2-R1)/2*wg
a = 8*g(r)+2*r*g1(r); b = 4*g(r)+6*r*g1(r)+r**2*g2(r)
print('analytic L', np.sum(w*r/16*A_nu(a,b)))
for K in (8, 16, 32, 64, 128):
    x = np.linspace(R1, R2, K+1); h = np.diff(x)
    gn = g(x); s = np.diff(gn)/h
    q = 8; gx, gw = np.polynomial.legendre.leggauss(q)
    tot = 0
    for i in range(K):
        rn = h[i]/2*gx + (x[i]+x[i+1])/2; wn = h[i]/2*gw
        gg = gn[i] + s[i]*(rn - x[i]); aa = 8*gg + 2*rn*s[i]; bb = 4*gg + 6*rn*s[i]
        tot += np.sum(wn*rn/16*A_nu(aa, bb))
    sl = np.concatenate([[0], s, [0]]); jumps = np.abs(np.diff(sl))
    tot += np.sum(np.pi/32*x**3*jumps)
    print(K, tot)
