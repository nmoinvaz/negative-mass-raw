"""
#501 Addendum 4: why the 1.10 float32 linearity check (T2b) failed.  Run with the repo's phase2/nonradial on PYTHONPATH:
  PYTHONPATH=~/Source/negative-mass-i501/phase2/nonradial I501_SNAP=<star_a1.1000.npz> python noise_eps_scan.py \
     --N 451 --L 50 --s0 1.4415e-4+0.0528j --ref logs/noise/H_L50_N451.log [--mutate=epsscale --eps 1e-10]
Q1: r(eps) = rms |s_noisy - s_clean| / eps over seeds, for the multiplicative complex noise of indep_polar501_noise, against
    r_ref(1e-10) parsed from --ref; bar 1/3 to 3.  Q2: multiplicative noise at 3.4e-8 vs the logged float32 shift.
Q3: componentwise noise at 3.4e-8, each of Re and Im of every nonzero entry multiplied by 1 + 3.4e-8 xi (real xi).
Exit 1 when Q1 fails.  The bars are in README Addendum 4.
"""
import argparse, re, sys
import numpy as np
import indep_polar501 as ip
import indep_polar501_noise as nz


class CompNoisy(ip.Problem):
    eps = 0.0
    xi = None

    def assemble(self, s):
        M = super().assemble(s)
        if self.xi is None:
            rng = np.random.default_rng(self.seed)
            self.xi = (rng.normal(size=M.shape), rng.normal(size=M.shape))
        nz_ = M != 0
        out = (M.real * (1 + self.eps * self.xi[0])) + 1j * (M.imag * (1 + self.eps * self.xi[1]))
        return np.where(nz_, out, 0)


ap = argparse.ArgumentParser()
ap.add_argument('--N', type=int, default=451)
ap.add_argument('--L', type=float, default=50.0)
ap.add_argument('--rfar', type=float, default=2000.0)
ap.add_argument('--s0', type=complex, default=1.4415e-4 + 0.0528j)
ap.add_argument('--ref', required=True)
ap.add_argument('--eps', default='1e-10,1e-9,1e-8,3.4e-8')
ap.add_argument('--seeds', default='1,2,3')
ap.add_argument('--mutate', default=None, choices=['epsscale'])
a = ap.parse_args()
bg = ip.load_bg('t10')
drop = (3, 5, 1)
seeds = [int(v) for v in a.seeds.split(',')]
epss = [float(v) for v in a.eps.split(',')]

# reference: the logged float32 shift and the logged r(1e-10)
ref = {}
f32 = None
for line in open(a.ref):
    m = re.search(r'seed=(\d+): s = (\S+) ([+-]\S+)i', line)
    if m:
        ref[int(m.group(1))] = complex(float(m.group(2)), float(m.group(3)))
    m = re.search(r'float32-rounded entries: s = (\S+) ([+-]\S+)i', line)
    if m:
        f32 = complex(float(m.group(1)), float(m.group(2)))
rref = float(np.sqrt(np.mean([abs(ref[k] - ref[0]) ** 2 for k in ref if k != 0]))) / 1e-10
shift32 = abs(f32 - ref[0])
print(f"logged: r_ref(1e-10) = {rref:.3f}, float32 shift {shift32:.3e}, clean s = {ref[0]:.12e}", flush=True)

P = ip.Problem(bg, ell=2, N=a.N, L=a.L, rfar=a.rfar, drop=drop)
s_clean, _, _ = P.solve(a.s0, verbose=False)
print(f"CLEAN s = {s_clean.real:.12e} {s_clean.imag:+.12e}i  (logged seed 0 differs by {abs(s_clean - ref[0]):.2e})", flush=True)


def run(cls, eps, amp=1.0):
    d = []
    for sd in seeds:
        Q = cls(bg, ell=2, N=a.N, L=a.L, rfar=a.rfar, drop=drop)
        Q.eps = eps
        if hasattr(Q, 'amp'):
            Q.amp = amp
        Q.seed = sd
        s, z, _ = Q.solve(a.s0, verbose=False)
        d.append(abs(s - s_clean))
        print(f"  {cls.__name__} eps={eps:g} amp={amp:g} seed={sd}: s = {s.real:.12e} {s.imag:+.12e}i  |ds| {d[-1]:.3e}", flush=True)
    return float(np.sqrt(np.mean(np.square(d))))


amp = 1e6 if a.mutate == 'epsscale' else 1.0
q1 = True
rows = []
for eps in epss:
    rms = run(nz.NoisyProblem, eps, amp)
    r = rms / eps
    ok = 1 / 3 <= r / rref <= 3
    q1 &= ok
    rows.append((eps, rms, r, r / rref, ok))
print("Q1 table (multiplicative complex noise)" + (" [mutate epsscale]" if amp != 1 else ""))
print(f"{'eps':>8s} {'rms |ds|':>10s} {'r':>8s} {'r/r_ref':>8s}")
for eps, rms, r, q, ok in rows:
    print(f"{eps:8.1e} {rms:10.3e} {r:8.3f} {q:8.3f}  {'ok' if ok else 'OUT'}")
print("Q1:", "MET" if q1 else "NOT MET")
if a.mutate is None:
    big = [row for row in rows if abs(row[0] - 3.4e-8) < 1e-12]
    if big:
        q2 = big[0][1] / shift32
        print(f"Q2: rms shift at 3.4e-8 {big[0][1]:.3e} / float32 shift {shift32:.3e} = {q2:.1f}  ->",
              'structural' if q2 >= 10 else 'not structural')
    rms3 = run(CompNoisy, 3.4e-8)
    q3 = rms3 / shift32
    print(f"Q3: componentwise rms shift at 3.4e-8 {rms3:.3e} / float32 shift {shift32:.3e} = {q3:.2f}  ->",
          'supported (b)' if 0.1 <= q3 <= 10 else 'not supported')
sys.exit(0 if q1 else 1)
