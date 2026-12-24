import sys, mpmath as mp
sys.path.insert(0, "/home/sprite/w249/notes/black_universe")
import cminus1_mode as C
mp.mp.dps = 50
K = 2/mp.pi
I0 = C.I0_quad(K)
print("I0 =", mp.nstr(I0, 40))
