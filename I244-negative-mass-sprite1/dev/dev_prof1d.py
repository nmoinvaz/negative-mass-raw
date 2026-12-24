import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import polar, stability as st
from scipy.integrate import solve_ivp
c=float(sys.argv[1]); rb=float(sys.argv[2]); Ws=[float(x) for x in sys.argv[3:]]
fam=st.Fam(c,'R2')
targets=[float(x) for x in "-3.5,-1.8,-0.8,-0.3,0.4,1.0,1.6,2.1".split(",")]
for W in Ws:
    f=polar.rhs_rho(fam,W); d=0.2
    s=np.array([1.0,0.0])
    sol=solve_ivp(f,[rb,-d],s,method='DOP853',rtol=1e-11,atol=1e-30,dense_output=True)
    neg=sol.sol
    arc=solve_ivp(lambda th,y: st.rhs_arc(fam,W,d)(th,y),[np.pi,0.0],[sol.y[0,-1]+0j,sol.y[1,-1]+0j],method='DOP853',rtol=1e-11,atol=1e-30)
    Yc,Yrc=arc.y[:,-1]
    pos=solve_ivp(f,[d,3.0],[Yc.real,Yrc.real],method='DOP853',rtol=1e-11,atol=1e-30,dense_output=True)
    def Yat(r):
        if r<=-d: return neg(r)[0]
        if r>=d: return pos.sol(r)[0]
        return np.nan
    v1=Yat(1.0)
    print('W=%.4f'%W,[ '%.3f'%(Yat(r)/v1) if abs(r)>=d else 'nan' for r in targets],'Imag/Re at throat %.1e'%(abs(Yc.imag)/abs(Yc)))
