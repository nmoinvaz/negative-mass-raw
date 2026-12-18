import sys, time, numpy as np
sys.path.insert(0, '/home/nathan/Source/negative-mass-i45-cld/solver/matter')
import ell_collapse as ec
def run0(A, n=2, dx=4e-4, Lg=0.05, rmax=30.0, t_end=15.0, cfl=0.3, eps=0.5, bh=0.9999, disp_tmin=7.0):
    l = 0
    r = ec.make_grid(dx, Lg, rmax)
    chi, X, Pt = ec.initial_data(r, A, 3.0, 1.0)
    L = 0.0
    Ne = n
    with np.errstate(all='ignore'):
        pw = np.stack([r ** (n - 1), r ** (2 * l - 1), r ** (n + 2 * l - 2), r ** (2 * l - 2), r ** Ne, r ** (Ne + 1)])
    pw[1, 0] = 0.0; pw[3, 0] = 0.0; pw[2,0] = 0.0
    mc = int(t_end / 0.01) + 10
    out = ec.evolve(r, chi, X, Pt, float(n), l, float(L), t_end, cfl, eps, bh, 0.01, disp_tmin, 0.1, 1e9, 0.0, 1, pw, 6.0, 1e-3*dx*cfl, mc, 0.0)
    return out, r
if __name__ == '__main__':
    A = float(sys.argv[1]); dx = float(sys.argv[2]); Lg = float(sys.argv[3])
    t0 = time.time(); out, r = run0(A, dx=dx, Lg=Lg); t1 = time.time()
    out, r = run0(A, dx=dx, Lg=Lg); t2 = time.time()
    print('N', len(r), 'status', out[0], 't', out[1], 'peak', out[2], 'first', round(t1-t0,1), 'second', round(t2-t1,2))
