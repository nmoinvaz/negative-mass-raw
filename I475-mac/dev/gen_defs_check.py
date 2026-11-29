import mpmath as mp
mp.mp.dps = 30
eta = lambda n: (1 - mp.mpf(2)**(1-n))*mp.zeta(n)
def nielsen_int(n, p, x):
    sgn = (-1)**(n+p-1)
    f = lambda t: mp.log(t)**(n-1) * mp.log(1 - x*t)**p / t
    return sgn*mp.quad(f, [0, mp.mpf(1)/2, 1]) / (mp.factorial(n-1)*mp.factorial(p))
def nielsen_series(n, p, x, N=400):
    # sum_{m1>...>mp>=1} x^m1 / (m1^(n+1) m2 ... mp)
    # nested harmonic by cumulative arrays
    cur = [mp.mpf(0)] + [mp.mpf(1)/m for m in range(1, N+1)]      # level p: 1/m   (for p == 1 this is the last factor)
    # build T_q(m) = sum_{m>m2>...} prod 1/m_i  for q-1 further indices
    T = [mp.mpf(1)]*(N+1)       # no further index: 1
    for _ in range(p-1):
        T2 = [mp.mpf(0)]*(N+1)
        acc = mp.mpf(0)
        for m in range(1, N+1):
            T2[m] = acc            # sum over m2 < m of (1/m2) * T[m2]
            acc += T[m]/m
        T = T2
    return sum(x**m * T[m] / mp.mpf(m)**(n+1) for m in range(1, N+1))
print('--- Nielsen integral representation vs series at |x| = 0.6')
x0 = -mp.mpf('0.6')*mp.exp(2j*mp.mpf('0.7'))
for (n,p) in ((1,2),(1,3),(2,2),(1,4),(2,3),(3,2)):
    a = nielsen_int(n,p,x0); b = nielsen_series(n,p,x0)
    print(n,p, mp.nstr(abs(a-b),3))
print('--- Li_n pieces: A_n + i B_n = Li_n(x) vs clcos/clsin;  G4..G7 vs polylog; derivative law')
for th in (mp.mpf('0.31'), mp.mpf('0.77'), mp.mpf('1.29')):
    a = mp.pi - 2*th
    x = -mp.exp(2j*th)
    G = {4: -mp.clsin(4,a)+2*eta(3)*th, 5: mp.clcos(5,a)+eta(5), 6: -mp.clsin(6,a), 7: mp.clcos(7,a)+eta(7)}
    ref = {4: mp.polylog(4,x).imag + 2*eta(3)*th, 5: mp.polylog(5,x).real + eta(5), 6: mp.polylog(6,x).imag, 7: mp.polylog(7,x).real + eta(7)}
    e1 = max(abs(G[k]-ref[k]) for k in G)
    # d/dtheta Li_n(x(theta)) = 2i Li_{n-1}
    e2 = 0
    for n in (3,4,5,6,7):
        d = mp.diff(lambda t: mp.polylog(n, -mp.exp(2j*t)), th)
        e2 = max(e2, abs(d - 2j*mp.polylog(n-1, x)))
    # derivative of the real generators themselves: G4' = Im(2i Li3) + 2 eta3 = 2 Re Li3 + 2 eta3 ; G5' = Re(2i Li4) = -2 Im Li4 ; G6' = 2 Re Li5 ; G7' = -2 Im Li6
    e3 = 0
    exp = {4: 2*(mp.polylog(3,x).real + eta(3)), 5: -2*mp.polylog(4,x).imag, 6: 2*mp.polylog(5,x).real, 7: -2*mp.polylog(6,x).imag}
    fn = {4: lambda t: -mp.clsin(4,mp.pi-2*t)+2*eta(3)*t, 5: lambda t: mp.clcos(5,mp.pi-2*t)+eta(5), 6: lambda t: -mp.clsin(6,mp.pi-2*t), 7: lambda t: mp.clcos(7,mp.pi-2*t)+eta(7)}
    for k in fn:
        e3 = max(e3, abs(mp.diff(fn[k], th) - exp[k]))
    print('theta', mp.nstr(th,3), 'G vs polylog', mp.nstr(e1,3), ' dLi_n law', mp.nstr(e2,3), ' dG_k law', mp.nstr(e3,3))
print('--- S_{n,p}(x(theta)) integral rep: derivative law d/dth S_{n,p} = 2i S_{n-1,p}, S_{0,p} = (-f)^p/p!')
for th in (mp.mpf('0.31'), mp.mpf('0.77'), mp.mpf('1.29')):
    x = -mp.exp(2j*th)
    f = mp.log(1-x)
    worst = 0
    for (n,p) in ((1,2),(1,3),(2,2),(1,4),(2,3),(3,2)):
        d = mp.diff(lambda t: nielsen_int(n,p,-mp.exp(2j*t)), th)
        prev = (-f)**p/mp.factorial(p) if n == 1 else nielsen_int(n-1,p,x)
        worst = max(worst, abs(d - 2j*prev))
    print('theta', mp.nstr(th,3), 'S derivative law', mp.nstr(worst,3))
