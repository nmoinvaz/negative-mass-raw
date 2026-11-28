import sys
sys.path.insert(0, "/home/nathan/Source/negative-mass-i245/notes/wormhole_evolution")
import numpy as np
import sh02_second_code as S
P=S.params()
sc=S.Schwarzschild(0.3,1.0,1/np.sqrt(2))
N=9600; h=20.0/N; Np=N; Nm=int(round((sc.xm_horizon+0.6)/h))
cols=np.array([int(round(x/h)) for x in (12.0,16.0,20.0)],dtype=np.int64)
B,L=S.rays(Np,Nm,h,1.0,sc.a0,sc.b0,0.0,0.0,1.0,1.0,0,8)
Ecol,Ycol,xah,rah,eah,fah,irmax,fmax,nd,G=S.march(B,L,h,Nm,P,4,np.inf,cols,False)
jH=int(sc.xm_horizon/h)
np.set_printoptions(linewidth=220,precision=4)
k=2
for j in range(jH-4,jH+3):
    y=Ycol[k,:,j]
    x=20.0
    r_ex,f_ex=sc.exact(np.array([x]),np.array([j*h]))
    print(j, f"x-={j*h:.5f} r={y[0]:.5f} (ex {r_ex[0]:.5f}) f={y[1]:.3f} (ex {f_ex[0]:.3f}) a={y[3]:.4e} b={y[4]:.5f} E={Ecol[k,j]:.5f}")
print("irmax rows near:", irmax[jH-3:jH+4])
