import numpy as np
W={1.30:.43283,1.2875:.43121,1.275:.42968,1.25:.42691}
def w(al):
    xs=sorted(W); return float(np.interp(al,xs,[W[x] for x in xs]))
def lag(pts,al):
    out=0j
    for i,(xi,si) in enumerate(pts):
        t=1.0
        for j,(xj,_) in enumerate(pts):
            if j!=i: t*=(al-xj)/(xi-xj)
        out+=t*si
    return out
def run(P,c,fit,end=1.25,h=0.0125):
    hist=[(1.325,P(1.325)),(1.3125,P(1.3125)),(1.30,P(1.30))]
    al=1.30; rows=[]
    while al>end+1e-9:
        al=round(al-h,4); g=lag(hist[-3:],al); prev=hist[-1][1]
        r1=min(6e-2,max(3e-3,abs(g-prev)))
        wr=c*(1-w(al)); gap=wr-g.imag
        r1u=r1
        if fit: r1=max(3e-3,min(r1,fit*gap))
        top=g.imag+0.995*r1
        rows.append((al,P(al),g,abs(g-P(al)),r1u,r1,wr,top<wr))
        if P(al).imag>wr: rows[-1]+=('truth outside guard',); break
        hist.append((al,P(al)))
    return rows
def mk(a1,a3,x0):
    return lambda al: complex(3e-5*(al-x0),0.06+a1*(1.30-al)+a3*(1.30-al)**3)
for a1,a3,c in [(3.2,600,0.45),(3.2,600,0.42),(3.2,800,0.42)]:
    P=mk(a1,a3,1.2813)
    print(a1,a3,c)
    for fit in (0,0.8):
        print(' fit',fit)
        for r in run(P,c,fit): print('  al %.4f Im p %.4f guess err %.2e r1_in %.4f r1 %.4f wring %.4f ringfits %s %s'%(r[0],r[1].imag,r[3],r[4],r[5],r[6],r[7],r[8:] ))
print('--- search')
import itertools
for a1,a3,c,x0 in itertools.product((2.4,2.8,3.2),(300,450,600),(0.40,0.42,0.44,0.46),(1.2813,)):
    P=mk(a1,a3,x0)
    u=run(P,c,0,end=1.25); f=run(P,c,0.8,end=1.25)
    if any(len(r)>8 for r in f): continue
    nact=sum(1 for r in f if r[5]<r[4]-1e-12)
    nlose=sum(1 for r in u if not r[7])
    ok=all(r[5]>=0.01 for r in f) and nact>=2 and nlose>=1 and all(r[1].imag<r[6]-0.01 for r in f)
    if ok: print(a1,a3,c,'active',nact,'unclamped ring outside',nlose,[(r[0],round(r[5],4),round(r[4],4)) for r in f])
print('--- search2')
for a1,a3,c,x0 in itertools.product((2.0,2.4,2.8,3.2),(0,150,300,450),(0.36,0.38,0.40,0.42,0.44,0.46,0.48),(1.2813,)):
    P=mk(a1,a3,x0)
    for end in (1.2625,1.25):
        u=run(P,c,0,end=end); f=run(P,c,0.8,end=end)
        if any(len(r)>8 for r in f): continue
        nact=sum(1 for r in f if r[5]<r[4]-1e-12)
        nlose=sum(1 for r in u if not r[7])
        ok=all(r[5]>=0.006 for r in f) and nact>=2 and nlose>=1 and all(r[1].imag<r[6]-0.006 for r in f)
        if ok: print(a1,a3,c,end,'active',nact,'unclamped outside',nlose,[(r[0],round(r[1].imag,3),round(r[5],4),round(r[4],4),round(r[6],3)) for r in f])
