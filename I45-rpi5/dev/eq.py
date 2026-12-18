import sys, time, numpy as np
sys.path.insert(0, '/home/nathan/Source/negative-mass-i45/notes/ghost_admixture')
sys.path.insert(0, '/tmp/claude-1000/s/171777348423/scratchpad/cld/solver/matter')
import admix, ell_collapse as ec
sys.path.insert(0, '/tmp/claude-1000/s/171777348423/scratchpad/dev')
dx = 1e-3; Lg = 0.05; A = 0.18
t0=time.time()
res = admix.run(A, 0.0, dx=dx, Lg=Lg, t_end=3.0, disp_tmin=1e9)
print('admix', res['status'], res['t'], res['nsteps'], round(time.time()-t0,1))
r = res['r']
chi, X, Pt = ec.initial_data(r, A, 3.0, 1.0)
n=2; l=0
pw = admix.make_pw(r, n)
pw2 = np.stack([r ** (n - 1), r ** (2 * l - 1.0), r ** (n + 2 * l - 2.0), r ** (2 * l - 2.0), r ** float(n), r ** (n+1.0)])
pw2[1,0]=0; pw2[3,0]=0
t0=time.time()
out = ec.evolve(r, chi, X, Pt, float(n), l, 0.0, 3.0, 0.3, 0.5, 0.9999, 0.01, 1e9, 0.1, 1e9, 0.0, 1, pw2, 6.0, 1e-3*dx*0.3, 400, 0.0)
print('cld', out[0], out[1], round(time.time()-t0,1))
print('max |chi diff|', np.abs(res['chi'][0]-chi).max(), np.abs(res['X'][0]-X).max(), np.abs(res['Pt'][0]-Pt).max(), 'ghost max', np.abs(res['chi'][1]).max())
