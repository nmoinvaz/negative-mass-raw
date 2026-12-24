import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em
for m in (256,512,1024):
    g=em.Geom(0.5,-6,m); h=g.h; SQ2=math.sqrt(2)
    def node(i,j): return g.member_nodes(np.array([g.lb+(i-j)*h/SQ2]))[:,0]
    j=20; ib=j+1
    S=node(ib-1,j);E=node(ib,j);E2=node(ib,j-1);E3=node(ib+1,j-1);N=node(ib,j+1)
    out,_=em.bc_node(g,S,E,E2,E3,0.0,h)
    print(m,'h=%.5f'%h,'diff',out-N, 'rN',out[0],'E',E[0],'E2',E2[0],'N',N[0])
