import sys, time, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=0.5; rb=-6; rc=-3; tchk=2.0
which=sys.argv[1]
orig=em.bc_node
for m in (100,200):
    g=em.Geom(c,rb,m,rho_c=rc); h=g.h
    J=int(tchk*math.sqrt(2)/(2*h))+2; N=J+2
    U=g.member_nodes(np.arange(-g.m,N+1)*h/math.sqrt(2))
    state={}
    def bc(gg,S,E,E2,E3,hh):
        out=orig(gg,S,E,E2,E3,hh)
        ex=state['ex']
        if which=='f': out[1]=ex[1]
        if which=='none': pass
        return out
    em.bc_node=bc
    par=ev.params(g.mem); Sp,Sm=g.rays(N)
    err=np.zeros(3)
    gen=em.sweep(g,par,Sp,Sm,N)
    # need exact node at boundary for row j+1: set before sweep step -> use closure over a counter
    jj=[0]
    def bc2(gg,S,E,E2,E3,hh):
        j1=jj[0]+1; ib=j1-gg.m
        state['ex']=U[:,0]
        return bc(gg,S,E,E2,E3,hh)
    em.bc_node=bc2
    for j,old,new,ib in gen:
        jj[0]=j+1
        i=np.arange(ib,N+1); d=np.abs(new[:,ib:]-U[:,i-(j+1)+g.m]).max(axis=1); err=np.maximum(err,d)
        if j+1>=J: break
    print(which,m,h,err,flush=True)
