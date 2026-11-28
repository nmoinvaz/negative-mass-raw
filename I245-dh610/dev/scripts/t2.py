import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i245/notes/wormhole_evolution")
import numpy as np
import sh02_second_code as S
P=S.params()
# --- Schwarzschild
sc=S.Schwarzschild(0.3,1.0,0.5)
print("b0",sc.b0,"x-_H",sc.xm_horizon)
X=4.0; Y=1.4
prev=None
for h in (0.04,0.02,0.01,0.005):
    Np=int(round(X/h)); Nm=int(round(Y/h))
    B,L=S.rays(Np,Nm,h,1.0,sc.a0,sc.b0,0.0,0.0,1.0,1.0,0,8)
    t0=time.time()
    Ecol,Ycol,xah,rah,eah,fah,irmax,fmax,nd,G=S.march(B,L,h,Nm,P,4,np.inf,np.array([Np],dtype=np.int64),True)
    xp=np.arange(Np+1)*h; xm=np.arange(Nm+1)*h
    XP,XM=np.meshgrid(xp,xm)
    # subsample for exact (brentq cost)
    sl=(slice(None,None,max(1,int(0.04/h)*0+ 1)),)
    ii=np.arange(0,Np+1,max(1,int(round(0.04/h))*1)); jj=np.arange(0,Nm+1,max(1,int(round(0.04/h))))
    r_ex,f_ex=sc.exact(XP[np.ix_(jj,ii)],XM[np.ix_(jj,ii)])
    r_n=G[:,0,:][np.ix_(jj,ii)]; f_n=G[:,1,:][np.ix_(jj,ii)]
    msk=np.isfinite(r_ex)&(r_ex>0.1)
    E=0.5*G[:,0,:]*(1+2*np.exp(G[:,1,:])*G[:,3,:]*G[:,4,:])
    Ems=E[np.ix_(jj,ii)][msk]
    ah=np.isfinite(xah)
    print(f"h={h}: max|r-ex|={np.abs(r_n-r_ex)[msk].max():.3e} max|f-ex|={np.abs(f_n-f_ex)[msk].max():.3e} max|E-M|={np.abs(Ems-0.3).max():.3e}  AH x-: {xah[-1]:.6f} (exact {sc.xm_horizon:.6f}) r_AH {rah[-1]:.6f} (0.6)  E_AH {eah[-1]:.6f}  -f max {fmax.max():.2f}  IR {irmax.max():.1e} {time.time()-t0:.1f}s")
# --- Roberts
ro=S.Roberts(0.75)
p0=1.0; m0=1.0; Xr=2.0
res=[]
for h in (0.04,0.02,0.01):
    Np=int(round(Xr/h)); Nm=Np
    xp=p0+np.arange(Np+1)*h; xm=m0+np.arange(Nm+1)*h
    Bst=ro.state(xp,m0); Lst=ro.state(p0,xm)
    B=np.array(Bst); L=np.array(Lst)
    Ecol,Ycol,xah,rah,eah,fah,irmax,fmax,nd,G=S.march(B,L,h,Nm,P,4,np.inf,np.array([Np],dtype=np.int64),True)
    XP,XM=np.meshgrid(xp,xm)
    ex=ro.state(XP,XM)
    err=[np.abs(G[:,k,:]-ex[k]).max() for k in (0,2,3,4,7,8)]
    Eex=0.5*ex[0]*(1+2*ex[3]*ex[4])
    En=0.5*G[:,0,:]*(1+2*np.exp(G[:,1,:])*G[:,3,:]*G[:,4,:])
    res.append(err+[np.abs(En-Eex).max(),np.abs(G[:,1,:]).max()])
    print(f"Roberts h={h}: err r,phi,a,b,u,v,E,|f| =", " ".join(f"{e:.2e}" for e in res[-1]))
res=np.array(res)
print("orders:", np.log2(res[:-1]/res[1:]))
