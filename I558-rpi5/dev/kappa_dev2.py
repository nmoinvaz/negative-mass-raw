import json, sys, numpy as np
import gzero558_lib as G
import realaxis554_star as rs
RF = (22, 24, 26, 28, 30, 34)
tg = [(k, G.STARS[k], G.start_sigma(k)[0]) for k in ('G0', 'U0', 'U1', 'U2')] + [('ref1.1812', 1.1812, json.load(open(G.hist_record(1.1812)))['root']['s'][1])]
for k, al, sg in tg:
    sigs = G.K_SIGS + (sg,)
    path = G.snap_path(al)
    out = {}
    for mut in (None, 'kappa'):
        ref = np.array([rs.Star(path, mut=mut, rm=20.0, rfar=110.0).scatter(s)['S'] for s in sigs])
        for rf in RF:
            S = np.array([rs.Star(path, mut=mut, rm=20.0, rfar=float(rf)).scatter(s)['S'] for s in sigs])
            out[(mut, rf)] = (np.abs(S - ref) / np.maximum(1, np.abs(ref)), np.abs(ref))
    print(k, al, 'sigmas', np.round(sigs, 5).tolist(), '|S110| (none)', np.round(out[(None, 22)][1], 3).tolist())
    for rf in RF:
        dn, dk = out[(None, rf)][0], out[('kappa', rf)][0]
        print(f'  r_far {rf}: rel none max {dn.max():.2e} (per sigma {" ".join(f"{x:.1e}" for x in dn)})  kappa max {dk.max():.2e} ratio {dk.max()/max(dn.max(),1e-16):.1e}')
