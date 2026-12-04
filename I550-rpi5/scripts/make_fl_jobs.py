#!/usr/bin/env python3
"""writes data/fl/pts_*.txt (by indep_ell3_549_noise.py --pts, centred on a variant's own root), jobs_FL_e.txt (evals) and jobs_FL_n.txt (noise
estimator) of the #550 floors. Roots: S6 from #549's VB.json, new80 from data/v/VN.json. Plain floats."""
import json, os, subprocess, sys

D = os.path.expanduser('~/Source/negative-mass-raw/I550-rpi5')
RAW = os.path.expanduser('~/Source/negative-mass-raw')
NR = os.path.expanduser('~/Source/negative-mass-i550/phase2/nonradial')
PY = os.path.expanduser('~/Source/negative-mass-venv314/bin/python')
SRC = dict(snap=f'{RAW}/I549-rpi5/data/c03/VB.json', new=f'{D}/data/v/VN.json')
os.makedirs(f'{D}/data/fl', exist_ok=True)
je, jn = [], []


def pts(path, c):
    env = dict(os.environ, OMP_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
    subprocess.run([PY, os.path.join(NR, 'indep_ell3_550_run.py'), 'noise', '--pts', path, '--centre', f'{c[0]!r},{c[1]!r}'], check=True, cwd=NR, env=env)


for bg in ('snap', 'new'):
    vs = json.load(open(SRC[bg]))['variants']
    assert len(vs) == 8, (bg, len(vs))
    for k, v in enumerate(vs):
        if v['name'] == 'v:base' and bg == 'snap':
            continue      # #549 measured it (1.92e-9 at rtol 1e-12)
        alias = v['name'].replace(' ', '~')
        f = f'{D}/data/fl/pts_{bg}_{k}.txt'
        pts(f, v['s'])
        out = f'{D}/data/fl/FL_{bg}_{k}.jsonl'
        je.append(f'fl|FLe_{bg}_{k}|indep_ell3_550_run.py|eval --bg {bg} --tag FL_{bg}_{k} --pts {f} --out {out} --rtol 1e-12 --variant {alias}|')
        jn.append(f'fl|FLn_{bg}_{k}|indep_ell3_550_run.py|noise --jsonl {out} --rtol 1e-12 --variant {alias}|')
# mutation: v:base at rtol 1e-10 on new80
base = next(v for v in json.load(open(SRC['new']))['variants'] if v['name'] == 'v:base')
f = f'{D}/data/fl/pts_mut_new.txt'
pts(f, base['s'])
out = f'{D}/data/fl/FLmut_new_r10.jsonl'
je.append(f'fl|FLe_mut_new|indep_ell3_550_run.py|eval --bg new --tag FLmut_new --pts {f} --out {out} --rtol 1e-10 --variant v:base|')
jn.append(f'fl|FLn_mut_new|indep_ell3_550_run.py|noise --jsonl {out} --rtol 1e-10 --variant v:base|')
open(f'{D}/scripts/jobs_FL_e.txt', 'w').write('\n'.join(je) + '\n')
open(f'{D}/scripts/jobs_FL_n.txt', 'w').write('\n'.join(jn) + '\n')
print(len(je), 'eval jobs,', len(jn), 'noise jobs')
