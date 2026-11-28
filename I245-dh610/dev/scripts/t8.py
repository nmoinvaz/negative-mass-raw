import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i245/notes/wormhole_evolution")
import numpy as np
import sh02_second_code as S
P=S.params()
ROWS=[(-1e-4,3.0,4.39e-5,8.42,0.296),(-1e-3,3.0,4.38e-4,6.98,0.310),(-1e-2,3.0,4.32e-3,5.64,0.325),(-1e-1,3.0,3.70e-2,4.46,0.420),(-1e-1,6.0,2.60e-2,4.82,0.38),(-1e-1,9.0,2.12e-2,4.90,0.35)]
def run(row,N,X=10.0,exc=np.inf,variant="l",nit=4):
    ca,cb,E0p,xHp,Mp=ROWS[row]
    h=20.0/N; Np=N; Nm=int(round(X/h))
    cols=np.array([int(round(x/h)) for x in (12.0,16.0,20.0)],dtype=np.int64)
    B,L=S.sh02_rays(ca,cb,3.0,Np,Nm,h,variant)
    out=S.march(B,L,h,Nm,P,nit,exc,cols,False)
    return h,cols,out
if __name__=="__main__":
    row=int(sys.argv[1]); N=int(sys.argv[2]); exc=float(sys.argv[3]) if len(sys.argv)>3 else np.inf
    h,cols,(Ecol,Ycol,xah,rah,eah,fah,irmax,fmax,nd,G)=run(row,N,exc=exc)
    xm=np.arange(Ecol.shape[1])*h
    live=np.isfinite(Ecol).all(0); jl=np.where(live)[0][-1]
    print("last live j (all three)",jl,"x-",xm[jl], " dead",nd)
    print("E curves, every 8th node from jl-160:")
    for j in range(jl-160,jl+1,8):
        y=Ycol[:,:,j]
        print(f"  j={j} x-={xm[j]:.5f}  E12={Ecol[0,j]:.5f} E16={Ecol[1,j]:.5f} E20={Ecol[2,j]:.5f}   r20={y[2,0]:.4f} a20={y[2,3]:.3e} b20={y[2,4]:.2f} -f20={-y[2,1]:.2f}")
    d=Ecol[2]-Ecol[0]; s=np.sign(d[live]); idx=np.where(live)[0]
    cross=idx[:-1][(s[:-1]*s[1:])<0]
    print("sign changes of E20-E12 at j:",cross, "x-",xm[cross], "E there", Ecol[:,cross].T)
    for a,b in ((0,1),(1,2)):
        d=Ecol[b]-Ecol[a]; s=np.sign(d[live]); cr=idx[:-1][(s[:-1]*s[1:])<0]; print(f"  pair {a}{b} crossings j={cr} x-={xm[cr]}  E={Ecol[:,cr].T if len(cr) else ''}")
    xc,Mc,sp=S.read_common(xm,Ecol,2.0,xm[-1]); print("read_common window [2, end]:",xc,Mc,sp)
