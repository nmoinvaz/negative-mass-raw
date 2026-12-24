import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em
for m in (128,256,512,1024):
    g=em.Geom(0.5,-6,m); h=g.h
    SQ2=math.sqrt(2)
    def node(i,j): return g.member_nodes(np.array([g.lb+(i-j)*h/SQ2]))[:,0]
    j=20; ib=j+1
    S=node(ib-1,j);E=node(ib,j);E2=node(ib,j-1);E3=node(ib+1,j-1);N=node(ib,j+1)
    # exact G at S: from exact derivative
    rho,A,f=__import__('evolve').tortoise_rho(g.mem,1.0,np.array([g.lb]))
    Gex=-math.sqrt(2)*float(g.mem.Ap(rho[0]))*(-1)  # f_l = -A'(rho) ; G = sqrt2 f_l
    Gex=math.sqrt(2)*(-float(g.mem.Ap(rho[0])))
    out,GN=em.bc_node(g,S,E,E2,E3,Gex,h)
    print(m,'h=%.5f'%h,'diff',out-N,'GN',GN,'Gex',Gex)
