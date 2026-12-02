"""
#501: graph of the controls and of the agreement of the zero, from logs/t10/*.log (standard library only).
Panel A: shift of the zero under each solver mutation against the bar of 1e-7 (T10 at L = 60, N = 541; alpha_0 = 1.10 at
L = 50, N = 451; kappa also at L = 40).  Panel B: difference of every grid, extra and start run from its base run.
Run from the raw folder:  python3 scripts/graph_I501.py [logs/t10] > graph_I501_table.txt   writes graph_I501.svg
"""
import glob, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data_graphs as dg

D = sys.argv[1] if len(sys.argv) > 1 else 'logs/t10'
pat = re.compile(r'RESULT .*?s = (\S+) ([+-]\S+)i constraint residual (\S+)')
itpat = re.compile(r'  it \d+: .*\|ds\| = (\S+)')


def read(tag):
    path = os.path.join(D, tag + '.log')
    if not os.path.exists(path):
        return None
    ds, out = None, None
    for line in open(path):
        m = itpat.search(line)
        if m:
            ds = float(m.group(1))
        m = pat.search(line)
        if m:
            out = complex(float(m.group(1)), float(m.group(2)))
    return out, ds


def delta(tag, base):
    r, b = read(tag), read(base)
    if r is None or b is None or r[0] is None or b[0] is None:
        return None
    return abs(r[0] - b[0]), (r[1] is not None and r[1] < 1e-9)


FLOOR = 1e-16


def decade(step):
    # label only exact powers of ten, every `step` decades; the 1-2-5 gridlines stay
    def f(v):
        import math
        k = round(math.log10(v))
        return f'1e{k}' if abs(v / 10 ** k - 1) < 1e-9 and k % step == 0 else ''
    return f
# panel A: (label, T10 tag, T10 base, 1.10 tag, 1.10 base)
A = [('qsign', 'T1_qsign', 'G_L60_N541', 'U1_qsign', 'H_L50_N451'),
     ('omega', 'T1_omega', 'G_L60_N541', 'U1_omega', 'H_L50_N451'),
     ('ell', 'T1_ell', 'G_L60_N541', 'U1_ell', 'H_L50_N451'),
     ('moncrief', 'T1_moncrief', 'G_L60_N541', 'U1_moncrief', 'H_L50_N451'),
     ('lead (rfar 100)', 'T1_lead_rfar100', 'T1_base_rfar100', None, None),
     ('kappa L = 60', 'T1_kappa', 'G_L60_N541', None, None),
     ('kappa L = 40', 'T1b_kappa_L40', 'T1b_base_L40', None, None)]
# panel B groups: (label, star index, base, tags)
GB = [('grid', 0, 'G_L60_N541', ['G_L50_N451', 'G_L50_N601', 'G_L60_N721', 'G_L70_N631', 'G_L70_N841']),
      ('rfar, drop', 0, 'G_L60_N541', ['X_L60_N541_rfar1000', 'X_L60_N541_rfar4000', 'X_L60_N541_drop350']),
      ('box starts', 0, 'G_L60_N541', [f'X_L60_N541_start_{c}' for c in ('c1', 'c2', 'c3', 'c4', 'ctr')]),
      ('grid', 1, 'H_L50_N451', ['H_L40_N361', 'H_L40_N481', 'H_L50_N601', 'H_L60_N541', 'H_L60_N721']),
      ('rfar, drop', 1, 'H_L50_N451', ['HX_L50_N451_rfar1000', 'HX_L50_N451_rfar4000', 'HX_L50_N451_drop350']),
      ('box starts', 1, 'H_L50_N451', [f'HX_L50_N451_start_{c}' for c in ('c1', 'c2', 'c3', 'c4', 'ctr')])]
STAR = ['alpha_0 = 1.30', 'alpha_0 = 1.10']
COL = [dg.SERIES[0], dg.SERIES[1]]
SHP = ['circle', 'square']

