import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em
for rc,rb,m in ((1.0,-6,255),(-3.0,-6,100)):
    g=em.Geom(0.5,rb,m,rho_c=rc); h=g.h
    SQ2=math.sqrt(2)
    def node(i,j): return g.member_nodes(np.array([(i-j)*h/SQ2]))[:,0]
    j=m+40; ib=j+1-m
    S=node(ib-1,j);E=node(ib,j);E2=node(ib,j-1);E3=node(ib+1,j-1);N=node(ib,j+1);Ep=node(ib+1,j);Epp=node(ib+2,j-1)
    out=em.bc_node(g,S,E,E2,E3,Ep,Epp,h)
    print(rc,'exact',N,'bc',out,'diff',out-N)
