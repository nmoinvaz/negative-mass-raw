import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i95/notes/warp")
import tanh_sector_bound as t
for f in ("part_A","part_hardy"):
    t0=time.time(); getattr(t,f)(); print(f, round(time.time()-t0,1),"s")
