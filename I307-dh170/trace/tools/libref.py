import sys,collections,statistics as S,struct
def load(fn):
    rows=collections.defaultdict(list)
    for ln in open(fn):
        if ln.startswith('LOC'):
            d=dict(t.split('=') for t in ln.split()[1:]); rows[int(d['step'])].append(d)
    return rows
def ref(name):
    rows=load(f'out/{name}.err'); steps=sorted(rows)
    def sc(d): return float(d['rho'])*float(d['l'])
    anyp=[s for s in steps if any(d['kind']=='Pair' for d in rows[s])]
    allp=[s for s in steps if len(rows[s])>=3 and all(d['kind']=='Pair' for d in rows[s][:3])]
    use=allp if allp else anyp
    ims=[float(d['im'])*sc(d) for s in use for d in rows[s] if d['kind']=='Pair']
    xs=[float(d['x'])+float(d['re'])*sc(d) for s in use for d in rows[s] if d['kind']=='Pair']
    al=[float(d['alpha']) for s in use[-20:] for d in rows[s] if d['f']=='0' and d['kind']=='Pair']
    return dict(first_any=anyp[0],first_all=allp[0] if allp else None,n_all=len(allp),n_any=len(anyp),im_med=S.median(ims),im_min=min(ims),im_max=max(ims),
                xs_med=S.median(xs),xs_spread=max(xs)-min(xs),alpha0=S.median(al),x_first=float(rows[anyp[0]][0]['x']),rule='all3' if allp else 'any')
if __name__=='__main__':
    for n in sys.argv[1:]:
        r=ref(n); print(n,{k:(f'{v:.6e}' if isinstance(v,float) else v) for k,v in r.items()})
