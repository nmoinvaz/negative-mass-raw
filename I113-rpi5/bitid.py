import sys, importlib.util
sys.path.insert(0, "/home/nathan/Source/negative-mass-i113/phase2/radial")
import numpy as np
import phantom_fd as PF
import fd_check as F
spec = importlib.util.spec_from_file_location("fd_orig", sys.argv[2]); O = importlib.util.module_from_spec(spec); spec.loader.exec_module(O)
P = PF.star_of(sys.argv[1], 1.5, -1)
n = int(sys.argv[3])
a = F.fd_eigs(P, n); b = O.fd_eigs(P, n)
print("new", a[:3], "orig", b[:3], "bit-identical:", a.shape == b.shape and np.array_equal(a, b))
