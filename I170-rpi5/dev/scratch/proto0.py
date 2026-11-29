import numpy as np, time, sys
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss

def S(x):
    x = np.asarray(x, float)
    def f(y):
        out = np.zeros_like(y); m = y > 0
        out[m] = np.exp(-1.0/y[m]); return out
    a, b = f(x), f(1-x)
    return a/(a+b)
def dS(x):
    x = np.asarray(x, float)
    def f(y):
        out = np.zeros_like(y); m = y > 0
        out[m] = np.exp(-1.0/y[m]); return out
    def df(y):
        out = np.zeros_like(y); m = y > 0
        out[m] = np.exp(-1.0/y[m])/y[m]**2; return out
    a, b, da, db = f(x), f(1-x), df(x), df(1-x)
    return (da*(a+b) - a*(da-db)*1.0 + 0*a)/(a+b)**2 if False else (da*b + a*db)/(a+b)**2

def gl_nodes(lo, hi, panels, order=10):
    x, w = leggauss(order)
    edges = np.linspace(lo, hi, panels+1)
    s = np.concatenate([(edges[i]+edges[i+1])/2 + (edges[i+1]-edges[i])/2*x for i in range(panels)])
    ww = np.concatenate([(edges[i+1]-edges[i])/2*w for i in range(panels)])
    return s, ww

def run(H, Hp, J, Jp, s, tgrid, rtol=1e-12, atol=1e-13):
    n = len(s); r2 = np.sqrt(2.0)
    p0 = -1 - s/r2; q0 = -1 + s/r2
    sig = H(p0)*J(q0)
    y0 = np.concatenate([p0, q0, r2*np.exp(sig), np.exp(sig), (Hp(p0)*J(q0)+H(p0)*Jp(q0))/r2])
    def rhs(t, Y):
        p, q, y, A, Ad = Y[:n], Y[n:2*n], Y[2*n:3*n], Y[3*n:4*n], Y[4*n:]
        Hv, Hpv, Jv, Jpv = H(p), Hp(p), J(q), Jp(q)
        e = np.exp(-2*Hv*Jv)
        return np.concatenate([1/y, y*e/2, 2*Hpv*Jv, Ad, 2*Hpv*Jpv*e*A])
    sol = solve_ivp(rhs, (0, tgrid[-1]), y0, method='DOP853', t_eval=tgrid, rtol=rtol, atol=atol)
    assert sol.success, sol.message
    Y = sol.y.reshape(5, n, len(tgrid))
    return Y, sol.nfev

if __name__ == '__main__':
    h = j = 1.5
    H = lambda p: h*S(p); Hp = lambda p: h*dS(p); J = lambda q: j*S(q); Jp = lambda q: j*dS(q)
    for panels in (24, 48):
        s, w = gl_nodes(-3, 3, panels)
        t0 = time.time()
        tg = np.array([0, 2, 4, 6, 8, 10.0])
        Y, nf = run(H, Hp, J, Jp, s, tg)
        Lp = (Y[4]*w[:, None]).sum(0)
        print(panels, 'time', round(time.time()-t0, 2), 'nfev', nf, 'Lp', Lp, 'Lp(10)-4.5', Lp[-1]-4.5, 'minA', Y[3].min())
