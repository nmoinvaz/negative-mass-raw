import sys, time, os
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe")); sys.argv=[sys.argv[0]]
import bounce_complex as C, numpy as np
C.install_normc()
D,bg=C.member_D("S_m0.2","R1")
pts=[complex(2.0,-0.5+0.0125*k) for k in range(8)]
v=[D(p) for p in pts]
print(np.round(np.angle(v),3)); print(np.round(np.abs(v),4))
print(np.round([np.angle(v[i+1]*np.conj(v[i])) for i in range(7)],3))
