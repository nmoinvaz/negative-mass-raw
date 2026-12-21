"""Graph of the metric/Psihat norm ratios against l (#108). Reads ../run/rows.jsonl, writes rho_vs_l.svg, prints the table."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data_graphs import (SERIES, SHAPES, Svg, axes, better_hint, callout, caption, dodge_markers, footnote, host_specs,
                         legend, marker)

rows = [json.loads(s) for s in open(os.path.join(HERE, '..', 'run', 'rows.jsonl'))]
rows.sort(key=lambda r: r['l'])
ls = [r['l'] for r in rows]
val = lambda key: [float(r[key]) for r in rows]

W, X0, PW = 760, 78, 560
panels = [
    ('State at t = 0: metric against Psihat in L2(dx), same Sobolev index',
     'ratios settle: the local exponent of rho_U1 falls from +0.26 (l 2 to 3) to +0.0017 (l 32 to 40)',
     (0.0, 2.4), None, 'ratio ||metric|| / ||Psihat||',
     [('rho_U1 (K, H0, H2 state)', 'rho1'), ('rho_L, tau = inf', 'rhoLinf'), ('|H2|/|Psihat| = |H1~|/|Psihat|', 'nH2'), ('|K|/|Psihat|', 'nK')]),
    ('Data with the velocity of H1 (dt H1 = omega H1~), omega = (l-1)l(l+1)(l+2)/12',
     'polynomial growth: local exponent 32 to 40 is +3.05 (velocity at s-1) and +4.06 (velocity at s); proper-volume norm falls, -1.52',
     (0.03, 3e6), 'log', 'ratio ||metric data|| / ||Psihat||',
     [('rho_U2 (velocity at s-1)', 'rho2'), ('rho_U3 (velocity at s)', 'rho3'), ('rho_U4 (r^2 sqrt(f) dx)', 'rho4')]),
]

svg = Svg(W)
y = 22
PH = 190
print(f"{'l':>3} " + ' '.join(f'{k:>10}' for k in ('rho1', 'rhoLinf', 'nH2', 'nK', 'rho2', 'rho3', 'rho4')))
for r in rows:
    print(f"{r['l']:3d} " + ' '.join(f"{float(r[k]):10.4g}" for k in ('rho1', 'rhoLinf', 'nH2', 'nK', 'rho2', 'rho3', 'rho4')))
for title, sub, yr, ylog, ylabel, series in panels:
    top = caption(svg, 16, y, title, sub) + 22
    yaxis = yr + ((ylog,) if ylog else ())
    xmap, ymap = axes(svg, X0, top, PW, PH, (2, 40, 'log'), yaxis, 'multipole l (log scale)', ylabel,
                      xfmt=lambda v: f'{v:g}', yfmt=(lambda v: f'{v:g}'))
    pts = {i: {l: (xmap(l), ymap(v)) for l, v in zip(ls, val(key))} for i, (_, key) in enumerate(series)}
    pts = dodge_markers(pts, step=4.0, tol=2.5)
    for i, (name, key) in enumerate(series):
        color = SERIES[i]
        path = ' '.join(f'{xmap(l):.1f},{ymap(v):.1f}' for l, v in zip(ls, val(key)))
        svg.add(f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="1.5"/>')
        for l, v in zip(ls, val(key)):
            px, py = pts[i][l]
            marker(svg, SHAPES[i], px, py, color, f'{name}, l = {l}: {v:.6g}')
    legend(svg, X0 + PW, top - 26, [(n, SERIES[i]) for i, (n, _) in enumerate(series)][:2] if len(series) > 3 else
           [(n, SERIES[i]) for i, (n, _) in enumerate(series)])
    if len(series) > 3:
        legend(svg, X0 + PW, top - 10, [(n, SERIES[i + 2]) for i, (n, _) in enumerate(series[2:])])
    better_hint(svg, X0, top, PW, PH, 'right', label='smaller loss', reverse=True)
    y = top + PH + 52
    if ylog is None:
        callout(svg, xmap(40), ymap(float(rows[-1]['rho1'])), 'rho_U1(40)/rho_U1(12) = 1.006', dx=-60, dy=75)
    else:
        callout(svg, xmap(40), ymap(float(rows[-1]['rho3'])), 'l = 40: rho_U3 = 2.8e5', dx=-30, dy=-20)
h = footnote(svg, ['metric_transfer.py 661eb92, branch wip/i108-metric-transfer', 'rows: I108-rpi5/run/rows.jsonl, 50-digit mpmath, exact rational profiles'],
             'rpi5-ubuntu: ' + host_specs(), [], y - 20, repo_url='https://github.com/nmoinvaz/negative-mass')
out = os.path.join(HERE, 'rho_vs_l.svg')
open(out, 'w').write(svg.finish(h))
print('wrote', out)
