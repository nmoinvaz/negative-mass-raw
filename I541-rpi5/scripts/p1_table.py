"""Table of the part 1 results of #541: reads logs/p1_*.log, prints markdown (value of record, bar, exit; each mutation's value, exit)."""
import re, os, sys
L = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'logs')


def rd(t):
    s = open(os.path.join(L, f'p1_{t}.log')).read()
    return s, int(re.search(r'^exit (\d+)', s, re.M).group(1))


def g(s, pat):
    m = re.search(pat, s, re.M)
    return m.group(1) if m else '?'


rows = []


def row(check, tag, pat, bar, muts):
    s, rc = rd(tag)
    cells = [f"{check}", f"`{tag}`", g(s, pat), bar, f"{rc}"]
    ms = []
    for mt, mp in muts:
        s2, rc2 = rd(mt)
        ms.append(f"`{mt}`: {g(s2, mp)}, exit {rc2}")
    rows.append('| ' + ' | '.join(cells) + ' | ' + '; '.join(ms) + ' |')


row('B13', 'b13', r'^B13: .* = (\S+) \(bar', '<= 1e-13',
    [(f'b13_shift{k}', r'^B13: .* = (\S+) \(bar') for k in ('A', 'B', 'u', 'F2')])
row('B13r', 'b13', r'^B13r: .* = (\S+) \(bar', '<= 1e-12',
    [(f'b13_shift{k}', r'^B13r: .* = (\S+) \(bar') for k in ('psi', 'F2')])
for e, bar, muts in (('E1', '<= 1e-12', [('e_R120_q', r'max (\S+) \(bar 1e-12\)')]),
                     ('E2', '<= 1e-14', [('e_R120_thin', r'max (\S+) \(bar 1e-14\)')]),
                     ('E3', '<= 1e-10', [('e_R120_w', r'max (\S+) \(bar 1e-10\)')]),
                     ('E4', '<= 1e-13', [('e_R120_rho', r'\|diff\| = (\S+) \(bar 1e-13\)')])):
    pat = {'E1': r'max (\S+) \(bar 1e-12\)', 'E2': r'max (\S+) \(bar 1e-14\)', 'E3': r'max (\S+) \(bar 1e-10\)',
           'E4': r'\|diff\| = (\S+) \(bar 1e-13\)'}[e]
    for t in ('e_R120', 'e_R150'):
        s, rc = rd(t)
        line = [x for x in s.splitlines() if x.startswith(e + ':')][0]
        ms = []
        if t == 'e_R120':
            for mt, mp in muts:
                s2, rc2 = rd(mt)
                l2 = [x for x in s2.splitlines() if x.startswith(e + ':')][0]
                ms.append(f"`{mt}`: {g(l2, mp)}, exit {rc2}")
        rows.append(f"| {e} | `{t}` | {g(line, pat)} | {bar} | {rc} | {'; '.join(ms)} |")
s, rc = rd('e_R120')
s2, rc2 = rd('e_R120_w5')
rows.append(f"| E5 | `e_R120` | {g(s, r'E5: .*\|diff\| = (\S+) \(bar')} | <= 1e-10 | {rc} | `e_R120_w5`: "
            f"{g(s2, r'E5: .*\|diff\| = (\S+) \(bar')}, exit {rc2} |")
mm = [(m, r'dense (\S+) / Hermite') for m in ('mms_coarse', 'mms_nosrc', 'mms_hscale', 'mms_bcl', 'mms_qrel', 'mms_double')]
s, rc = rd('mms')
rows.append(f"| MMS | `mms` | nodes {g(s, r'nodes (\S+) \(bar')}, Hermite midpoints {g(s, r'Hermite mid (\S+) \(bar')} | <= 1e-14 | "
            f"{rc} | " + '; '.join(f"`{m}`: {g(rd(m)[0], p)}, exit {rd(m)[1]}" for m, p in mm) + ' |')
s, rc = rd('rhs')
rows.append(f"| R1 | `rhs` | {g(s, r'binary128 (\S+) \(bar')} | <= 1e-24 | {rc} | " +
            '; '.join(f"`{m}`: {g(rd(m)[0], r'binary128 (\S+) \(bar')}, exit {rd(m)[1]}" for m in ('rhs_q', 'rhs_w')) + ' |')
print('| id | log | value of record | bar | exit | mutations: value, exit |')
print('|---|---|---|---|---|---|')
print('\n'.join(rows))
print()
for t in ('info_old130', 'info_old150', 'info_old150_new150'):
    s, rc = rd(t)
    print(f"- `{t}` (exit {rc}): " + g(s, r'(B13: .*?)\(bar') + '; ' + g(s, r'(M: .*)'))
