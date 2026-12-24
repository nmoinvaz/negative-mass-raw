"""Cells of the reproduced weak sweep (run_04_weak_sweep.log, seeds 1 to 100, both grids) that the issue's criterion
(at least 20 resolved, at most 5 % confidently wrong) judges, for the locator of #206. Run from this folder:
python3 analyze_repro.py > p05_repro_cells.txt"""
import re
grid = None
cells = {}
for line in open('../run_04_weak_sweep.log'):
    h = re.search(r'== (.*grid.*)$', line)
    if h:
        grid = h.group(1).strip()
        continue
    m = re.match(r'(W\d) m\s+(\S+) (\w+): unresolved\s+(\d+) right\s+(\d+) \(alpha covered\s+\d+\) wrong\s+(\d+) none\s+(\d+)', line)
    if m:
        s, mm, lane, u, r, w, n = m.groups()
        cells[(grid, s, lane, mm)] = (int(u), int(r), int(w), int(n))
for g in sorted({k[0] for k in cells}):
    cs = {k: v for k, v in cells.items() if k[0] == g}
    wrong = sum(v[2] for v in cs.values())
    right = sum(v[1] for v in cs.values())
    judged = {k: v for k, v in cs.items() if v[1] + v[2] >= 20}
    bad = {k: v for k, v in judged.items() if v[2] > 0.05 * (v[1] + v[2])}
    print('%s: %d cells, %d right, %d confidently wrong in %d cells; %d cells with 20 or more resolved; above 5 %%: %d' % (
        g, len(cs), right, wrong, sum(1 for v in cs.values() if v[2]), len(judged), len(bad)))
    for k, v in sorted(bad.items()):
        print('   ', k[1:], 'resolved %d wrong %d (%.1f %%)' % (v[1] + v[2], v[2], 100.0 * v[2] / (v[1] + v[2])))
    print('    cells with a wrong result:', sorted((k[1], k[2], k[3], v[1], v[2]) for k, v in cs.items() if v[2]))
