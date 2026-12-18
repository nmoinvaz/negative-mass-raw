import sys, time, json, numpy as np
sys.path.insert(0, '/home/nathan/Source/negative-mass-i45/notes/ghost_admixture')
import admix
def classify(p, B, **kw):
    t0=time.time(); res = admix.run(p, B, **kw)
    return res['status']>0, res, time.time()-t0
def bisect(B, lo, hi, tol, **kw):
    pts=[]
    while (hi-lo)/hi > tol:
        mid = 0.5*(lo+hi)
        c, res, w = classify(mid, B, **kw)
        pts.append((mid, c, res['stats'][0], res['stats'][2], res['t'], res['status'], w, res['peak']))
        print('pt', repr(mid), int(c), res['stats'][0], res['status'], round(w,1), flush=True)
        if c: hi=mid
        else: lo=mid
    return lo, hi, pts
if __name__=='__main__':
    B=float(sys.argv[1]); dx=float(sys.argv[2]); Lg=float(sys.argv[3]); tol=float(sys.argv[4]); dtm=float(sys.argv[5])
    kw=dict(dx=dx, Lg=Lg, disp_tmin=dtm)
    t0=time.time()
    lo,hi,pts=bisect(B, 0.1, 0.4, tol, **kw)
    ps=0.5*(lo+hi)
    print('p*', repr(ps), 'wall', round(time.time()-t0,1), 'evals', len(pts))
    for p,c,rho,pt2,t,st,w,pk in pts:
        d=abs(p-ps)/ps
        print(f'{d:.3e} {"C" if c else "s"} st{st} t={t:.3f} rho={rho:.4e} lc={(1/np.sqrt(rho) if rho>0 else 0):.4e} wall={w:.1f} peak={pk:.4f}')
