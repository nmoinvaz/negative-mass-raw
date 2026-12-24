import sys,statistics as S
from libref import load
for name in sys.argv[1:]:
    rows=load(f'out/{name}.err'); steps=sorted(rows)
    sc=lambda d: float(d['rho'])*float(d['l'])
    sel=[s for s in steps if len(rows[s])>=3 and all(d['kind']=='Pair' for d in rows[s][:3]) and 2.45<=float(rows[s][0]['alpha'])<=2.55]
    if sel:
        ims=[float(d['im'])*sc(d) for s in sel for d in rows[s][:3]]
        xs=[float(rows[s][0]['x'])+float(rows[s][0]['re'])*sc(rows[s][0]) for s in sel]
        print(f"{name:14s} n={len(sel):3d} steps {sel[0]}..{sel[-1]} Im med {S.median(ims):.4e} [{min(ims):.3e},{max(ims):.3e}] x* med {S.median(xs):.14f} spread {max(xs)-min(xs):.2e}")
    else:
        anyp=[s for s in steps if any(d['kind']=='Pair' for d in rows[s])][-10:]
        ims=[float(d['im'])*sc(d) for s in anyp for d in rows[s] if d['kind']=='Pair']
        print(f"{name:14s} none; last 10 pair-steps {anyp[0]}..{anyp[-1]} Im med {S.median(ims):.4e} [{min(ims):.3e},{max(ims):.3e}]")
