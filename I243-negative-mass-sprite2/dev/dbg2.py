import sys; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
np.set_printoptions(precision=4, linewidth=150)
for c in (5.0,10.0):
    T0,T1=M.taylor_pencil("l1",c,2.0)
    N=T0[1]+25*T1[1]
    print(c,'N=\n',N.real); print('M2 e0',(T0[2]+25*T1[2])[:,0].real)
    print('sv',np.linalg.svd(-np.eye(3)-N)[1])
    n1=M.null_space(-np.eye(3)-N); print('n1',n1)
