import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
from scipy.integrate import solve_ivp
import mu_inf_stokes7 as M7
I=M7.I
M=7
d = json.load(open(M7.ZERO_MP)); x = [float(v) for v in d["zero"]]
st = M7.Comb(M, x, "test", "odd", [], None)
sd = st.seeds(0.0); Y0=sd["Yb"]; phi=sd["phi"]; r0=sd["r0"]
# CLD native
m = I.Inner(M, st.w, st.Fh, True)
Yc, jt, terr = m.series_at(r0*np.exp(1j*phi), J=int(1.2/(2*r0*r0))+40)
print("series identical:", np.array_equal(Yc, Y0))
u=np.exp(1j*phi)
f=lambda t,Z: m.rhs(t*u,Z)*u
sol=solve_ivp(f,(r0,0.15),Yc,method="DOP853",rtol=1e-12,atol=1e-16)
print("native nfev", sol.nfev, "steps", len(sol.t))
f2=lambda t,Z: st.bg.rhs(t*u,Z)*u
sol2=solve_ivp(f2,(r0,0.15),Y0,method="DOP853",rtol=1e-12,atol=1e-16)
print("st.bg.rhs native nfev", sol2.nfev, np.array_equal(sol.y[:,-1], sol2.y[:,-1]))
Ym = st.integrate(Y0, "ray", r0, 0.15, phi, 1e-12)
print("mine ray equal:", np.array_equal(Ym, sol.y[:,-1]), np.abs(Ym-sol.y[:,-1]).max()/np.abs(sol.y[:,-1]).max(), "nfev", st.nfev)
print("rhs equal at a point:", np.array_equal(m.rhs(0.1*u, Yc), st.bg.rhs(0.1*u, Y0)), "bg is", type(st.bg), type(m))
