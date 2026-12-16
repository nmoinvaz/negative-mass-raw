# dev: per-call trace of find_zero at one star (s1 1.0128, the star that timed out at 900 s in track_s1)
import sys, time, json, cmath
sys.path.insert(0, '/home/nathan/Source/negative-mass-i567/phase2/nonradial')
import ksheet567 as K
alpha, limit = float(sys.argv[1]), float(sys.argv[2])
tr = json.load(open(sys.argv[3]))
at = [a for a in tr['attempts'] if abs(a['alpha'] - alpha) < 1e-9][-1]
kp, W0 = complex(*at['kp']), at['W0']
be = K.RealBackend(tr['l'])
info = be.star(alpha)
orig = K.KD.D
def D(self, k):
    t = time.time(); d = orig(self, k)
    print(f"call {len(self.log):3d} k = {complex(k).real:+.9e} {complex(k).imag:+.9e}i  |D| {abs(d):.3e}  arg D {cmath.phase(d):+.3f}  {time.time()-t:.1f} s", flush=True)
    return d
K.KD.D = D
W = K.KD(be, alpha, info['w'], None, kref=kp); W.limit = limit
z = K.find_zero(W, kp, info['w'], W0, None)
print({k: v for k, v in z.items()}, flush=True)
