#!/usr/bin/env python3
"""make_lists.py STAGE FAM OUT: writes the nested job list of one stage from the records that exist now (README of I559-rpi5, Part B and A2).

  pass2  keys, `parts` per accepted star (box stars first), the verdict; c04 adds the star and verdict mutations on the anchor
  s1     c03 only: the S controls and the gate `sgate`; then S0 and the T run of every accepted star (anchor, chain ends and brackets first)
  s2     ladder stars: C, ten T variants; E stars: E; c03's lowest star: the eight E mutations; c04's anchor: the C mutations

Run from the folder with the environment of the queue (R559 NR PY).  The lists are written with `name|command`; see launch_I559.sh."""
import json
import os
import subprocess
import sys

R = os.environ['R559']
NR = os.environ['NR']
PY = os.environ['PY']
VARS = ('rm20', 'rm28', 'rm44', 'rfar80', 'rfar150', 'gauss6', 'gauss10', 'mesh_half', 'r00_1e-3', 'r00_5e-3')
E_MUT = ('swapab', 'c2', 'noH0p', 'noi', 'csign', 'drop_H0F', 'Ecut3', 'noBW')
STAR_MUT = (('ring_shift', 'no'), ('ring_conj', 'no'), ('box_shift', 'yes'), ('box_conj', 'yes'), ('box_coarse', 'yes'), ('box_w_fixed', 'yes'))
VERD_MUT = ('root_last', 'root_far', 'variant_shift', 'cls_flip', 'sign_flip', 'count_split')
ANCHOR = {'c03': 1.15, 'c04': 1.30}
TRACKS = {'c03': ['c03_down', 'c03_anchor'], 'c04': ['c04_down', 'c04_up', 'c04_anchor']}
out_dir = '$R559/runs'
RC = '$PY -u chain559_real.py'
SUM = [os.environ.get('PY', sys.executable), os.path.join(NR, 'chain559_summary.py')]


