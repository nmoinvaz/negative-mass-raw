#!/usr/bin/env python3
"""Writes lists/A.txt and lists/B.txt of I558-rpi5 (jobs name|command, see launch_I558.sh).  Run from the folder: python3 scripts/make_lists.py"""
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GZ = '$PY gzero558_%s.py'
VARS = ('rm20', 'rm28', 'rm44', 'rfar80', 'rfar150', 'gauss6', 'gauss10', 'mesh_half', 'r00_1e-3', 'r00_5e-3')
TAG = dict(G0='1.18088', U0='1.0771', U1='1.0781', U2='1.0719')
ORDER = ('U1', 'U0', 'U2', 'G0')
out = '$R558/runs'
A, B = [], []                    # A.txt: first and only list of worker A; B.txt (first list of worker B, stopped, see README A2) is kept as it ran; B2.txt is written here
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
j(B, 'S0_build_r2', f'{GZ % "star"} build --out={out}/S0_r2.json')
j(B, 'S0_star_off_r2', f'afterok:S0_build_r2 {GZ % "star"} build --mutate=star_off --keys=U0 --out={out}/S0_star_off_r2.json')
j(B, 'K2_none', f'afterok:S0_build_r2 {GZ % "star"} kappa --k2 --out={out}/K2_none.json')
j(B, 'K2_kappa', f'afterok:S0_build_r2 {GZ % "star"} kappa --k2 --mutate=kappa --out={out}/K2_kappa.json')
j(B, 'P4_none_r2', f'{GZ % "cls"} p4 --out={out}/P4_none_r2.json')
j(B, 'P4_p3_shift_r2', f'{GZ % "cls"} p4 --mutate=p3_shift --out={out}/P4_p3_shift_r2.json')
# A4: P2 failed as declared; RP-L of #556 (ladder verdict on the planted rows) added as the gate, run before the D jobs for none and dropagree
j(B, 'P2L_none', f'after:P2_none $PY ellscale556_rpl.py --src=P2_none --out={out}/P2L_none.json')
j(B, 'P2L_dropagree', f'after:P2_none $PY ellscale556_rpl.py --src=P2_none --mutate=dropagree --out={out}/P2L_dropagree.json')
for n, k in enumerate(ORDER):
    j(B, f'D_{k}', f'afterok:S0_build_r2,P3_plant3,P4_none_r2 {GZ % "cls"} star --key={k} --out={out}/star_{TAG[k]}.json')
FAMREC = dict(up=['hist/star_1.0875.json', 'runs/star_1.0781.json', 'runs/star_1.0771.json', 'hist/star_1.0750.json', 'runs/star_1.0719.json', 'hist/star_1.0688.json'],
              c03=['hist/star_1.1750.json', 'hist/star_1.1781.json', 'runs/star_1.18088.json', 'hist/star_1.1812.json', 'hist/star_1.1875.json'])
for fam, recs in FAMREC.items():
    dep = 'after:D_G0' if fam == 'c03' else 'after:D_U1,D_U0,D_U2'     # a D job exits 1 for class undetermined; the verdict reads the records
    arg = ','.join('$R558/' + r for r in recs)
    j(B, f'V_{fam}', f'{dep} {GZ % "cls"} verdict --records={arg} --out={out}/verdict_{fam}.json')
    for m in ('root_last', 'root_far', 'variant_shift', 'cls_flip', 'sign_flip', 'count_split'):
        j(B, f'V_{fam}_{m}', f'after:V_{fam} {GZ % "cls"} verdict --records={arg} --mutate={m} --out={out}/verdict_{fam}__m_{m}.json')
for m, part in (('ring_shift', 'ring'), ('ring_conj', 'ring'), ('box_shift', 'box'), ('box_conj', 'box'), ('box_coarse', 'box'), ('r2_nocenter', 'ring')):
    j(B, f'M_U0_{m}', f'after:D_U0 {GZ % "cls"} star --key=U0 --record-in={out}/star_1.0771.json --parts={part} --mutate={m} --out={out}/star_1.0771__m_{m}.json')
for m in ('conj', 'rate2', 'noise'):
    j(B, f'P2L_{m}', f'after:P2_{m} $PY ellscale556_rpl.py --src=P2_{m} --out={out}/P2L_{m}.json')
# A5: K2 fired on 2 of 5 rows only; K3 contrast check from the stored K2 rows
j(B, 'K3_none', f'after:K2_none,K2_kappa $PY gzero558_summary.py k3 --out={out}/K3_none.json')
j(B, 'K3_same', f'after:K2_none,K2_kappa $PY gzero558_summary.py k3 --mutate=same --out={out}/K3_same.json')
# A6: B2 stopped at D_U0 (the D jobs ran #520's ray D through gzero558_cls's import of compact_polar_cross527); B3 reruns the D side behind G1
B3 = []
j(B3, 'G1_none', f'{GZ % "cls"} guard --out={out}/G1_none.json')
j(B3, 'G1_ray_import', f'{GZ % "cls"} guard --mutate=ray_import --out={out}/G1_ray_import.json')
j(B3, 'P4_none_r3', f'afterok:G1_none {GZ % "cls"} p4 --out={out}/P4_none_r3.json')
j(B3, 'P4_p3_shift_r3', f'afterok:G1_none {GZ % "cls"} p4 --mutate=p3_shift --out={out}/P4_p3_shift_r3.json')
for k in ORDER:
    j(B3, f'D_{k}', f'afterok:S0_build_r2,P3_plant3,P4_none_r3,G1_none {GZ % "cls"} star --key={k} --out={out}/star_{TAG[k]}.json')
B3 += [l for l in B if l.startswith(('V_', 'M_U0_', 'P2L_conj', 'P2L_rate2', 'P2L_noise', 'K3_'))]
# C-X, PR, H2 and E1 from the stored records (gzero558_summary.py claims / energy) and their mutations
AFTER_ALL = 'after:' + ','.join([f'D_{k},C_{k},T_{k}' for k in ORDER] + [f'E_{k}' for k in ORDER])
j(B3, 'X_energy_none', f'{AFTER_ALL} $PY gzero558_summary.py energy')
j(B3, 'X_claims_none', f'{AFTER_ALL} $PY gzero558_summary.py claims')
for m in ('d_shift', 'pred_shift', 'g_scale'):
    j(B3, f'X_claims_{m}', f'{AFTER_ALL} $PY gzero558_summary.py claims --mutate={m}')
os.makedirs(f'{R}/lists', exist_ok=True)
for name, lst in (('A', A), ('B2', B), ('B3', B3)):
    open(f'{R}/lists/.{name}.tmp', 'w').write('\n'.join(lst) + '\n')
    os.replace(f'{R}/lists/.{name}.tmp', f'{R}/lists/{name}.txt')
    print(name, len(lst), 'jobs')
