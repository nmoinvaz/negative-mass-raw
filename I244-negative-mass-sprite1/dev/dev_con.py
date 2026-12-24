import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=0.5; rb=-6; m=int(sys.argv[1]); jrows=[int(x) for x in sys.argv[2:]]
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem)
N=max(jrows)+m+10
ray=g.ray(N); U=g.member_nodes(g.lnode(np.arange(N+1)))
def Cpp(row,lo):
    r,f,p=row[0],row[1],row[2]
    rp=(r[2:]-r[:-2])/(2*h); rpp=(r[2:]-2*r[1:-1]+r[:-2])/h**2; fp=(f[2:]-f[:-2])/(2*h); pp=(p[2:]-p[:-2])/(2*h)
    return rpp+fp*rp-0.5*r[1:-1]*pp**2
base=None
for j,old,new,ib in em.sweep(g,par,ray,N):
    if j+1 in jrows:
        i=np.arange(ib,N+1); row=new[:,ib:]
        # exact member on same i-j
        ex=U[:,i-(j+1)]
        C=Cpp(row,ib); Cx=Cpp(ex,ib)
        l=(i[1:-1]-(j+1))*h/math.sqrt(2)+g.lb
        d=C-Cx
        k=[np.argmin(abs(l-x)) for x in (-1.7,-1.0,0.0,1.0)]
        print('row',j+1,'t_obs=%.2f'%em.t_obs(g,j),'C++ - C++_exact at l=-1.7,-1,0,1 (l from l_b):',d[k],' max|d|',np.abs(d).max(), ' |C++exact| at those',Cx[k])
