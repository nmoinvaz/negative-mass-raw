import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
bcf=sys.argv[1]; th=float(sys.argv[2]); c=float(sys.argv[3]); rb=float(sys.argv[4]); m=int(sys.argv[5]); T=float(sys.argv[6])
em.BC_F=bcf; em.THETA=th
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem); j0=int(T/(math.sqrt(2)*h)); N=j0+m+10
ray=g.ray(N); U=g.member_nodes(g.lnode(np.arange(N+1)))
rows={}
for j,old,new,ib in em.sweep(g,par,ray,N):
    rows[j+1]=new.copy(); rows.pop(j-2,None)
    if j+1==j0+1: break
def Cmm(u0,u1,u2):
    rm=(u2[0]-u0[0])/(2*h); rmm=(u2[0]-2*u1[0]+u0[0])/h**2; fm=(u2[1]-u0[1])/(2*h); pm=(u2[2]-u0[2])/(2*h)
    return rmm+fm*rm-0.5*u1[0]*pm**2
ks=[2,5,20,60,150,m//2,m,m+300]
print(bcf,th,'c',c,'T',T,'h=%.4f'%h)
for k in ks:
    i=j0+k
    if i+0>N: continue
    num=Cmm(rows[j0-1][:,i],rows[j0][:,i],rows[j0+1][:,i]); ex=Cmm(U[:,i-(j0-1)],U[:,i-j0],U[:,i-(j0+1)])
    l=g.lb+k*h/math.sqrt(2); r=rows[j0][0,i]
    print('  k=%4d l=%+.3f  r=%.3f  dC=%+.3e  r*dC=%+.3e'%(k,l,r,num-ex,r*(num-ex)))
