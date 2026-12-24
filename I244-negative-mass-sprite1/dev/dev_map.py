import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
g=em.Geom(0.5,-6,255); h=g.h; par=ev.params(g.mem)
J=260; N=J+250
Sp,Sm=g.rays(N)
U=g.member_nodes(np.arange(-g.m,N+1)*h/math.sqrt(2))
for j,old,new,ib in em.sweep(g,par,Sp,Sm,N):
    if j+1 in (150,200,220,240,250):
        i=np.arange(ib,N+1); e=np.abs(new[:,ib:]-U[:,i-(j+1)+g.m])
        l=(i-(j+1))*h/math.sqrt(2)
        k=np.argsort(-e[0])[:3]
        print('row',j+1,'t_diag=%.2f'%((2*j+3)*h/math.sqrt(2)),'max err r',e[0].max(),'at l=',l[k],' err there',e[0][k],' err at diag',e[0][j+1-ib], 'err at l=0.5,1,2:',[e[0][np.argmin(abs(l-x))] for x in (-1,0.5,1,2)])
    if j+1>=250: break
