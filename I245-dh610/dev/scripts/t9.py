import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i245/notes/wormhole_evolution")
sys.path.insert(0, sys.path[0] if False else "/tmp/claude-1000/-home-nathan-Source-negative-mass-i245/22b2f3f0-ded9-4e21-97df-b78d276e76f9/scratchpad/dev")
import numpy as np
import sh02_second_code as S
from t8 import run, ROWS
N=int(sys.argv[1]); exc=float(sys.argv[2]) if len(sys.argv)>2 else np.inf
variant=sys.argv[3] if len(sys.argv)>3 else "l"
print(f"N={N} exc={exc} variant={variant}")
print("row  ca    cb   SH02 M  x_H   | common x_c  M_c    spread | E_last12 E_last16 E_last20 x-_last | AH x-(12,16,20) M_AH=r/2 (12,16,20)")
for row in range(6):
    t0=time.time()
    h,cols,(Ecol,Ycol,xah,rah,eah,fah,irmax,fmax,nd,G)=run(row,N,exc=exc,variant=variant)
    ca,cb,E0p,xHp,Mp=ROWS[row]
    xm=np.arange(Ecol.shape[1])*h
    xc,Mc,sp=S.read_common(xm,Ecol,2.0,xm[-1])
    live=np.isfinite(Ecol).all(0); jl=np.where(live)[0][-1]
    ah=[xah[c] for c in cols]; ma=[rah[c]/2 for c in cols]
    print(f" {row}  {ca:g} {cb:g}  {Mp:.3f}  {xHp:.2f} | {xc:.4f} {Mc:.5f} {sp:.1e} | {Ecol[0,jl]:.4f} {Ecol[1,jl]:.4f} {Ecol[2,jl]:.4f} {xm[jl]:.4f} | {ah[0]:.4f} {ah[1]:.4f} {ah[2]:.4f} | {ma[0]:.5f} {ma[1]:.5f} {ma[2]:.5f}  ({time.time()-t0:.0f}s)",flush=True)
