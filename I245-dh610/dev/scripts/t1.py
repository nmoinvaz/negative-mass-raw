import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i245/notes/wormhole_evolution")
import numpy as np
import sh02_second_code as S
# ray data against analytic static
h=0.01; Np=800; Nm=400
B,L=S.sh02_rays(0.0,3.0,3.0,Np,Nm,h)
x=np.arange(Np+1)*h
r_ex=np.sqrt(1+x**2/2)
print("B: max|r-exact|", np.abs(B[0]-r_ex).max(), " a", np.abs(B[3]-x/(2*r_ex)).max(), " b", np.abs(B[4]+x/(2*r_ex)).max(),
      " u", np.abs(B[7]-1/(SQ:=np.sqrt(2))/r_ex**2).max(), " v", np.abs(B[8]+1/SQ/r_ex**2).max(), " q", np.abs(B[6]).max(), " phi", np.abs(B[2]-np.arctan(x/SQ)).max())
xm=np.arange(Nm+1)*h
rl=np.sqrt(1+xm**2/2)
print("L: max|r-exact|", np.abs(L[0]-rl).max(), " a", np.abs(L[3]+xm/(2*rl)).max(), " b", np.abs(L[4]-xm/(2*rl)).max(), " p", np.abs(L[5]).max(), " phi", np.abs(L[2]+np.arctan(xm/SQ)).max())
# static march
P=S.params()
for h,Np,Nm in ((0.04,200,100),(0.02,400,200),(0.01,800,400)):
    B,L=S.sh02_rays(0.0,3.0,3.0,Np,Nm,h)
    t0=time.time()
    cols=np.array([Np//2,Np],dtype=np.int64)
    Ecol,Ycol,xah,rah,eah,fah,irmax,fmax,nd,G=S.march(B,L,h,Nm,P,4,np.inf,cols,True)
    # exact static: l=(x+-x-)/sqrt2, r=sqrt(1+l^2), E = 1/(2 r)
    xp=np.arange(Np+1)*h; xmm=np.arange(Nm+1)*h
    l=(xp[None,:]-xmm[:,None])/SQ
    r_ex=np.sqrt(1+l*l)
    E=S.E_of(np.moveaxis(G,1,0)) if False else 0.5*G[:,0,:]*(1+2*np.exp(G[:,1,:])*G[:,3,:]*G[:,4,:])
    print(f"h={h}: max|r-r_ex|={np.nanmax(np.abs(G[:,0,:]-r_ex)):.3e}  max|f|={np.nanmax(np.abs(G[:,1,:])):.3e} max|E-1/2r|={np.nanmax(np.abs(E-0.5/r_ex)):.3e}  IRmax={irmax.max():.2e}  dead={nd}  {time.time()-t0:.1f}s")
