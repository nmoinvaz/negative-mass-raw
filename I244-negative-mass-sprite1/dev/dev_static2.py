import sys, time, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=float(sys.argv[1]); rb=float(sys.argv[2]); rc=float(sys.argv[3]); tchk=float(sys.argv[4]); m0=int(sys.argv[5]); nk=int(sys.argv[6])
res=[]
for k in range(nk):
    m=m0*2**k
    g=em.Geom(c,rb,m,rho_c=rc); h=g.h
    J=int(tchk*math.sqrt(2)/(2*h))+2; N=J+2
    t0=time.time()
    par=ev.params(g.mem); Sp,Sm=g.rays(N)
    U=g.member_nodes(np.arange(-g.m,N+1)*h/math.sqrt(2))
    errs=[]; nxt=0.5
    err=np.zeros(3)
    for j,old,new,ib in em.sweep(g,par,Sp,Sm,N):
        t=(2*j+2)*h/math.sqrt(2)
        i=np.arange(ib,N+1); d=np.abs(new[:,ib:]-U[:,i-(j+1)+g.m]).max(axis=1); err=np.maximum(err,d)
        if t>=nxt:
            errs.append((t,d)); nxt+=0.5
        if j+1>=J: break
    print(f'm={m} h={h:.5f} lb={g.lb:.4f} t_bc={2*abs(g.lb):.3f} maxerr={err} {time.time()-t0:.1f}s',flush=True)
    for t,d in errs: print('   t=%.2f err_row=%s'%(t,d))
    res.append(err)
for k in range(nk-1): print('ratio',res[k]/res[k+1])
