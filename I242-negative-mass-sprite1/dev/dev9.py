import sys,time
sys.path.insert(0,'/home/sprite/w242/notes/black_universe')
import numpy as np, polar_complex as C
t=time.time()
ok=C.count_command(2,-0.3,'R1')
print(ok,time.time()-t)
