"""
#501 Addendum 4b, Q4: componentwise noise at 3.4e-8 only on the real or imaginary parts that the float32 round trip changes.
Same invocation as noise_eps_scan.py.  --mutate=allentries ignores the mask (equal to Q3).  Exit 1 when Q4 fails.
"""
import argparse, re, sys
import numpy as np
import indep_polar501 as ip


class MaskNoisy(ip.Problem):
    eps = 0.0
    xi = None
    use_mask = True
    stats = None

    def assemble(self, s):
        M = super().assemble(s)
        if self.xi is None:
            rng = np.random.default_rng(self.seed)
            self.xi = (rng.normal(size=M.shape), rng.normal(size=M.shape))
        out = []
        cnt = []
        for part, x in ((M.real, self.xi[0]), (M.imag, self.xi[1])):
            nzp = part != 0
            inex = part != part.astype(np.float32).astype(np.float64)
            m = inex if self.use_mask else nzp
            out.append(part * (1 + self.eps * x * m))
            cnt.append((int(nzp.sum()), int((nzp & inex).sum())))
        self.stats = cnt
        return out[0] + 1j * out[1]


ap = argparse.ArgumentParser()
ap.add_argument('--N', type=int, default=451)
ap.add_argument('--L', type=float, default=50.0)
ap.add_argument('--rfar', type=float, default=2000.0)
ap.add_argument('--s0', type=complex, default=1.4415e-4 + 0.0528j)
ap.add_argument('--ref', required=True)
ap.add_argument('--eps', type=float, default=3.4e-8)
ap.add_argument('--seeds', default='1,2,3')
ap.add_argument('--mutate', default=None, choices=['allentries'])
a = ap.parse_args()
bg = ip.load_bg('t10')
drop = (3, 5, 1)
ref = {}
f32 = None
for line in open(a.ref):
    m = re.search(r'seed=0: s = (\S+) ([+-]\S+)i', line)
    if m:
        ref[0] = complex(float(m.group(1)), float(m.group(2)))
    m = re.search(r'float32-rounded entries: s = (\S+) ([+-]\S+)i', line)
    if m:
        f32 = complex(float(m.group(1)), float(m.group(2)))
shift32 = abs(f32 - ref[0])
print(f"logged: float32 shift {shift32:.3e}, clean s = {ref[0]:.12e}", flush=True)
d = []
for sd in [int(v) for v in a.seeds.split(',')]:
    Q = MaskNoisy(bg, ell=2, N=a.N, L=a.L, rfar=a.rfar, drop=drop)
    Q.eps = a.eps
    Q.use_mask = a.mutate is None
    Q.seed = sd
    s, z, _ = Q.solve(a.s0, verbose=False)
    d.append(abs(s - ref[0]))
    (nr, ir), (ni, ii) = Q.stats
    print(f"  seed={sd}: s = {s.real:.12e} {s.imag:+.12e}i  |ds| {d[-1]:.3e}  nonzero parts re {nr} (inexact {ir}), "
          f"im {ni} (inexact {ii})", flush=True)
rms = float(np.sqrt(np.mean(np.square(d))))
q4 = rms / shift32
ok = 0.1 <= q4 <= 10
print(f"Q4: rms shift {rms:.3e} / float32 shift {shift32:.3e} = {q4:.2f}  ->  "
      + ('MET, (c) supported' if ok else 'NOT MET, (c) not supported') + (' [mutate allentries]' if a.mutate else ''))
sys.exit(0 if ok else 1)
