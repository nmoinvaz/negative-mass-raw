import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i245/notes/wormhole_evolution")
import numpy as np
import sh02_second_code as S
P=S.params()
ROWS=[(-1e-4,3.0,4.39e-5,8.42,0.296),(-1e-3,3.0,4.38e-4,6.98,0.310),(-1e-2,3.0,4.32e-3,5.64,0.325),(-1e-1,3.0,3.70e-2,4.46,0.420),(-1e-1,6.0,2.60e-2,4.82,0.38),(-1e-1,9.0,2.12e-2,4.90,0.35)]
row=int(sys.argv[1]); N=int(sys.argv[2]); X=float(sys.argv[3]) if len(sys.argv)>3 else 10.0
exc=float(sys.argv[4]) if len(sys.argv)>4 else np.inf
ca,cb,E0p,xHp,Mp=ROWS[row]
h=20.0/N; Np=N; Nm=int(round(X/h))
cols=np.array([int(round(x/h)) for x in (12.0,16.0,20.0)],dtype=np.int64)
B,L=S.sh02_rays(ca,cb,3.0,Np,Nm,h)
B0,_=S.sh02_rays(0.0,cb,3.0,Np,Nm,h)
E0=S.E_of(B[:,Np])-S.E_of(B0[:,Np])
print(f"row {row} ca={ca} cb={cb} N={N}: E0={E0:.4e} (SH02 {E0p:.3e}, ratio {E0/E0p:.4f}); SH02 x_H={xHp} M={Mp}")
t0=time.time()
Ecol,Ycol,xah,rah,eah,fah,irmax,fmax,nd,G=S.march(B,L,h,Nm,P,4,exc,cols,False)
print(f"  {time.time()-t0:.1f}s dead={nd} max -f {fmax.max():.2f}")
xm=np.arange(Nm+1)*h
for k,x in enumerate((12,16,20)):
    i=cols[k]
    live=np.where(np.isfinite(Ecol[k]))[0]; jl=live[-1]
    print(f"  x+={x}: AH x-={xah[i]:.5f} r_AH={rah[i]:.5f} M_AH(r/2)={rah[i]/2:.5f} E_AH={eah[i]:.5f} e^-f_AH={np.exp(-fah[i]):.3g}; last live j={jl} x-={xm[jl]:.5f} E_last={Ecol[k,jl]:.5f} ; max E={np.nanmax(Ecol[k]):.5f} at x-={xm[np.nanargmax(Ecol[k])]:.5f}")
np.save(sys.argv[5] if len(sys.argv)>5 else "/dev/null", Ecol) if False else None
# curves on a coarse list of x-
for xq in np.arange(0.0,10.01,0.5):
    j=int(round(xq/h))
    print(f"   x-={xq:4.1f}: E12={Ecol[0,j]:.5f} E16={Ecol[1,j]:.5f} E20={Ecol[2,j]:.5f}")
