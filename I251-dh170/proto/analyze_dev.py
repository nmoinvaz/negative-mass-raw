"""Design analysis of the resolution signal on the development seeds (1001-1100) and the planted, noise-only and
entire series of the prototype. Run from this folder: python3 analyze_dev.py > p04_analysis.txt"""
import math, collections
from load import load, fl

DELTA = {'F64': 1e-10, 'Dd': 1e-19, 'Qd': 1e-38}
dev = load('p04_weak_dev_1001-1100.csv')


def combined(r, z, stat='n6_q90'):
    return math.hypot(fl(r, 'rel_bar'), z * fl(r, stat))


def counts(rows, cap, z, stat='n6_q90'):
    cells = collections.defaultdict(lambda: [0, 0, 0])  # unresolved, right, confidently wrong
    for r in rows:
        bar = combined(r, z, stat)
        k = (r['id'], r['lane'], r['m'])
        if not bar <= cap:
            cells[k][0] += 1
        elif r['kind'] == 'Pair' or not fl(r, 'err_s_rel') <= bar:
            cells[k][2] += 1
        else:
            cells[k][1] += 1
    return cells


def summary(cells):
    right = sum(v[1] for v in cells.values())
    wrong = sum(v[2] for v in cells.values())
    n20 = [k for k, v in cells.items() if v[1] + v[2] >= 20]
    bad = [k for k in n20 if cells[k][2] / (cells[k][1] + cells[k][2]) > 0.05]
    return right, wrong, len(n20), len(bad)


print('== 1. resolved, right and confidently wrong on the development seeds (9000 series, 90 cells of 100)')
print('rule                                   right wrong cells>=20 resolved  cells >5% wrong')
print('legacy: spread bar only, cap 0.05     %6d %5d %8d %16d' % summary(counts(dev, 0.05, 0)))
for cap in (0.075, 0.10, 0.15, 0.20):
    print('spread bar only, cap %-5.3g             %6d %5d %8d %16d' % ((cap,) + summary(counts(dev, cap, 0))))
for z in (1, 2, 3):
    for cap in (0.05, 0.10, 0.15):
        print('noise bar z=%d, cap %-5.3g               %6d %5d %8d %16d' % ((z, cap) + summary(counts(dev, cap, z))))
print()
print('== 2. other statistics of the replicate response, z=1 and 2, cap 0.10 (right wrong cells>=20 bad)')
for stat in ('n4_q90', 'n6_q75', 'n6_q90', 'n6_qmax', 'n6_rms'):
    print('%-8s z=1 %s   z=2 %s' % (stat, summary(counts(dev, 0.10, 1, stat)), summary(counts(dev, 0.10, 2, stat))))
print()
print('== 3. the 18 confidently wrong results of the legacy rule on the development seeds')
print('series lane m seed kind model rel_bar err_s n6_q90 dh6')
for r in sorted(dev, key=lambda r: fl(r, 'n6_q90')):
    bar = fl(r, 'rel_bar')
    if bar <= 0.05 and (r['kind'] == 'Pair' or not fl(r, 'err_s_rel') <= bar):
        print(r['id'], r['lane'], r['m'], r['seed'], r['kind'], r['model'], '%.3e %.3e %.3e %.3e' % (
            bar, fl(r, 'err_s_rel'), fl(r, 'n6_q90'), fl(r, 'dh6')))
print()
print('== 4. candidates B (window agreement) and C (rows above 3 delta-hat), kept among the legacy-resolved')
res = [r for r in dev if r['verdict'] in ('R', 'W')]
tw = sum(r['verdict'] == 'W' for r in res)
tr = len(res) - tw
for name, f, ts in (('agree', lambda r: int(r['agree']), (1, 2, 3, 4, 6, 8)),
                    ('above/rows', lambda r: int(r['above']) / max(1, int(r['rows'])), (0.9, 1.0))):
    for t in ts:
        keep = [r for r in res if f(r) >= t]
        w = sum(r['verdict'] == 'W' for r in keep)
        print('%-10s >= %-4g kept right %4d of %d, kept wrong %2d of %d' % (name, t, len(keep) - w, tr, w, tw))
print()
print('== 5. the noise estimate against the planted noise (resolved by the new rule, cap 0.10, z=2)')
for lane, d in DELTA.items():
    v = sorted(fl(r, 'dh6') / d for r in dev if r['lane'] == lane and combined(r, 2) <= 0.10 and fl(r, 'dh6') > 0)
    q = lambda p: v[min(len(v) - 1, int(p * len(v)))]
    print('%-3s n=%4d  dh6/delta  min %.2f  q05 %.2f  q50 %.2f  q95 %.2f  max %.2f' % (lane, len(v), v[0], q(.05), q(.5), q(.95), v[-1]))
kept = [r for r in dev if combined(r, 2) <= 0.10 and r['kind'] != 'Pair']
print('coverage: %d kept, max error / combined bar %.3f, max error / spread bar %.3f' % (
    len(kept), max(fl(r, 'err_s_rel') / combined(r, 2) for r in kept),
    max(fl(r, 'err_s_rel') / fl(r, 'rel_bar') for r in kept)))
