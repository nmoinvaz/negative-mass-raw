import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i245/notes/wormhole_evolution")
import numpy as np
import sh02_second_code as S
P=S.params()
M=0.3
sc=S.Schwarzschild(M,1.0,1/np.sqrt(2))
print("b0",sc.b0,"x-_H",sc.xm_horizon)
Nlist=[int(a) for a in sys.argv[1:]] or [9600]
for N in Nlist:
    h=20.0/N; Np=N; Nm=int(round((sc.xm_horizon+0.6)/h))
    cols=np.array([int(round(x/h)) for x in (12.0,16.0,20.0)],dtype=np.int64)
    B,L=S.rays(Np,Nm,h,1.0,sc.a0,sc.b0,0.0,0.0,1.0,1.0,0,8)
    t0=time.time()
    Ecol,Ycol,xah,rah,eah,fah,irmax,fmax,nd,G=S.march(B,L,h,Nm,P,4,np.inf,cols,False)
    print(f"N={N} h={h:.5f} Nm={Nm} dead={nd} {time.time()-t0:.1f}s")
    xm=np.arange(Nm+1)*h
    jH=int(sc.xm_horizon/h)
    for k,x in enumerate((12,16,20)):
        i=cols[k]
        rh,fh=sc.exact(np.array([x]),np.array([sc.xm_horizon-1e-9]))
        print(f"  x+={x}: exact e^-f on horizon {np.exp(-fh[0]):.3e};  AH x-: {xah[i]:.6f} (exact {sc.xm_horizon:.6f}); r_AH {rah[i]:.5f} E_AH {eah[i]:.5f}; max E {np.nanmax(Ecol[k]):.5f}; E at j=jH-5..jH+3:", np.round(Ecol[k,jH-5:jH+4],5))
    xc,Mc,sp=S.read_common(xm,Ecol,0.0,xm[-1]); print("  common-point reading over the whole x-:",xc,Mc,sp)
