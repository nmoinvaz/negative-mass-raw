import sys,time; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
np.set_printoptions(precision=4, linewidth=150)
c=1e-3; K=-2*c/math.pi; W=24.0
for rho in (-5e4,-2000.,-500.,-100.,-20.,-5.,0.):
    m=np.array(M.P.m4n(rho,W*W,6.0,M.Am(rho,c,K),M.Apm(rho,c,K))).reshape(4,4)
    print(rho, 'A',M.Am(rho,c,K), 'eig', np.linalg.eigvals(m), 'maxentry',abs(m).max())
