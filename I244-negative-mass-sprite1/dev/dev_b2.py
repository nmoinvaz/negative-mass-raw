import sys, numpy as np
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em
mut=sys.argv[1] if len(sys.argv)>1 else 'none'
em.MUT=None if mut=='none' else mut
for bcf in ('dirichlet',):
  for Rb in (5.0,10.0,20.0,40.0):
    out=[]
    for m in (128,256,512):
        t,u,ue,g=em.ads_reflection(Rb,m,bcf=bcf)
        out.append((m,np.abs(u-ue).max()/1e-6,np.abs(ue).max()/1e-6, t,u))
    # h-convergence: difference between successive resolutions on common times (interpolate)
    d12=np.abs(np.interp(out[0][3],out[1][3],out[1][4])-out[0][4]).max()/1e-6
    d23=np.abs(np.interp(out[1][3],out[2][3],out[2][4])-out[1][4]).max()/1e-6
    print(f'{bcf} mut={mut} Rb={Rb}: err vs true-boundary exact (m=128,256,512): {[round(o[1],4) for o in out]}  peak {out[0][2]:.3f}  sigma_b={g.lb-g.lstar:.4f}  h-diff {d12:.4f} {d23:.4f} ratio {d12/max(d23,1e-12):.2f}',flush=True)
