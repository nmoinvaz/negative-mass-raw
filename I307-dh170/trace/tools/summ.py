import sys,collections,statistics as S
def load(fn):
    rows=collections.defaultdict(list)
    for ln in open(fn):
        if not ln.startswith('LOC'): continue
        d=dict(t.split('=') for t in ln.split()[1:]); rows[int(d['step'])].append(d)
    return rows
for name in sys.argv[1:]:
    rows=load(f'out/{name}.err'); steps=sorted(rows)
    print("==",name,"gated steps",len(steps),"first",steps[0],"last",steps[-1])
    # per step: kinds string
    def kinds(st): return ''.join(sorted(d['kind'][0] for d in rows[st]))
    pairsteps=[st for st in steps if any(d['kind']=='Pair' for d in rows[st])]
    print(" steps with a Pair field:",len(pairsteps), "first",pairsteps[:1],"last",pairsteps[-1:] )
    allpair=[st for st in steps if all(d['kind']=='Pair' for d in rows[st]) and len(rows[st])==3]
    print(" steps with all 3 fields Pair:",len(allpair),"first",allpair[:1])
    for st in (steps[:2]+pairsteps[:1]+allpair[:1]+steps[-3:]):
        out=[]
        for d in rows[st]:
            sc=float(d['rho'])*float(d['l'])
            out.append(f"f{d['f']}:{d['kind'][0]}:{float(d['re'])*sc:+.2e}/{float(d['im'])*sc:.2e}/a{float(d['alpha']):+.2f}")
        print(f"  step {st} x={float(rows[st][0]['x']):.16g}  "+'  '.join(out))
    last10=steps[-10:]
    ims=[float(d['im'])*float(d['rho'])*float(d['l']) for st in last10 for d in rows[st] if d['kind']=='Pair']
    if ims: print(" last-10 gated steps: Pair fields",len(ims),"median Im s (x) %.4e min %.3e max %.3e"%(S.median(ims),min(ims),max(ims)))
