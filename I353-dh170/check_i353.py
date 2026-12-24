"""Independent check of #353 (convergence.py: tagged same-r_m variants, one printed D per variant).

It reads the stored partial files with json and parses the outputs as text, and shares nothing with convergence.py but
the spread's definition, (max - min) / |mean| over the same-r_m variants, and the number formats.

  python3 check_i353.py records            each stored record's results, sha256 and tasks left for its output's gammas
  python3 check_i353.py predict            old and new spread per row from the stored D (the prediction, before the run)
  python3 check_i353.py check [--mutate=sign|spread|block]
                                           the new outputs against old/, the prediction and the records; exit 1 on a fail

check reads the new outputs from NEW (default ../../negative-mass-i353/phase2/nonradial) and the records from REC
(default ./records), the copies the replay ran on.  --mutate breaks one input of the check in memory, which must fail it.
"""
import sys, os, re, json, hashlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.dirname(HERE)
NEW = os.environ.get('NEW', os.path.join(os.path.dirname(RAW), 'negative-mass-i353', 'phase2', 'nonradial'))
REC = os.environ.get('REC', os.path.join(HERE, 'records'))
MUT = next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--mutate=')), None)
assert MUT in (None, 'sign', 'spread', 'block')

BASE = 'base (rtol1e-10, phi_cut1e-9, R60)'
PHI = 'phi_cut 1e-12 (larger r_m)'
VARS = [BASE, 'rtol 1e-12', PHI, 'background R=90', 'r0 = 3e-3']
TAG = {BASE: True, 'rtol 1e-12': True, PHI: False, 'background R=90': True, 'r0 = 3e-3': True}
STORED = {2: 'I114-win/ctl_nocap/convergence_l2_w0.7603.partial.csv',
          4: 'I4-win/convergence_l4_w0.7603.partial.csv',
          5: 'I114-win/convergence_l5_w0.7603.partial.csv',
          6: 'I114-win/convergence_l6_w0.7603.partial.csv'}
LS = [2, 4, 5, 6]


def load(path):
    res = {}
    for line in open(path):
        rec = json.loads(line)
        if isinstance(rec, list):
            res[(rec[0], rec[1])] = rec[2]
    return res


def spread(vals):
    return (max(vals) - min(vals)) / abs(np.mean(vals))


def pair(Ds):
    old = [Ds[k] for k in VARS if 'phi_cut' not in k]
    new = [Ds[k] for k in VARS if TAG[k]]
    return spread(old), spread(new)


def margin(x):
    """relative distance of x from the nearest rounding boundary of its .1e print"""
    m = float(f"{x:.6e}".split('e')[0])
    return abs((m * 10) % 1 - 0.5) / 10 / m


def predict():
    print("| l | gamma | old printed | new printed | old, 5 digits | new, 5 digits | base inside the old range |")
    print("|---|---|---|---|---|---|---|")
    chg, marg, n, differ = 0.0, 1.0, 0, 0
    for l in LS:
        res = load(os.path.join(RAW, STORED[l]))
        gs = sorted({g for _, g in res if g != 'q'})
        for g in gs:
            Ds = {k: res[(k, g)] for k in VARS if (k, g) in res}
            if len(Ds) < 5:
                print(f"| {l} | {g:g} | n/a | n/a | n/a | n/a | n/a |")
                continue
            so, sn = pair(Ds)
            old = [Ds[k] for k in VARS if 'phi_cut' not in k]
            inside = min(old) <= Ds[BASE] <= max(old)
            print(f"| {l} | {g:g} | {so:.1e} | {sn:.1e} | {so:.4e} | {sn:.4e} | {'yes' if inside else 'no'} |")
            n += 1
            differ += f"{so:.1e}" != f"{sn:.1e}"
            chg = max(chg, abs(sn / so - 1))
            marg = min(marg, margin(so), margin(sn))
    print()
    print(f"rows with all five D stored: {n}; rows whose printed spread differs: {differ}; largest |new/old - 1| "
          f"{chg:.2e}; smallest relative distance of a value from a rounding boundary of its print {marg:.2e}")
    print()
    print("old printed -> predicted new printed, one cell per row of the outputs (gamma_max: 3000, 6000, 12000 at l = 4, 5, 6)")
    print("| gamma | l = 2 | l = 4 | l = 5 | l = 6 |")
    print("|---|---|---|---|---|")
    cell = {}
    for l in LS:
        oldout = open(os.path.join(HERE, 'old', f'convergence_l{l}_output.txt')).read().split('\n')
        res = load(os.path.join(RAW, STORED[l]))
        for x in oldout:
            m = ROW.match(x)
            if not m:
                continue
            g, osp = float(m.group(1)), SPR.search(x).group(1)
            if all((k, g) in res for k in VARS):
                cell[(l, g)] = f"{osp} -> {pair({k: res[(k, g)] for k in VARS})[1]:.1e}"
            else:
                cell[(l, g)] = f"{osp} -> no stored D"
    rows = [0.001, 0.03, 0.3, 1, 3, 10, 40, 137, 300, 1000, None]
    for g in rows:
        gmax = {4: 3000, 5: 6000, 6: 12000}
        label = 'gamma_max' if g is None else f"{g:g}"
        cs = [cell.get((l, gmax[l] if g is None and l in gmax else g), '-') if not (g is None and l == 2) else '-' for l in LS]
        print(f"| {label} | " + " | ".join(cs) + " |")


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


