"""
#532: offset of every located l = 3 zero from #6's, against L.  Reads logs/real, writes graph_offsets.csv (every
plotted number, one row per log) and graph_offsets.svg (log-y scatter).  Run from the I532-rpi5 folder:
    python3 scripts/graph_offsets.py
Filled marker = Newton converged (binary128, last step < 1e-15); ring = not converged (the offset is of a wandering
iterate, not of a zero).  The 1e-6 line is the declared gate.
"""
import glob, math, os, re, html

RAW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGS = os.path.join(RAW, 'logs', 'real')
KIND = {'P0': 'P0 reading', 'P1': 'P1 gate cell', 'P1c': 'P1c continuation', 'P2': 'P2 replicate'}
rows = []
for f in sorted(glob.glob(os.path.join(LOGS, '*.log'))):
    tag = os.path.basename(f)[:-4]
    m = re.match(r'(P0|P1c|P1|P2)(?:_[A-Za-z0-9]+)?_(3a|3b)_L(\d+)_N(\d+)$', tag)
    if not m or '_mut_' in tag:
        continue
    t = open(f).read()
    q = re.search(r'^QNEWTON .*converged=(yes|no) its=(\d+) s = (\S+) ([+-]\S+)i .*dist_ref=(\S+)', t, re.M)
    if not q:
        continue
    kind, z, L, N = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
    rows.append(dict(tag=tag, kind=kind, zero=z, L=L, N=N, conv=q.group(1) == 'yes', its=int(q.group(2)),
                     re=float(q.group(3)), im=float(q.group(4)), off=float(q.group(5))))
with open(os.path.join(RAW, 'graph_offsets.csv'), 'w') as g:
    g.write('tag,kind,zero,L,N,converged,its,re_s,im_s,offset_from_6\n')
    for r in rows:
        g.write(f"{r['tag']},{KIND[r['kind']]},{r['zero']},{r['L']},{r['N']},{int(r['conv'])},{r['its']},{r['re']:.12e},{r['im']:.15f},{r['off']:.4e}\n")

W, H = 760, 460
ml, mr, mt, mb = 74, 24, 70, 56
Lmin, Lmax = 56, 94
ymin, ymax = 1e-7, 2e-2
X = lambda L: ml + (L - Lmin) / (Lmax - Lmin) * (W - ml - mr)
Y = lambda v: mt + (math.log10(ymax) - math.log10(v)) / (math.log10(ymax) - math.log10(ymin)) * (H - mt - mb)
COL = {'3a': '#257de0', '3b': '#f47230'}
INK, INK2, GRID, SURF = '#191919', '#666666', '#e6e6e6', '#ffffff'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
     f'aria-label="Offset of the located l = 3 zeros from #6\'s, against L" font-family="Helvetica, Arial, sans-serif">',
     f'<rect width="{W}" height="{H}" fill="{SURF}"/>',
     f'<text x="{ml}" y="26" font-size="16" font-weight="600" fill="{INK}">Offset of each located l = 3 zero from #6\'s</text>',
     f'<text x="{ml}" y="45" font-size="12" fill="{INK2}">mini star, R130 background, binary128 Newton; filled = converged, ring = '
     f'not converged; N = 9L + 1 unless a replicate</text>']
for e in range(-7, -1):
    y = Y(10.0 ** e)
    o.append(f'<line x1="{ml}" x2="{W - mr}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
    o.append(f'<text x="{ml - 8}" y="{y + 4:.1f}" font-size="11" text-anchor="end" fill="{INK2}">1e{e}</text>')
for L in (60, 70, 80, 90):
    o.append(f'<text x="{X(L):.1f}" y="{H - mb + 20}" font-size="11" text-anchor="middle" fill="{INK2}">{L}</text>')
o.append(f'<text x="{(ml + W - mr) / 2:.1f}" y="{H - 12}" font-size="12" text-anchor="middle" fill="{INK2}">box half-width L</text>')
o.append(f'<text transform="translate(16 {(mt + H - mb) / 2:.1f}) rotate(-90)" font-size="12" text-anchor="middle" '
         f'fill="{INK2}">|s - s(#6)|</text>')
yg = Y(1e-6)
o.append(f'<line x1="{ml}" x2="{W - mr}" y1="{yg:.1f}" y2="{yg:.1f}" stroke="{INK2}" stroke-width="1.5"/>')
o.append(f'<text x="{W - mr - 4}" y="{yg - 6:.1f}" font-size="11" text-anchor="end" fill="{INK}">declared gate 1e-6</text>')
seen = {}
for r in sorted(rows, key=lambda r: (r['zero'], r['L'], r['tag'])):
    k = (r['zero'], r['L'])
    i = seen.get(k, 0)
    seen[k] = i + 1
    x = X(r['L'] + (-1.4 if r['zero'] == '3a' else 1.4) + (0.55 * i if r['zero'] == '3a' else 0.55 * i))
    y = Y(max(r['off'], ymin * 1.01))
    tip = (f"{r['tag']}: {KIND[r['kind']]}, s_{r['zero']} L {r['L']} N {r['N']}, "
           f"{'converged' if r['conv'] else 'NOT converged'} in {r['its']} its, offset {r['off']:.3e}")
    c = COL[r['zero']]
    if r['conv']:
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{c}" stroke="{SURF}" stroke-width="2"><title>{html.escape(tip)}</title></circle>')
    else:
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{SURF}" stroke="{c}" stroke-width="2"><title>{html.escape(tip)}</title></circle>')
lx = ml
for z, name in (('3a', 's_3a (#6: 0.133217i)'), ('3b', 's_3b (#6: 0.138146i)')):
    o.append(f'<circle cx="{lx + 5}" cy="{58}" r="5" fill="{COL[z]}"/>')
    o.append(f'<text x="{lx + 16}" y="62" font-size="12" fill="{INK}">{name}</text>')
    lx += 200
o.append('</svg>')
open(os.path.join(RAW, 'graph_offsets.svg'), 'w').write('\n'.join(o) + '\n')
print(f'{len(rows)} rows -> graph_offsets.csv, graph_offsets.svg')
