import sys, time, os
exec(open(os.path.join(os.path.dirname(__file__), "d2.py")).read().split("t0 = time.time()\na = jets")[0])
def eval_block_eta(G):
    F1 = d(G); F2 = d(F1)
    jets = dict(zip(JETS, cci.jets_rho1(G, F1, F2, Z)))
    pw = {}
    def power(s, k):
        if (s, k) not in pw:
            pw[(s, k)] = jets[s] ** k
        return pw[(s, k)]
    out = {}
    for key, P in cci.block_polys().items():
        acc = Ser.of(0)
        for mon, co in P.terms():
            term = Ser.of(kf(co))
            for s, k in zip(JETS, mon):
                if k:
                    term = term * power(s, k)
            acc = acc + term
        out[key] = acc
    return out, jets[cci.JUR]
f, g, K = sp.Rational(2), sp.Rational(1), int(sys.argv[1]) if len(sys.argv) > 1 else 8
t0 = time.time()
a = jets_taylor(f, g, K)
G = Ser({(n, 0): a[n] for n in range(K + 1)}, K + 1)
e, ur = eval_block_eta(G)
for k, v in e.items():
    print(k, v, [(n, str(c)) for (n, j), c in sorted(v.c.items())][:4])
print("ur", ur, [(n, str(c)) for (n, j), c in sorted(ur.c.items())][:3])
D = cci.det_ser(e)
print("det", D, "known zero:", D.known_zero())
rtx, rtr, rxx, rxr, rrr = e[(0, 1)], e[(0, 2)], e[(1, 1)], e[(1, 2)], e[(2, 2)]
Delta = rxr * rxr - rxx * rrr
print("Delta", Delta, [(n, str(c)) for (n, j), c in sorted(Delta.c.items())][:4])
sq = Delta.sqrt()
print("sqrt", sq, [(n, str(c)) for (n, j), c in sorted(sq.c.items())][:4])
print("rxr", [(n, str(c)) for (n, j), c in sorted(rxr.c.items())][:3])

def pair_eta(e, ur):
    rtx, rtr, rxx, rxr, rrr = e[(0, 1)], e[(0, 2)], e[(1, 1)], e[(1, 2)], e[(2, 2)]
    Delta = rxr * rxr - rxx * rrr
    sq = Delta.sqrt()
    n1, n2 = -rxr + sq, -rxr - sq
    nb = n1 if n1.val <= n2.val else n2
    s_big = nb / rrr
    s_small = (rxx / rrr) / s_big
    def kap(s):
        kr = rxr + s * rrr
        f = ur / kr
        return ((rtx + s * rtr) * f, (rxx + s * rxr) * f, ur)
    return kap(s_big), kap(s_small), Delta, sq
kb, ks, Delta, sq = pair_eta(e, ur)
def show(name, S, n=5):
    print(name, S, [(m, str(c)) for (m, j), c in sorted(S.c.items())][:n])
for nm, kk in (("big", kb), ("small", ks)):
    for i, c in enumerate(kk): show(f"k_{nm}[{i}]", c, 3)
dk = d
Ob = cci.frob_rho1(*kb, dk, Z)
Os = cci.frob_rho1(*ks, dk, Z)
show("O_big", Ob, 4); show("O_small", Os, 4); show("prod", Ob * Os, 5)
