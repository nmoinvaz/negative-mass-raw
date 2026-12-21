import sys, time, numpy as np
sys.path.insert(0, '.')
import fd_check as F
import resource
from phantom_fd import star_of
P = star_of('/home/nathan/Source/negative-mass-raw/I10-rpi5/snap', 3.0, -1)
for n in (250, 400):
    t = time.time(); v = F.fd_eigs(P, n); dt = time.time() - t
    print(n, "fd_eigs", round(dt, 1), "s; lowest", v[np.abs(v) > 1e-8][:2], "rss MB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024, flush=True)