svg = dg.Svg(860)
rows = []
# ---- panel A
y0 = dg.caption(svg, 16, 24, 'Solver mutations move the zero far past the bar, except kappa at L = 60',
                'shift of s (absolute, log) from the unmutated run; a mutation fires at 1e-7 or more')
px, py, pw, ph = 96, y0 + 8, 640, 220
xm, ym = dg.axes(svg, px, py, pw, ph, (0, len(A)), (FLOOR, 1.0, 'log'), 'mutated ingredient', '|shift of s| (absolute)',
                 xfmt=lambda v: '', yfmt=decade(2))
for i, a in enumerate(A):
    svg.text(xm(i + 0.5), py + ph + 15, a[0], size=11, anchor='middle')
bar = ym(1e-7)
svg.add(f'<line x1="{px}" y1="{bar:.1f}" x2="{px + pw}" y2="{bar:.1f}" stroke="{dg.INK}" stroke-width="1.5" stroke-dasharray="6 4"/>')
svg.text(px + pw - 4, bar - 5, 'bar 1e-7', size=11, fill=dg.INK, anchor='end')
pts = {0: {}, 1: {}}
vals = {}
for i, (lab, t10, b10, h, bh) in enumerate(A):
    for star, (tag, base) in enumerate(((t10, b10), (h, bh))):
        if tag is None:
            continue
        d = delta(tag, base)
        if d is None:
            continue
        v = max(d[0], FLOOR)
        vals[(star, lab)] = d
        pts[star][i] = (xm(i + 0.5), ym(v))
        rows.append((f'A {STAR[star]}', lab, d[0], 'converged' if d[1] else 'no root'))
pts = dg.dodge_markers(pts, step=14)
for star in (0, 1):
    for i, (x, y) in pts[star].items():
        lab = A[i][0]
        dv = vals[(star, lab)]
        dg.marker(svg, SHP[star], x, y, COL[star], f'{STAR[star]}, {lab}: |ds| = {dv[0]:.3g}' + ('' if dv[1] else ' (no converged root)'))
dg.better_hint(svg, px, py, pw, ph, 'right', label='fires harder')
dg.legend(svg, px + pw, py - 8, [(STAR[0], COL[0]), (STAR[1], COL[1])])
ka = pts[0].get(5)
if ka:
    dg.callout(svg, ka[0], ka[1], 'not seen (phi(60) = 8.8e-13)', dx=-30, dy=-40)

# ---- panel B
y1 = py + ph + 70
yb = dg.caption(svg, 16, y1, 'The zero reproduces across resolution, outer radius, start and Newton tolerance',
                'difference of each run from its base run (L = 60, N = 541 at 1.30; L = 50, N = 451 at 1.10); 1e-16 floor = equal')
bx, by, bw, bh = 96, yb + 8, 640, 200
xm2, ym2 = dg.axes(svg, bx, by, bw, bh, (0, len(GB)), (FLOOR, 1e-4, 'log'), 'run group, alpha_0', '|s - s_base| (absolute)',
                   xfmt=lambda v: '', yfmt=decade(2))
for g, (lab, star, base, tags) in enumerate(GB):
    svg.text(xm2(g + 0.5), by + bh + 15, f"{lab}, {STAR[star].split('= ')[1]}", size=11, anchor='middle')