GAMS = {2: [0.001, 0.03, 0.3, 1, 3, 10, 40, 137], 4: [0.001, 0.03, 0.3, 1, 3, 10, 40, 137, 300, 1000, 3000],
        5: [0.001, 0.03, 0.3, 1, 3, 10, 40, 137, 300, 1000, 6000],
        6: [0.001, 0.03, 0.3, 1, 3, 10, 40, 137, 300, 1000, 12000]}
OTHERS = ['I4-win/convergence_l5_w0.7603.partial.csv', 'I4-win/convergence_l6_w0.7603.partial.csv',
          'I114-win/regen5/convergence_l5_w0.7603.partial.csv', 'I114-win/regen6/convergence_l6_w0.7603.partial.csv',
          'I114-win/ctl_cap/convergence_l2_w0.7603.partial.csv']


def records():
    print("| record | l | results | sha256 | tasks left for the output's gammas | first left |")
    print("|---|---|---|---|---|---|")
    for path in [STORED[l] for l in LS] + OTHERS:
        l = int(re.search(r'_l(\d)_', path).group(1))
        res = load(os.path.join(RAW, path))
        left = [(k, g) for g in sorted(GAMS[l], reverse=True) for k in VARS + ['q'] if (k, g) not in res]
        print(f"| `{path}` | {l} | {len(res)} | {sha(os.path.join(RAW, path))[:12]} | {len(left)} | "
              f"{left[0] if left else '-'} |")


ROW = re.compile(r'^gamma=\s*(\S+): (.*)$')
BLK = re.compile(r'^  gamma=\s*(\S+)  (.{38})  same_rm=(yes|no)\s+D=(.*)$')
SPR = re.compile(r'rel\.spread \(same r_m\)=(\S+)')
TIM = re.compile(r'\((\d+)s\)\s*$')


def parse(text):
    lines = text.split('\n')
    if lines and lines[-1] == '':
        lines.pop()
    return lines


def mask(row, time=False):
    row = SPR.sub('rel.spread (same r_m)=<S>', row)
    return TIM.sub('(<T>s)', row) if time else row


fails = []


def check(name, ok, detail=''):
    if not ok:
        fails.append(name)
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")


