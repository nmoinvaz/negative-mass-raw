#!/usr/bin/env python3
"""Writes lists/A.txt and lists/B.txt of I558-rpi5 (jobs name|command, see launch_I558.sh).  Run from the folder: python3 scripts/make_lists.py"""
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GZ = '$PY gzero558_%s.py'
VARS = ('rm20', 'rm28', 'rm44', 'rfar80', 'rfar150', 'gauss6', 'gauss10', 'mesh_half', 'r00_1e-3', 'r00_5e-3')
TAG = dict(G0='1.18088', U0='1.0771', U1='1.0781', U2='1.0719')
ORDER = ('U1', 'U0', 'U2', 'G0')
out = '$R558/runs'
A, B = [], []
j = lambda lst, name, cmd: lst.append(f'{name}|{cmd}')
# worker A: stars, kappa, planted S side, then per star the S and E side
j(A, 'S0_build', f'{GZ % "star"} build --out={out}/S0.json')
j(A, 'S0_star_off', f'after:S0_build {GZ % "star"} build --mutate=star_off --keys=U0 --out={out}/S0_star_off.json')
j(A, 'K_none', f'after:S0_build {GZ % "star"} kappa --out={out}/K_none.json')
j(A, 'K_kappa', f'after:S0_build {GZ % "star"} kappa --mutate=kappa --out={out}/K_kappa.json')
for m in ('none', 'rate2', 'conj', 'noise'):
    mm = '' if m == 'none' else f' --mutate={m}'
    j(A, f'P1_{m}', f'$PY realaxis554_pl.py{mm} --out={out}/pl_{m}.json')
for m in ('none', 'rate2', 'conj', 'noise'):
    mm = '' if m == 'none' else f' --mutate={m}'
    j(A, f'P2_{m}', f'{GZ % "real"} plant{mm} --out={out}/P2_{m}.json')
for m in ('none', 'drop_cross', 'inL', 'noBW'):
    mm = '' if m == 'none' else f' --mutate={m}'
    j(A, f'P5_{m}', f'$PY energy557_plant.py{mm} --cache=$R558/cache --out={out}/P5_{m}.json')
for k in ORDER:
    j(A, f'C_{k}', f'after:D_{k} {GZ % "real"} cand --key={k} --out={out}/R1_{k}.json')
    j(A, f'T_{k}', f'after:C_{k} {GZ % "real"} run554 --key={k}')
    for v in VARS:
        j(A, f'T_{k}_{v}', f'after:C_{k} {GZ % "real"} run554 --key={k} --variant={v}')
    j(A, f'E_{k}', f'after:C_{k} {GZ % "energy"} --key={k}')
for m in ('ell', 'qsign', 'reg_missing'):
    j(A, f'C_U1_{m}', f'after:C_U1 {GZ % "real"} cand --key=U1 --mutate={m} --out={out}/R1_U1__m_{m}.json')
for m in ('swapab', 'c2', 'noH0p', 'noi', 'csign', 'drop_H0F', 'Ecut3', 'noBW'):
    j(A, f'E_U1_{m}', f'after:E_U1 {GZ % "energy"} --key=U1 --mutate={m}')
# worker B: planted D side, the four stars, verdicts and their mutations
j(B, 'P3_synth', f'{GZ % "cls"} synth --out={out}/P3_synth.json')
for m in ('synth_mirror', 'synth_jitter', 'synth_nospread', 'synth_noisyroot', 'synth_offsetroot'):
    j(B, f'P3_{m}', f'{GZ % "cls"} synth --mutate={m} --out={out}/P3_{m}.json')
j(B, 'P3_plant3', f'{GZ % "cls"} plant3 --out={out}/P3_plant3.json')
j(B, 'P3_p3_registered', f'{GZ % "cls"} plant3 --mutate=p3_registered --out={out}/P3_p3_registered.json')
j(B, 'P4_none', f'{GZ % "cls"} p4 --out={out}/P4_none.json')
j(B, 'P4_p3_shift', f'{GZ % "cls"} p4 --mutate=p3_shift --out={out}/P4_p3_shift.json')
for n, k in enumerate(ORDER):
    j(B, f'D_{k}', f'after:S0_build,P3_plant3,P4_none {GZ % "cls"} star --key={k} --out={out}/star_{TAG[k]}.json')
FAMREC = dict(up=['hist/star_1.0875.json', 'runs/star_1.0781.json', 'runs/star_1.0771.json', 'hist/star_1.0750.json', 'runs/star_1.0719.json', 'hist/star_1.0688.json'],
              c03=['hist/star_1.1750.json', 'hist/star_1.1781.json', 'runs/star_1.18088.json', 'hist/star_1.1812.json', 'hist/star_1.1875.json'])
for fam, recs in FAMREC.items():
    dep = 'after:D_G0' if fam == 'c03' else 'after:D_U2'
    arg = ','.join('$R558/' + r for r in recs)
    j(B, f'V_{fam}', f'{dep} {GZ % "cls"} verdict --records={arg} --out={out}/verdict_{fam}.json')
    for m in ('root_last', 'root_far', 'variant_shift', 'cls_flip', 'sign_flip', 'count_split'):
        j(B, f'V_{fam}_{m}', f'after:V_{fam} {GZ % "cls"} verdict --records={arg} --mutate={m} --out={out}/verdict_{fam}__m_{m}.json')
for m, part in (('ring_shift', 'ring'), ('ring_conj', 'ring'), ('box_shift', 'box'), ('box_conj', 'box'), ('box_coarse', 'box'), ('r2_nocenter', 'ring')):
    j(B, f'M_U0_{m}', f'after:D_U0 {GZ % "cls"} star --key=U0 --record-in={out}/star_1.0771.json --parts={part} --mutate={m} --out={out}/star_1.0771__m_{m}.json')
os.makedirs(f'{R}/lists', exist_ok=True)
for name, lst in (('A', A), ('B', B)):
    open(f'{R}/lists/{name}.txt', 'w').write('\n'.join(lst) + '\n')
    print(name, len(lst), 'jobs')
