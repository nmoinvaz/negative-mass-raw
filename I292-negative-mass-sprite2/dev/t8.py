import sys,time; sys.path.insert(0,'/home/sprite/w292/notes/wormhole_evolution')
import ellis_qnm2 as E, mpmath as mp, sympy as sp
t0=time.time()
E.sym_checks(); print('%.1fs'%(time.time()-t0))
E.sym_x_check(); print('%.1fs'%(time.time()-t0))
print(E.RESULTS)