print()
print('== 6. planted cases (72 rows), noise-only and entire series (309 rows): the new rule, z=2, cap 0.10')
pl = load('p03_planted.csv')
print('planted rows whose kind changes (legacy cap 0.05 -> combined bar at cap 0.10):')
for r in pl:
    a, c = fl(r, 'rel_bar'), combined(r, 2)
    if (a <= 0.05) != (c <= 0.10):
        print('  ', r['id'], r['lane'], 'bar %.3e combined %.3e' % (a, c))
print('largest combined / spread bar among resolved planted rows: %.3g' % max(combined(r, 2) / fl(r, 'rel_bar') for r in pl if fl(r, 'rel_bar') > 0 and combined(r, 2) <= 0.10))
nz = load('p03_noise.csv')
print('noise-only and entire rows: %d, resolved by the new rule: %d, smallest spread bar %.4f, smallest combined bar %.4f' % (
    len(nz), sum(combined(r, 2) <= 0.10 for r in nz), min(fl(r, 'rel_bar') for r in nz), min(combined(r, 2) for r in nz)))
print()
print('== 7. the two key series (p03_core.csv)')
for r in load('p03_core.csv'):
    print(r['id'], r['lane'], 'seed', r['seed'], r['model'], 'first', r['first'], 'degree', r['degree'],
          'bar %.3e err_s %.3e dh6 %.3e n6_q50 %.3e n6_q90 %.3e n6_aq90 %.3e agree %s far %s above %s/%s' % (
              fl(r, 'rel_bar'), fl(r, 'err_s_rel'), fl(r, 'dh6'), fl(r, 'n6_q50'), fl(r, 'n6_q90'), fl(r, 'n6_aq90'),
              r['agree'], r['far'], r['above'], r['rows']))
print()
print('== 8. what the new rule does to the 18 confidently wrong results of the legacy rule (z=2, cap 0.10)')
leg = [r for r in dev if fl(r, 'rel_bar') <= 0.05 and (r['kind'] == 'Pair' or not fl(r, 'err_s_rel') <= fl(r, 'rel_bar'))]
unres = [r for r in leg if combined(r, 2) > 0.10]
cov = [r for r in leg if combined(r, 2) <= 0.10 and r['kind'] != 'Pair' and fl(r, 'err_s_rel') <= combined(r, 2)]
print('wrong under the legacy rule: %d; unresolved under the new: %d; resolved and covered by the new bar: %d; still wrong: %d' % (
    len(leg), len(unres), len(cov), len(leg) - len(unres) - len(cov)))
print('their n6_q90: min %.2e max %.2e; smallest 2*n6_q90 / error of s: %.2f' % (
    min(fl(r, 'n6_q90') for r in leg), max(fl(r, 'n6_q90') for r in leg),
    min(2 * fl(r, 'n6_q90') / fl(r, 'err_s_rel') for r in leg)))
print()
print('== 9. cells judged by the criterion (20 or more resolved), development seeds: bar only at cap 0.10 and 0.20')
for cap in (0.05, 0.10, 0.20):
    c = counts(dev, cap, 0)
    for k, v in sorted(c.items()):
        if v[1] + v[2] >= 20 and v[2] > 0.05 * (v[1] + v[2]):
            print('cap %.2f' % cap, k, 'resolved %d wrong %d (%.1f %%)' % (v[1] + v[2], v[2], 100.0 * v[2] / (v[1] + v[2])))
print()
print('== 10. how to combine the two bars (statistic n6_q90, cap 0.10): right wrong cells>=20 bad')
for z in (1, 2):
    for name, f in (('hypot', lambda a, b: math.hypot(a, b)), ('sum', lambda a, b: a + b), ('max', max)):
        cells = collections.defaultdict(lambda: [0, 0, 0])
        for r in dev:
            bar = f(fl(r, 'rel_bar'), z * fl(r, 'n6_q90'))
            k = (r['id'], r['lane'], r['m'])
            if not bar <= 0.10:
                cells[k][0] += 1
            elif r['kind'] == 'Pair' or not fl(r, 'err_s_rel') <= bar:
                cells[k][2] += 1
            else:
                cells[k][1] += 1
        print('z=%d %-6s' % (z, name), summary(cells))
print()
print('== 11. planted rows with the largest ratio of the combined bar (z=2) to the spread bar')
rs = sorted([r for r in pl if fl(r, 'rel_bar') > 0], key=lambda r: -combined(r, 2) / fl(r, 'rel_bar'))
for r in rs[:5]:
    print(r['id'], r['lane'], r['kind'], 'spread bar %.2e combined %.2e ratio %.1f error of s %.2e' % (
        fl(r, 'rel_bar'), combined(r, 2), combined(r, 2) / fl(r, 'rel_bar'), fl(r, 'err_s_rel')))
print()
print('== 12. the last coefficient of the two key series (cK), against the noise estimate of the 6 rows (dh6)')
for r in load('p03_core.csv'):
    print(r['id'], r['lane'], 'cK %.3e dh6 %.3e dh6/cK %.2e' % (fl(r, 'cK'), fl(r, 'dh6'), fl(r, 'dh6') / abs(fl(r, 'cK'))))
