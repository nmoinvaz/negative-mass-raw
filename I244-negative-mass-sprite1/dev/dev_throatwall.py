import sys, numpy as np
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import stability as st, polar
from scipy.optimize import brentq
st.MUT.add("throat_wall") if hasattr(st,'MUT') and isinstance(st.MUT,set) else None
for c in (0.0, 0.1, 0.5, 3.0):
    fam=st.Fam(c,'R1')
    Ws=np.exp(np.linspace(np.log(0.05),np.log(12),80))
    try:
        D=np.array([st.mismatch(fam,W) for W in Ws])
    except Exception as e:
        print(c,'ERR',e); continue
    roots=[brentq(lambda W: st.mismatch(fam,W),Ws[i],Ws[i+1],xtol=1e-9) for i in range(len(Ws)-1) if np.sign(D[i])!=np.sign(D[i+1])]
    print('c',c,'throat-wall roots (right side only, Y~rho^3 at the throat):',[round(r,5) for r in roots],flush=True)
