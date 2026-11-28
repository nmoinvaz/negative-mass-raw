import sys
sys.path.insert(0, "/home/nathan/Source/negative-mass-i245/notes/wormhole_evolution")
import numpy as np
import sh02_second_code as S
P=S.params()
sc=S.Schwarzschild(0.3,1.0,0.5)
h=0.04; X=4.0; Y=1.4
Np=int(round(X/h)); Nm=int(round(Y/h))
B,L=S.rays(Np,Nm,h,1.0,sc.a0,sc.b0,0.0,0.0,1.0,1.0,0,8)
np.set_printoptions(linewidth=200,precision=5)
print("B r",B[0,:6]); print("B a",B[3,:6]); print("B b",B[4,:6]); print("B q",B[6,:6]); print("B f",B[1,:6]); print("B u,v",B[7,:3],B[8,:3])
print("L r",L[0,:6], "L b",L[4,:6], "L a",L[3,:6])
xp=np.arange(Np+1)*h
r_ex,f_ex=sc.exact(xp[:6],np.zeros(6)); print("exact r",r_ex,"f",f_ex)
Ecol,Ycol,xah,rah,eah,fah,irmax,fmax,nd,G=S.march(B,L,h,Nm,P,4,np.inf,np.array([Np],dtype=np.int64),True)
print("row1 r",G[1,0,:6],"exact", sc.exact(xp[:6],np.full(6,h))[0])
print("row1 f",G[1,1,:6],"exact", sc.exact(xp[:6],np.full(6,h))[1])
print("dead",nd)
print("G r[:,20]",G[:,0,20]); 
