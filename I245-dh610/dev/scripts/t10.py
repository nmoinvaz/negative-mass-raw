import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i245/notes/wormhole_evolution")
import numpy as np
import sh02_second_code as S
P=S.params()
M=0.3
sc=S.Schwarzschild(M,1.0,1/np.sqrt(2))
for N in (4800,9600,19200):
    h=20.0/N; Np=N; Nm=int(round((sc.xm_horizon+0.6)/h))
    cols=np.array([int(round(x/h)) for x in (12.0,16.0,20.0)],dtype=np.int64)
    B,L=S.rays(Np,Nm,h,1.0,sc.a0,sc.b0,0.0,0.0,1.0,1.0,0,8)
    Ecol,Ycol,xah,rah,eah,fah,irmax,fmax,nd,G=S.march(B,L,h,Nm,P,4,np.inf,cols,False)
    print(f"N={N}")
    for k,x in enumerate((12,16,20)):
        live=np.where(np.isfinite(Ecol[k]))[0]; jl=live[-1]
        errs=[(Ecol[k,jl-n]-M)/M for n in (0,1,2,3,5,7,9,20,40)]
        print(f"  x+={x}: last live x-={jl*S.np.float64(h):.5f} (horizon {sc.xm_horizon:.5f})  rel E err at n nodes before last live (n=0,1,2,3,5,7,9,20,40):", " ".join(f"{e:+.4f}" for e in errs))
