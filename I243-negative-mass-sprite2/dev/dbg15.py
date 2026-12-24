import sys,time; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
p=M.RES["R1"]
for c in (1e-4,):
    for W in (0.7,0.75,0.8,0.82,0.84,0.86,0.88,0.9,0.95,1.0):
        print(c,W,"%.6e"%M.D_real(W,c,2,p),flush=True)
