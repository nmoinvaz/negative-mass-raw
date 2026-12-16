# dev: D(k) on small offsets from the stored root of #520 at one star (the profile the bracket assumes)
import sys, time, json, cmath
sys.path.insert(0, '/home/nathan/Source/negative-mass-i567/phase2/nonradial')
import ksheet567 as K
alpha = float(sys.argv[1])
st = [r for r in json.load(open(sys.argv[2])) if abs(r['alpha'] - alpha) < 1e-9][0]
be = K.RealBackend(int(sys.argv[3]))
info = be.star(alpha); w = info['w']
ks = K.k_of_s(complex(*st['s']), w)
print(f"stored k = {ks.real:+.10e} {ks.imag:+.10e}i  theta {K.theta_of_k(ks)}  rate_frac {K.rate_frac(ks, K.theta_of_k(ks)):.3f}", flush=True)
W = K.KD(be, alpha, w, None, kref=ks)
offs = [0] + [d * u for d in (1e-6, 1e-5, 1e-4, 1e-3, 4e-3) for u in (1, -1, 1j, -1j)]
for o in offs:
    t = time.time(); d = W.D(ks + o)
    print(f"off {o!s:>18} |D| {abs(d):.3e} arg {cmath.phase(d):+.3f}  {time.time()-t:.1f} s", flush=True)