def run(cmd):
    r = subprocess.run(cmd, cwd=NR, capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    sys.stderr.write(r.stderr)
    if r.returncode:
        raise SystemExit(f'{" ".join(cmd)} exit {r.returncode}')
    return r.stdout


def tracks(fam):
    ts = [f'{R}/runs/{t}.json' for t in TRACKS[fam] if os.path.exists(f'{R}/runs/{t}.json')]
    if not ts:
        raise SystemExit(f'no track of {fam}')
    return ts


def load(p):
    return json.load(open(p)) if os.path.exists(p) else None


def keys_of(fam):
    ks = load(f'{R}/runs/keys_{fam}.json') or {}
    return sorted(ks, key=lambda k: -ks[k]['alpha']), ks


def stage_pass2(fam):
    ts = tracks(fam)
    run([PY, 'chain559.py', 'keys', '--fam=' + fam, '--tracks=' + ','.join(ts), f'--out={R}/runs/keys_{fam}.json'])
    plan = f'{R}/runs/plan_{fam}.txt'
    run([PY, 'chain559.py', 'plan', '--fam=' + fam, '--tracks=' + ','.join(ts), f'--anchor={ANCHOR[fam]}', f'--out={plan}'])
    lines = [l.rstrip('\n') for l in open(plan) if l.strip()]
    box = [l for l in lines if '--box=yes' in l]
    ring = [l for l in lines if '--box=no' in l]
    ks, kd = keys_of(fam)
    akey = f'{fam}_{ANCHOR[fam]:.4f}'
    if akey not in kd:
        raise SystemExit(f'the anchor {akey} is not among the accepted stars of {fam}')
    jobs = box + ring
    names = [l.split('|')[0] for l in jobs]
    jobs.append(f'verdict_{fam}|after:{",".join(names)} bash $R559/scripts/run_verdict.sh {fam}')
    if fam == 'c04':
        rec = f'{out_dir}/star_{akey}.json'
        trk = [t for t in ts if t.endswith('c04_anchor.json')][0]
        for m, bx in STAR_MUT:
            jobs.append(f'M_{akey}_{m}|after:parts_{akey} $PY -u chain559.py parts --track={trk} --alpha={ANCHOR[fam]:.4f} --box={bx} --record-in={rec} '
                        f'--mutate={m} --out={out_dir}/star_{akey}__m_{m}.json')
        for m in VERD_MUT:
            jobs.append(f'V_{fam}_{m}|after:verdict_{fam} bash $R559/scripts/run_verdict.sh {fam} {m}')
    return jobs


def stage_s1(fam):
    ks, kd = keys_of(fam)
    if not ks:
        raise SystemExit(f'no keys for {fam}')
    jobs = []
    if fam == 'c03':
        both = 'c04_1.3000,c03_1.1500'
        j = jobs.append
        j(f'S0_anchors|$PY chain559_star.py build --keys={both} --out={out_dir}/S0_anchors.json')
        j(f'S0_star_off|after:S0_anchors $PY chain559_star.py build --mutate=star_off --keys=c04_1.3000 --out={out_dir}/S0_star_off.json')
        c03 = 'c03_1.1500'
        j(f'K2_none|after:S0_anchors $PY chain559_star.py kappa --k2 --keys={c03} --out={out_dir}/K2_none.json')
        j(f'K2_kappa|after:S0_anchors $PY chain559_star.py kappa --k2 --mutate=kappa --keys={c03} --out={out_dir}/K2_kappa.json')
        j(f'K3b_none|after:K2_none,K2_kappa $PY chain559_summary.py k3 --out={out_dir}/K3b_none.json')
        j(f'K3b_same|after:K2_none,K2_kappa $PY chain559_summary.py k3 --mutate=same --out={out_dir}/K3b_same.json')
        c04 = 'c04_1.3000'                                                       # README A4: reported, not gated
        j(f'K2c04_none|after:S0_anchors $PY chain559_star.py kappa --k2 --keys={c04} --out={out_dir}/K2c04_none.json')
        j(f'K2c04_kappa|after:S0_anchors $PY chain559_star.py kappa --k2 --mutate=kappa --keys={c04} --out={out_dir}/K2c04_kappa.json')
        j(f'K3c04b_none|after:K2c04_none,K2c04_kappa $PY chain559_summary.py k3 --base=K2c04 --out={out_dir}/K3c04b_none.json')
        j(f'K3c04b_same|after:K2c04_none,K2c04_kappa $PY chain559_summary.py k3 --base=K2c04 --mutate=same --out={out_dir}/K3c04b_same.json')
        j(f'K2e_none|after:S0_anchors $PY chain559_star.py kappa_e --keys={c04} --out={out_dir}/K2e_none.json')
        j(f'K2e_kappa|after:S0_anchors $PY chain559_star.py kappa_e --mutate=kappa --keys={c04} --out={out_dir}/K2e_kappa.json')
        j(f'K3eb_none|after:K2e_none,K2e_kappa $PY chain559_summary.py k3 --base=K2e --out={out_dir}/K3eb_none.json')
        j(f'K3eb_same|after:K2e_none,K2e_kappa $PY chain559_summary.py k3 --base=K2e --mutate=same --out={out_dir}/K3eb_same.json')
        for m in ('none', 'rate2', 'conj', 'noise'):
            mm = '' if m == 'none' else f' --mutate={m}'
            j(f'PL_{m}|$PY realaxis554_pl.py{mm} --out={out_dir}/pl_{m}.json')
        for m in ('none', 'rate2'):
            mm = '' if m == 'none' else f' --mutate={m}'
            j(f'P2_{m}|{RC} plant --keys={both}{mm} --out={out_dir}/P2_{m}.json')
        j(f'P2L_none|after:P2_none $PY ellscale556_rpl.py --src=P2_none --out={out_dir}/P2L_none.json')
        j(f'P2L_dropagree|after:P2_none $PY ellscale556_rpl.py --src=P2_none --mutate=dropagree --out={out_dir}/P2L_dropagree.json')
        j(f'P2L_rate2|after:P2_rate2 $PY ellscale556_rpl.py --src=P2_rate2 --out={out_dir}/P2L_rate2.json')
        for m in ('none', 'drop_cross', 'inL', 'noBW'):
            mm = '' if m == 'none' else f' --mutate={m}'
            j(f'P5_{m}|$PY energy557_plant.py{mm} --cache=$R559/cache --out={out_dir}/P5_{m}.json')
        exp = json.load(open(f'{R}/lists/expected_s.json'))
        j(f'sgate|after:{",".join(n for n, v in exp.items() if n != "sgate")} $PY chain559.py gate --expect=$R559/lists/expected_s.json')
    a = ANCHOR[fam]
    first = [f'{fam}_{a:.4f}', ks[0], ks[-1]]
    v = load(f'{R}/runs/verdict_{fam}.json')
    if v:
        det = [r for r in v['rows'] if r['cls'] in ('growing', 'decaying')]
        for u, w in zip(det, det[1:]):
            if u['cls'] != w['cls']:
                first += [f'{fam}_{u["alpha"]:.4f}', f'{fam}_{w["alpha"]:.4f}']
    order = []
    for k in first + sorted(ks, key=lambda k: abs(kd[k]['alpha'] - a)):
        if k in kd and k not in order:
            order.append(k)
    jobs.append(f'S0_{fam}|after:sgate $PY chain559_star.py build --keys={",".join(order)} --out={out_dir}/S0_{fam}.json')
    for k in order:
        jobs.append(f'T_{k}|afterok:sgate {RC} run554 --key={k}')
    return jobs


def stage_s2(fam):
    info = json.loads(run(SUM + ['ladder_keys', '--fam=' + fam]).strip().splitlines()[-1])
    lad, estars = info['ladder'], info['energy']
    jobs = []
    for k in lad:
        jobs.append(f'C_{k}|afterok:sgate {RC} cand --key={k} --out={out_dir}/R1_{k}.json')
        for v in VARS:
            jobs.append(f'T_{k}_{v}|after:C_{k} {RC} run554 --key={k} --variant={v}')
        if k in estars:
            jobs.append(f'E_{k}|after:C_{k} $PY -u chain559_energy.py --key={k}')
    if fam == 'c03':
        k0 = estars[0]
        for m in E_MUT:
            jobs.append(f'E_{k0}_{m}|after:E_{k0} $PY -u chain559_energy.py --key={k0} --mutate={m}')
    else:
        for m in ('ell', 'qsign'):
            jobs.append(f'C_c04_1.3000_{m}|after:C_c04_1.3000 {RC} cand --key=c04_1.3000 --mutate={m} --out={out_dir}/R1_c04_1.3000__m_{m}.json')
    return jobs


if __name__ == '__main__':
    stage, fam, out = sys.argv[1:4]
    jobs = {'pass2': stage_pass2, 's1': stage_s1, 's2': stage_s2}[stage](fam)
    tmp = out + '.tmp'
    open(tmp, 'w').write('\n'.join(jobs) + '\n')
    os.replace(tmp, out)
    print(f'{out}: {len(jobs)} jobs')
    for l in jobs:
        print('  ' + l.split('|')[0])
