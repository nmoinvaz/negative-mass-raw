import sys, numpy as np
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em
for c,rb in ((0.0,-6.0),(0.0,-10.0)):
    try:
        Wb=em.W_cutoff(c,rb,'neu',1.18)
    except Exception as e:
        Wb=None; print('Wb err',e)
    for m in (1024,):
        g,t,Y=em.run_untuned(c,rb,m,9.0)
        r=em.fit_rate(t,Y,5.0,8.0)
        print('c',c,'rho_b',rb,'m',m,'h=%.4f'%g.h,'W_b(neu)=',Wb,'strip rate (t 5-8)=',r, 'Y_end',Y[-1],flush=True)
