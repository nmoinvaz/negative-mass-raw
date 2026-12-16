# dev: D evaluation time against arg k at the c03 star 1.1272 (a theta rotation per theta_of_k)
import sys, time, cmath, math
sys.path.insert(0, '/home/nathan/Source/negative-mass-i567/phase2/nonradial')
import ksheet567 as K
be = K.RealBackend(3)
al = 1.1272
info = be.star(al)
w = info['w']
for mag, ph in [(0.10, 0.0), (0.10, 0.8), (0.07, 1.2), (0.07, 1.5), (0.03, 1.5), (0.07, 1.8), (0.07, 2.2)]:
    k = mag * cmath.exp(1j * ph)
    th = K.theta_of_k(k)
    P = be.problem(al, theta=th)
    t = time.time()
    d = P.D(K.s_of_k(k, w))
    print(f"|k| {mag} arg {ph} theta {th} rate_frac {K.rate_frac(k, th):.2f}  |D| {abs(d):.3e}  {time.time()-t:.1f} s", flush=True)
