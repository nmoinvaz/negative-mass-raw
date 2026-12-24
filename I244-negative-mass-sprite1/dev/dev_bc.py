import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em
g=em.Geom(0.5,-6,255); h=g.h
SQ2=math.sqrt(2)
def node(i,j): return g.member_nodes(np.array([(i-j)*h/SQ2]))[:,0]
j=300; ib=j+1-255
S=node(ib-1,j);E=node(ib,j);E2=node(ib,j-1);E3=node(ib+1,j-1);N=node(ib,j+1)
out=em.bc_node(g,S,E,E2,E3,h)
print('exact',N,'bc',out,'diff',out-N)
# pieces
Phi=lambda u: em.Phit(u,g)
print('Phi exact nodes',Phi(S),Phi(E),Phi(E3),Phi(N))
PN=(9*Phi(E)-Phi(E3))/4-Phi(S); print('PN',PN,'expect',Phi(N))
# derivatives
rmN=(3*N[0]-4*E[0]+E2[0])/(2*h); rmE=(N[0]-E2[0])/(2*h)
l=(ib-(j+1))*h/SQ2
import evolve as ev
rho,A,f=ev.tortoise_rho(g.mem,1.0,np.array([l]))
rl=g.mem.R(rho)*0+ (rho/np.sqrt(rho**2+1))*A
print('r_- exact',-rl[0]/SQ2,'rmN',rmN,'rmE(at E)',rmE)
