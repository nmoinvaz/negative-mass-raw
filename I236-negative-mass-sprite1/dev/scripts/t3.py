import sys, os, math
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe")); sys.argv=[sys.argv[0]]
import numpy as np, bounce as b
for q in (0.7595,0.76,0.77,0.775,0.78):
    s=b.member_spec("B1_q%g"%q)
    try:
        bg=b.Bg(s["fam"],s["m"],s["q"],"R1",False); print(q,"p",bg.p,"xh",bg.xh,"A1",bg.A1,"A(1e3)",bg.A(np.array([1e3])), "A(-5)",bg.A(np.array([-5.0])))
    except Exception as e: print(q,"p",3*s["m"]-math.pi*q*q,"ERR",e)
