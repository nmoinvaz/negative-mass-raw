import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=float(sys.argv[1]); rb=float(sys.argv[2]); m=int(sys.argv[3]); Tend=float(sys.argv[4])
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem)
J=int(Tend/(math.sqrt(2)*h)); N=J+m+int(3.0*math.sqrt(2)/h)
ray=g.ray(N); rows={0:ray.copy()}
for j,old,new,ib in em.sweep(g,par,ray,N):
    rows[j+1]=new.copy()
    if j+1>=2*J: break
SQ2=math.sqrt(2)
def slice_Y(t,ls):
    out=[]
    for l in ls:
        # node with i-j = k, i+j = s: l = lb + k h/SQ2, t = s h/SQ2
        k=int(round((l-g.lb)*SQ2/h)); s=int(round(t*SQ2/h))
        if (s-k)%2: s+=1
        i=(s+k)//2; j=(s-k)//2
        if j<0 or j not in rows or i>N or i<j: out.append(np.nan); continue
        lnode=g.lb+(i-j)*h/SQ2
        rho,A,f=ev.tortoise_rho(g.mem,1.0,np.array([lnode]))
        R=g.mem.R(rho[0]);P=g.mem.phi(rho[0]);Q=rho[0]*R/SQ2
        u=rows[j][:,i]
        out.append((u[0]-R)-Q*(u[2]-P))
    return np.array(out)
ls=np.array([-1.7,-1.5,-1.2,-0.9,-0.5,-0.2,0.0,0.3,0.6,1.0,1.5]) if len(sys.argv)<6 else np.array([float(x) for x in sys.argv[5].split(",")])
t1,t2,t3=Tend-2.0,Tend-1.0,Tend
Y1,Y2,Y3=slice_Y(t1,ls),slice_Y(t2,ls),slice_Y(t3,ls)
print('l      ',ls)
print('rate12 ',np.round(np.log(np.abs(Y2/Y1)),3))
print('rate23 ',np.round(np.log(np.abs(Y3/Y2)),3))
print('Yslice3/Y(l=0)',np.round(Y3/Y3[np.argmin(abs(ls))],3))
