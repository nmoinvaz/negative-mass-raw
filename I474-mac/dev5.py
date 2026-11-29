"""dev 5 (not a record): artifact = c * sum_j W_j / theta_j^2 over the grid?"""
import os, sys
import mpmath as mp
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i474/notes/wormhole_largeD"))
import omega7_g9_num as nm
mp.mp.dps = 60
B = nm.PanelK(40, mp.mpf(1) / 2, 18)
nd = nm.Nodes8(B)
th = nd.gen["th"]; W = nd.Wf
# c from the dev4 node 0 and node 10 readings of Phi~ - Phi (mu = 1, V 18)
for j, val in ((0, mp.mpf("-7.5030936e-39")), (1, mp.mpf("-8.3466699e-40")), (10, mp.mpf("-1.8142895e-41"))):
    c = -val * th[j]
    S = mp.fsum(w / t**2 for w, t in zip(W, th))
    S0 = W[0] / th[0] ** 2
    print(f"j {j}: c {mp.nstr(c, 6)}  c*S {mp.nstr(c * S, 6)}  c*S_first {mp.nstr(c * S0, 6)}  (artifact 2.77196e-38)")
print("W0", mp.nstr(W[0], 6), "th0", mp.nstr(th[0], 6), "n nodes", len(th))
