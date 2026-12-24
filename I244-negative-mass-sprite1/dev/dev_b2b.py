import sys, numpy as np
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em
mut=sys.argv[1] if len(sys.argv)>1 else 'none'
em.MUT=None if mut=='none' else mut
for Rb in (5.0,10.0,20.0):
    errs=[]; errs_true=[]
    for m in (128,256,512,1024):
        t,u,ue,g=em.ads_reflection(Rb,m,bcf='dirichlet')
        lp=g.lb+int(round(0.5*np.sqrt(2)/g.h))*g.h/np.sqrt(2)
        uc=em.ads_cutoff_exact(g,t,lp)
        errs.append(np.abs(u-uc).max()/1e-6); errs_true.append(np.abs(u-ue).max()/1e-6)
    print(f'mut={mut} Rb={Rb}: |code - cutoff-exact|/a at m=128..1024: {np.round(errs,5)} ratios {np.round(np.array(errs[:-1])/np.array(errs[1:]),2)} ; |code - true-Dirichlet|/a: {np.round(errs_true,4)}',flush=True)
