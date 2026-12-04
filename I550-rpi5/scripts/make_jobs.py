#!/usr/bin/env python3
"""writes jobs_0.txt (builds) and jobs_1.txt (checks, #501 cells, #6 runs) of the #550 runs of record; plain floats throughout"""
import os

D = os.path.expanduser('~/Source/negative-mass-raw/I550-rpi5')
RAW = os.path.expanduser('~/Source/negative-mass-raw')
SNAP = f'{RAW}/I6-mac/stars/snap/star_a1.3000.npz'
OWN = f'{RAW}/I533-rpi5/data/real/own130.npz'
BG = f'{D}/data/bg'
MUT = f'{D}/data/bgmut'
V = f'{D}/data/v'
C03S, C04S = '3.053872822979e-08+3.877696002731e-01j', '2.424469434673e-09+5.126371315003e-01j'
C03 = complex(3.053868421787564e-08, 0.3877696008367554)
C04 = '2.4244850154455852e-09+0.5126371321042369j'
OA = C03 + 1e-8j
OB = C03 + complex(-1e-8, -1e-8)
fmt = lambda z: f'{z.real!r}+{z.imag!r}j'
BGS = 'indep_ell3_550_bg.py'
RUN = 'indep_ell3_550_run.py'
RATES = '--rtol 1e-12 --tol 1e-14'

j0, j1 = [], []
add = lambda L, d, tag, scr, args, env='': L.append(f'{d}|{tag}|{scr}|{args}|{env}')

# stage 0: builds
add(j0, 'b', 'build80', BGS, f'--mode build --R 80 --out {BG}/new80.npz')
add(j0, 'b', 'build100', BGS, f'--mode build --R 100 --out {BG}/new100.npz')
for m in ('nu0', 'alpha', 'qeps', 'dx'):
    add(j0, 'b', f'build_{m}', BGS, f'--mode build --R 80 --mutate {m} --out {MUT}/new80_{m}.npz')

# stage 1: planted and convergence checks (need no file), then the checks and cells that read the builds
for m in (None, 'nosrc', 'hscale', 'bcl', 'double', 'qrel', 'lam'):
    add(j1, 'p', 'P1' + (f'_{m}' if m else ''), BGS, '--mode mms' + (f' --mutate {m}' if m else ''))
for m in (None, 'q', 'w', 'lam', 'mu'):
    add(j1, 'p', 'P2' + (f'_{m}' if m else ''), BGS, '--mode rhs' + (f' --mutate {m}' if m else ''))
for m in (None, 'tail', 'coarse'):
    add(j1, 'p', 'C12' + (f'_{m}' if m else ''), BGS, '--mode conv' + (f' --mutate {m}' if m else ''))
add(j1, 'p', 'E2', BGS, f'--mode herm --out {BG}/new80.npz')
add(j1, 'p', 'E2_dx', BGS, f'--mode herm --out {MUT}/new80_dx.npz')
for m in (None, 'bgq', 'bglam'):
    add(j1, 'p', 'B0' + (f'_{m}' if m else ''), 'indep_polar501_bgcheck.py', '--case=t10' + (f' --mutate={m}' if m else ''), f'I501_SNAP={BG}/new80.npz')
for (L, N) in ((60, 541), (50, 451)):
    add(j1, 'd', f'B1_L{L}', 'indep_ownbg533.py', f'diff --bg {BG}/new80.npz --bg2 {SNAP} --N {N} --L {L}')
    add(j1, 'd', f'B1own_L{L}', 'indep_ownbg533.py', f'diff --bg {OWN} --bg2 {BG}/new80.npz --N {N} --L {L}')
    for m in ('alpha', 'qeps'):
        add(j1, 'd', f'B1_{m}_L{L}', 'indep_ownbg533.py', f'diff --bg {MUT}/new80_{m}.npz --bg2 {SNAP} --N {N} --L {L}')
for t, extra in (('Q1', ''), ('Q1_nolin', ' --mutate nolin'), ('Q1_double', ' --mutate double')):
    add(j1, 'q', t, 'indep_ell3_549_noise.py', '--planted' + extra)
# #501 cells
cells = []
for bg, f in (('snap', SNAP), ('own130', OWN), ('new80', f'{BG}/new80.npz')):
    for c, st in (('c03', C03S), ('c04', C04S)):
        for (L, N) in ((50, 451), (60, 541)):
            cells.append((f'{bg}_{c}_L{L}', f'--ell 3 --L {L} --N {N} --tail true1 --starts {st} --bgfile {f} --tag {bg}'))
for m in ('qeps', 'alpha'):
    cells.append((f'{m}_c03_L50', f'--ell 3 --L 50 --N 451 --tail true1 --starts {C03S} --bgfile {MUT}/new80_{m}.npz --tag {m}'))
for tag, args in cells:
    add(j1, 'c', tag, 'indep_ell3_544.py', args)
# #6
add(j1, 'v', 'R1', RUN, f'vcell --bg snap --cell R1 --out {V}/R1.json --only v:base {RATES} --nmax 20')
add(j1, 'v', 'R1c', RUN, f'vcell --bg snap --cell R1c --out {V}/R1c.json --only v:base --start {C04} {RATES} --nmax 15 --step0 1e-11')
add(j1, 'v', 'VN', RUN, f'vcell --bg new --cell VN --out {V}/VN.json {RATES} --nmax 20')
add(j1, 'v', 'C4VN', RUN, f'vcell --bg new --cell C4VN --out {V}/C4VN.json --start {C04} {RATES} --nmax 15 --step0 1e-11')
for off, z in (('A', OA), ('B', OB)):
    for bg in ('snap', 'new'):
        add(j1, 'v', f'VR_{off}_{bg}', RUN, f'vcell --bg {bg} --cell VR_{off}_{bg} --out {V}/VR_{off}_{bg}.json --start {fmt(z)} {RATES} --nmax 20')
add(j1, 'v', 'Vmut', RUN, f'vcell --bg new --cell Vmut --out {V}/Vmut.json --rtol 1e-12 --nmax 6 --only v:base --mutate ell')
add(j1, 'v', 'C4Vmut', RUN, f'vcell --bg new --cell C4Vmut --out {V}/C4Vmut.json --start {C04} --rtol 1e-12 --nmax 6 --step0 1e-11 --only v:base --mutate ell')
add(j1, 'v', 'W', 'indep_ell3_550_wrap.py', f'--out {BG}/star6.npz')
for m in ('wal', 'wu', 'wm'):
    add(j1, 'v', f'W_{m}', 'indep_ell3_550_wrap.py', f'--out {MUT}/star6_{m}.npz --mutate {m}')

for name, L in (('jobs_0.txt', j0), ('jobs_1.txt', j1)):
    open(os.path.join(D, 'scripts', name), 'w').write('\n'.join(L) + '\n')
    print(name, len(L), 'jobs')
print('offset A', fmt(OA)); print('offset B', fmt(OB))
