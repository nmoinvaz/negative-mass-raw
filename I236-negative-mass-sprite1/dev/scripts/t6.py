import sys, time, os
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe")); sys.argv=[sys.argv[0]]
import bounce_complex as C, numpy as np
C.install_normc()
D,bg=C.member_D("S_m0.2","R1")
for name,pts in [("bottom",[complex(x,-1.2) for x in np.linspace(0.03,2.0,24)]),("left",[complex(0.03,y) for y in np.linspace(-1.2,1.2,25)]),("right",[complex(2.0,y) for y in np.linspace(-1.2,1.2,13)])]:
    v=[D(p) for p in pts]
    dphi=[np.angle(v[i+1]*np.conj(v[i])) for i in range(len(v)-1)]
    print(name,"max|dphi|",max(map(abs,dphi)),"|D| range",min(abs(x) for x in v),max(abs(x) for x in v),flush=True)
    print(np.round(dphi,2))
