import sys; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
for c,W,r0 in ((10.0,5.0,3000.),(10.0,5.0,300.),(10.0,5.0,30000.),(5.0,5.0,3000.),(10,2.3,3000.)):
    lam=W*W; K=-2*c/math.pi
    sB,_=M.kept_series("l1",c,lam,2.0); sA,inc=M.kept_series_A(c,lam)
    u0=1/r0
    g=np.array(M.P.g3n(-r0,lam,float(M.Am(-r0,c,K)),float(M.Apm(-r0,c,K))))
    cols=np.column_stack([M.eval_series(sA,u0).real,M.eval_series(sB[0],u0).real])
    print(c,W,r0,'g',g/np.linalg.norm(g),'A',cols[:,0],'B',cols[:,1])
    scale=np.array([1,u0,u0])
    coef,*_=np.linalg.lstsq(cols/scale[:,None],g/scale,rcond=None)
    print(' resid',np.linalg.norm((cols@coef-g)/scale)/np.linalg.norm(g/scale),coef)
