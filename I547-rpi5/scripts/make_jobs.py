"""Job lists of #547: make_jobs.py P|A|K|BP|BA  -> jobs_<stage>.txt (refuses to overwrite). Line: dir|tag|script|args.
Stage BA reads data/clusters.json (written by indep_ell3_547_record.py from the finished grid), BP reads
data/clusters_p.json (from the planted window)."""
import json, os, sys
sys.path.insert(0, os.path.expanduser('~/Source/negative-mass-i547/phase2/nonradial'))
import indep_ell3_547_grid as G

D = os.path.dirname(os.path.abspath(__file__))
SCR = 'indep_ell3_544.py'
BASE = '--L 50 --N 451 --tail true1'
CONFIRM_MAX = 25   # distinct zeros confirmed, most starts first


def fmt(s):
    return f'{s.real:.6e}{s.imag:+.6e}j'


def fmt12(re, im):
    return f'{re:.12e}{im:+.12e}j'


def jl(ss):
    return ';'.join(fmt(s) for s in ss)


stage = sys.argv[1]
lines = []
if stage == 'P':
    lines.append(f'p|p_l2_win|{SCR}|--ell 2 {BASE} --starts {jl(G.planted())} --tag p')
    lines.append(f'p|p_l2_ell|{SCR}|--ell 2 {BASE} --mutate ell --starts {jl(G.planted())} --tag p_ell')
elif stage == 'A':
    for i in range(len(G.IM_ROWS)):
        lines.append(f'a|g_row{i:02d}|{SCR}|--ell 3 {BASE} --starts {jl(G.row(i))} --tag a')
elif stage == 'K':
    for m in ('ell', 'qsign'):
        lines.append(f'k|k_{m}|{SCR}|--ell 3 {BASE} --mutate {m} --starts {jl(G.kstarts())} --tag k')
elif stage in ('BP', 'BA'):
    for sub, fn, ell in ((('p', 'clusters_p.json', 2),) if stage == 'BP' else (('b', 'clusters.json', 3),)):
        p = os.path.join(D, '..', 'data', fn)
        if not os.path.exists(p):
            raise SystemExit(f'{p} missing')
        cl = json.load(open(p))
        if sub == 'b':
            cl = sorted(cl, key=lambda c: -c['n'])[:CONFIRM_MAX]
        for c in cl:
            st = fmt12(c['re'], c['im'])
            lines.append(f"{sub}|c60_{c['id']}|{SCR}|--ell {ell} --L 60 --N 541 --tail true1 --starts {st} --tag c60")
            lines.append(f"{sub}|cell_{c['id']}|{SCR}|--ell {ell} {BASE} --mutate ell --starts {st} --tag cell")
else:
    raise SystemExit('stage P|A|K|BP|BA')
out = os.path.join(D, f'jobs_{stage}.txt')
if os.path.exists(out):
    raise SystemExit(f'{out} exists, not overwriting')
open(out, 'w').write('\n'.join(lines) + '\n')
print(f'{out}: {len(lines)} jobs')
