import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i245/notes/wormhole_evolution")
import numpy as np
import sh02_second_code as S
P=S.params()
sc=S.Schwarzschild(0.3,1.0,0.5)
X=4.0; Y=1.4
res=[]
for h in (0.04,0.02,0.01,0.005,0.0025):
    Np=int(round(X/h)); Nm=int(round(Y/h))
    B,L=S.rays(Np,Nm,h,1.0,sc.a0,sc.b0,0.0,0.0,1.0,1.0,0,8)
    Ecol,Ycol,xah,rah,eah,fah,irmax,fmax,nd,G=S.march(B,L,h,Nm,P,4,np.inf,np.array([Np],dtype=np.int64),True)
    st=max(1,int(round(0.02/h)))
    ii=np.arange(0,Np+1,st); jj=np.arange(0,Nm+1,st)
    XP,XM=np.meshgrid(ii*h,jj*h)
    r_ex,f_ex=sc.exact(XP,XM)
    msk=np.isfinite(r_ex)&(r_ex>=0.3)&(-f_ex<=np.log(20.0))
    Gs=G[np.ix_(jj,np.arange(9),ii)]
    r_n=Gs[:,0,:]; f_n=Gs[:,1,:]
    E=0.5*r_n*(1+2*np.exp(f_n)*Gs[:,3,:]*Gs[:,4,:])
    e_r=np.abs(r_n-r_ex)[msk].max(); e_f=np.abs(f_n-f_ex)[msk].max(); e_E=np.abs(E-0.3)[msk].max()
    # AH: columns with exact e^{-f}(x-_H) <= 20: x+ <= ?
    xs=np.arange(Np+1)*h
    r_h,f_h=sc.exact(xs,np.full(Np+1,sc.xm_horizon-1e-12))
    okc=np.isfinite(xah)&(-f_h<=np.log(20.0))
    e_x=np.abs(xah[okc]-sc.xm_horizon).max(); e_rh=np.abs(rah[okc]-0.6).max(); e_Eh=np.abs(eah[okc]-0.3).max()
    res.append([e_r,e_f,e_E,e_x,e_rh,e_Eh])
    print(f"h={h}: max|r-ex|={e_r:.3e} |f-ex|={e_f:.3e} |E-M|={e_E:.3e}  AH: |x-_AH-x-_H|={e_x:.3e} |r_AH-2M|={e_rh:.3e} |E_AH-M|={e_Eh:.3e}  ncols={okc.sum()}  mask={msk.sum()}")
res=np.array(res); print("orders\n",np.log2(res[:-1]/res[1:]))