for v, name in ((1e-6, 'A3 bar 1e-6 (Im s spread)'), (1e-7, 'A5, A7 bar 1e-7')):
    yy = ym2(v)
    svg.add(f'<line x1="{bx}" y1="{yy:.1f}" x2="{bx + bw}" y2="{yy:.1f}" stroke="{dg.INK}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    svg.text(bx + bw - 4, yy - 5, name, size=11, fill=dg.INK, anchor='end')
for g, (lab, star, base, tags) in enumerate(GB):
    n = len(tags)
    for k, tag in enumerate(tags):
        d = delta(tag, base)
        if d is None:
            continue
        x = xm2(g + 0.5) + (k - (n - 1) / 2) * 13
        dg.marker(svg, SHP[star], x, ym2(max(d[0], FLOOR)), COL[star], f'{tag}: |ds| = {d[0]:.3g}' + ('' if d[1] else ' (no converged root)'))
        rows.append((f'B {STAR[star]} {lab}', tag, d[0], 'converged' if d[1] else 'no root'))
dg.better_hint(svg, bx, by, bw, bh, 'right', label='closer', reverse=True)

# ---- panel C: float32 linearity check (T2b), ratio of the float32 shift to the projected shift
NOISE = os.path.join(os.path.dirname(os.path.normpath(D)), 'noise')
lin = re.compile(r'LINEARITY: float32 shift actual (\S+), projected (\S+), ratio')
C = [('mini BS, L = 50', 'mini_L50_N441', 0), ('T10 1.30, L = 60', 'T10_L60_N541', 0), ('1.10, L = 50', 'H_L50_N451', 1),
     ('mini BS, noise x 1e6 (mutated)', 'mini_L50_N441_epsscale', 2)]
y2 = by + bh + 70
yc = dg.caption(svg, 16, y2, 'The float32 linearity check passes at the mini BS and 1.30 and fails at 1.10',
                'float32 shift divided by the projected shift (log); the bar is 0.1 to 10, the mutated run must leave it')
cx, cy0, cw, ch = 96, yc + 8, 640, 170
xm3, ym3 = dg.axes(svg, cx, cy0, cw, ch, (0, len(C)), (1e-4, 1e2, 'log'), 'noise test run', 'float32 / projected shift',
                   xfmt=lambda v: '', yfmt=decade(1))
for v, name in ((0.1, 'bar 0.1'), (10, 'bar 10')):
    yy = ym3(v)
    svg.add(f'<line x1="{cx}" y1="{yy:.1f}" x2="{cx + cw}" y2="{yy:.1f}" stroke="{dg.INK}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    svg.text(cx + cw - 4, yy - 5, name, size=11, fill=dg.INK, anchor='end')
for g, (lab, tag, col) in enumerate(C):
    svg.text(xm3(g + 0.5), cy0 + ch + 15, lab, size=11, anchor='middle')
    path = os.path.join(NOISE, tag + '.log')
    m = None
    if os.path.exists(path):
        for line in open(path):
            m = lin.search(line) or m
    if m is None:
        continue
    act, proj = float(m.group(1)), float(m.group(2))
    ratio = max(act / proj, 1e-4)
    shp = ['circle', 'square', 'diamond'][col]
    clr = [dg.SERIES[0], dg.SERIES[1], dg.SERIES[-1]][col]
    dg.marker(svg, shp, xm3(g + 0.5), ym3(ratio), clr, f'{lab}: ratio {act / proj:.3g} (actual {act:.3g}, projected {proj:.3g})')
    rows.append(('C float32 linearity', lab, act / proj, 'in 0.1-10' if 0.1 <= act / proj <= 10 else 'OUT'))
    if g == 2:
        dg.callout(svg, xm3(g + 0.5), ym3(ratio), 'below the bar: not trusted', dx=-40, dy=34)
dg.better_hint(svg, cx, cy0, cw, ch, 'right', label='ratio 1 = linear')
by, bh = cy0, ch
height = dg.footnote(svg, ['indep_polar501.py 37ccfaa (nmoinvaz/negative-mass, wip/i501-indep-polar)', 'logs/t10/*.log'],
                     dg.host_specs(),
                     ['differences below 1e-16 are drawn at 1e-16; markers of runs without a converged root are the last Newton iterate',
                      'float64 only; kappa at L = 60 is not seen (shift 1e-14)'],
                     by + bh + 36, 'https://github.com/nmoinvaz/negative-mass-raw')
open('graph_I501.svg', 'w').write(svg.finish(height))
print(f"{'panel / group':36s} {'run':28s} {'|ds|':>10s}  status")
for r in rows:
    print(f"{r[0]:36s} {r[1]:28s} {r[2]:10.3e}  {r[3]}")
