import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe'); sys.path.insert(0,'/home/sprite/w244/notes/wormhole_evolution')
import evolve as ev, evolve_potential as ep
c=0.5; h=float(sys.argv[1]); X=float(sys.argv[2])
mem=ep.Member(c); N=int(round(X/h))
d=ev.member_rays(mem,1.0,N,h); par=ev.params(mem)
G,dead=ev.run_grid(d,par,rcut=0.05,fcut=1e300)
SQ2=math.sqrt(2)
ks=np.arange(-N,N+1)
rho,A,f=ev.tortoise_rho(mem,1.0,ks*h/SQ2)
U=np.array([mem.R(rho),f,mem.phi(rho)])
I,J=np.meshgrid(np.arange(N+1),np.arange(N+1),indexing='ij')
E=np.abs(G-U[:,(I-J)+N])      # (3,N+1,N+1)
t=(I+J)*h/SQ2; l=(I-J)*h/SQ2
for thr in (1e-5,1e-4,1e-3,1e-2):
    m=E[1]>thr
    if m.any():
        k=np.argmin(np.where(m,t,1e9)); i,j=np.unravel_index(k,t.shape)
        print(f'f err > {thr}: first at t={t[i,j]:.3f} l={l[i,j]:.3f} rho={rho[(i-j)+N]:.2f}')
for T in (1.0,2.0,2.5,3.0,3.3):
    sel=np.abs(t-T)<h/SQ2
    ee=E[1][sel]; ll=l[sel]
    k=np.argsort(-ee)[:1]
    print(f't={T}: max f err {ee.max():.2e} at l={ll[k]}; err at l=0: {ee[np.argmin(abs(ll))]:.2e}; l=-1: {ee[np.argmin(abs(ll+1))]:.2e}; l=-1.5: {ee[np.argmin(abs(ll+1.5))]:.2e}')