def run_check():
    for l in LS:
        old = parse(open(os.path.join(HERE, 'old', f'convergence_l{l}_output.txt')).read())
        new = parse(open(os.path.join(NEW, f'convergence_l{l}_output.txt')).read())
        part = os.path.join(REC, f'convergence_l{l}_w0.7603.partial.csv')
        res = load(part)
        orig = load(os.path.join(RAW, STORED[l]))
        no = len(old)
        if MUT == 'sign' and l == 4:
            new = [x.replace('signs=[np.float64(-1.0)]', 'signs=[np.float64(1.0)]', 1) if i == 6 else x
                   for i, x in enumerate(new)]
        if MUT == 'spread' and l == 5:
            new = [SPR.sub('rel.spread (same r_m)=9.9e-04', x, 1) if i == 6 else x for i, x in enumerate(new)]
        if MUT == 'block' and l == 6:
            j = next(i for i, x in enumerate(new) if x.startswith('  gamma=') and 'rtol 1e-12' in x and '1.2e+04' in x)
            m = re.search(r'(\d)(e[+-]\d+)$', new[j])
            new[j] = new[j][:m.start()] + ('1' if m.group(1) != '1' else '2') + m.group(2)

        orow = [x for x in old if ROW.match(x)]
        nrow = [x for x in new[:no] if ROW.match(x)]
        check(f"l={l} C0 the row count and the r_m header lines equal the old output",
              len(orow) == len(nrow) and old[:5] == new[:5] and not [x for x in new[:no] if x.startswith('gamma=') and not ROW.match(x)])
        gold = [float(ROW.match(x).group(1)) for x in orow]
        fresh = {g for g in gold if not all((k, g) in orig for k in VARS + ['q'])}
        signs_ok = rest_ok = True
        for o, n_ in zip(orow, nrow):
            g = float(ROW.match(o).group(1))
            tm = (l == 2) or g in fresh
            signs_ok &= re.search(r'signs=\[[^\]]*\]', o).group(0) == re.search(r'signs=\[[^\]]*\]', n_).group(0)
            rest_ok &= mask(o, tm) == mask(n_, tm)
        check(f"l={l} C1 the sign sets equal the old output's, row by row", signs_ok)
        check(f"l={l} C2 every other field of every row equals the old output's (time too, unless it is a fresh row or l = 2)",
              rest_ok, f"fresh rows: {sorted(fresh)}")

        pred_ok = old_ok = True
        for o, n_ in zip(orow, nrow):
            g = float(ROW.match(o).group(1))
            Ds = {k: res[(k, g)] for k in VARS}
            so, sn = pair(Ds)
            old_ok &= SPR.search(o).group(1) == f"{so:.1e}"
            pred_ok &= SPR.search(n_).group(1) == f"{sn:.1e}"
        check(f"l={l} C3 the old rule on the record gives the old output's spreads (the predictor reproduces known output)",
              old_ok)
        check(f"l={l} C4 the new printed spreads equal the tagged spread of the record's D", pred_ok,
              f"{len(orow) - len(fresh)} rows predicted from stored D before the run, {len(fresh)} fresh")

        tail = new[no:]
        head_ok = len(tail) >= 2 and tail[0] == '' and tail[1].startswith('D per variant')
        blk = {}
        for x in tail[2:]:
            m = BLK.match(x)
            if m:
                blk[(float(m.group(1)), m.group(2).strip())] = (m.group(3), m.group(4))
        check(f"l={l} C5 the block has one line per (gamma, variant)", head_ok and len(blk) == len(gold) * 5 and len(tail) == 2 + len(blk))
        ok = True
        for g in gold:
            for k in VARS:
                tag, d = blk.get((g, k), (None, None))
                ok &= tag == ('yes' if TAG[k] else 'no') and d == f"{res[(k, g)]:+.12e}"
        check(f"l={l} C6 each printed D equals the record's to 12 digits, with the tag of the table", ok)
        ok = True
        for o, n_ in zip(orow, nrow):
            g = float(ROW.match(o).group(1))
            vals = [float(blk[(g, k)][1]) for k in VARS if blk.get((g, k), ('no',))[0] == 'yes']
            ok &= SPR.search(n_).group(1) == f"{spread(vals):.1e}"
            ok &= re.search(r'D_base=(\S+)', n_).group(1) == f"{float(blk[(g, BASE)][1]):+.6e}"
        check(f"l={l} C7 the printed spread and D_base are those of the printed block", ok)
        same = (sha(part) == sha(os.path.join(RAW, STORED[l]))) if l != 2 else \
            open(part, 'rb').read().startswith(open(os.path.join(RAW, STORED[l]), 'rb').read())
        check(f"l={l} C8 the record is the stored file unchanged" if l != 2 else
              f"l={l} C8 the record begins with the stored file's bytes", same)
        check(f"l={l} C9 the record holds every task of every row",
              all((k, g) in res for g in gold for k in VARS + ['q']))
    print()
    print(f"{len(fails)} check(s) failed" + (": " + "; ".join(fails) if fails else ""))
    return 1 if fails else 0


if __name__ == '__main__':
    mode = next((a for a in sys.argv[1:] if not a.startswith('--')), None)
    if mode == 'records':
        records()
    elif mode == 'predict':
        predict()
    elif mode == 'check':
        sys.exit(run_check())
    else:
        sys.exit(__doc__)
