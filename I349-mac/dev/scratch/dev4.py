import sys
sys.path.insert(0, "/Users/nathan/Source/negative-mass-i349/notes/warp")
_a = sys.argv; sys.argv = _a[:1]
import conical_closure_eta0 as ce
sys.argv = _a
for kind in ("generic", "pm1", "even"):
    a, K, _ = ce.jets(kind, ce.NMAX[kind])
    nfull = ce.NMAX[kind]
    full = ce.obs(kind)[0]
    m = nfull - 1
    for variant in ("clean", "over2", "drop_m-1", "drop_m"):
        aa = list(a[:m + 1])
        over = 0
        if variant == "over2": over = 2
        if variant == "drop_m-1": aa[m - 1] = K(0)
        if variant == "drop_m": aa[m] = K(0)
        ob = ce.obstruction(aa, K, wsign=ce.WSIGN[kind], over=over)
        res = []
        for nm in ("Op", "Om"):
            s_, t_ = ob[nm], full[nm]
            top = min(s_.prec, t_.prec)
            lo = min(list(s_.d) + list(t_.d) + [top])
            diff = [n for n in range(lo, top) if s_.d.get(n, 0) != t_.d.get(n, 0)]
            res.append((nm, s_.prec, top, diff))
        print(kind, m, variant, res)
