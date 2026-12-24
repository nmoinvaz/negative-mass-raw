import sys; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
np.set_printoptions(precision=4, linewidth=150)
for c in (1.0,10.0):
    s,w=M.kept_series("l1",c,25.0,2.0)
    print(c,[np.linalg.norm(p) for p in s[0]])
    print(s[0][1], s[0][2])
