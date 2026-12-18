import sys, time, numpy as np
sys.path.insert(0, '/home/nathan/Source/negative-mass-i45/notes/ghost_admixture')
import admix
B=float(sys.argv[1]); ps=float(sys.argv[2]); dx=float(sys.argv[3]); Lg=float(sys.argv[4])
for d in (1e-1, 1e-2, 1e-3):
  for fl in (1e-3, 1e-5, 1e-7):
    t0=time.time()
    res = admix.run(ps*(1+d), B, dx=dx, Lg=Lg, dt_floor_rel=fl, thr=(0.5,0.9,0.99,0.999,0.9999))
    out=[]
    for k in range(5):
        h = admix.horizon_diag(res, k)
        out.append('-' if h is None else f"{h['thr']}:R={h['Rh']:.3e},rpsi={h['ratio_psi']:.3e},raw={h['ratio']:.3f},tpp={h['tpp']:.2e},hc={h['hc']:.1e}")
    print(f"delta {d:g} floor {fl:g} status {res['status']} t={res['t']:.4f} steps {res['nsteps']} wall {time.time()-t0:.1f} peak {res['peak']:.4f}", flush=True)
    for o in out: print('    ', o)
