import sys, os
sys.argv = [sys.argv[0], 'check', '--cache=' + os.path.expanduser('~/out311/raw/I311-negative-mass-sprite2/dev/cache_a'), '--h=0.005,0.0025']
sys.path.insert(0, os.path.expanduser('~/w311/notes/black_universe'))
import eh_area as E
h = E.HL[-1]
for nm in list(E.CLASSES) + [X + '+gam' for X in E.CLASSES]:
    c1 = E.reading(nm)['c1th'][0.5]; sc = E.sc_of(c1)
    out = []
    for Vs in E.VSHOOT:
        c = [E.shoot(nm, h, ep, Vs) for ep in E.EPSL]
        ext = 2 * c[-1] - c[-2]
        ext2 = (8 * c[-1] - 6 * c[-2] + c[-3]) / 3.0     # removes eps and eps^2
        out.append(f"V={Vs:g}: ext1 {abs(ext - c1) / sc:.1e} ext2 {abs(ext2 - c1) / sc:.1e}")
    print(nm, "; ".join(out))
