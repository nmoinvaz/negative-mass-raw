import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=float(sys.argv[1]); rb=float(sys.argv[2]); m=int(sys.argv[3]); Wc=float(sys.argv[4]); jrow=int(sys.argv[5])
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem)
N=jrow+int(3.5*math.sqrt(2)/h)+5
ray=g.ray(N)
for j,old,new,ib in em.sweep(g,par,ray,N):
    if j+1==jrow: break
i=np.arange(ib,N+1); l=g.lb+(i-(j+1))*h/math.sqrt(2)
rho,A,f=ev.tortoise_rho(g.mem,1.0,l)
R=g.mem.R(rho); P=g.mem.phi(rho)
Q=rho*R/math.sqrt(2)
Y=(new[0,ib:]-R)-Q*(new[2,ib:]-P)
t=(i+(j+1))*h/math.sqrt(2)
Yh=Y*np.exp(-Wc*t)
print('t range',t[0],t[-1],'Y(i=ib)',Y[0])
sel=np.argsort(abs(l-np.array([[-1.7],[-1.5],[-1.2],[-0.9],[-0.5],[0.0],[0.5],[1.0]])),axis=1)[:,0]
for k in sel: print('l=%.3f rho=%.3f Yhat=%.4e'%(l[k],rho[k],Yh[k]/Yh[np.argmin(abs(l))]))
# log-derivative near the wall: dYhat/drho / Yhat over last cells
k0=3; k1=60
dY=(Yh[k1]-Yh[k0])/(rho[k1]-rho[k0]); print('Yhat_rho/Yhat near wall (rho %.2f..%.2f): %.4e   (Neumann expects ~0)'%(rho[k0],rho[k1],dY/Yh[k0]))
np.save('shape_c%.2f.npy'%c,np.array([l,rho,Yh]))
