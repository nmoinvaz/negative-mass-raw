import sys, os, numpy as np, math, time
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe")); sys.argv=[sys.argv[0]]
import bounce_complex as C
import scipy.sparse.linalg as spl
X=1500.
prob=C.Prob("P-B3", C.sinh_pole_ev(0.01), 0.0, -X, X, 1, 1, pole=0.0)
print("n1",prob.n1)
n=prob.n1
import scipy.sparse as sp
tau=np.linspace(prob.tauL,prob.tauR,n+1); dt=(prob.tauR-prob.tauL)/n
th=0.5*(tau[:-1]+tau[1:])
eta=0.5
zn,ztn=C.contour(prob,tau,eta); zh,zth=C.contour(prob,th,eta)
an,Vn=prob.ev(zn); ah,_=prob.ev(zh)
w=ztn/an; P=ah/zth
j=np.arange(1,n)
d=(P[j]+P[j-1])/(dt*dt*w[j])+Vn[j]
up=-P[1:n-1]/(dt*dt*w[1:n-1]); lw=-P[1:n-1]/(dt*dt*w[2:n])
M=sp.diags([lw,d,up],[-1,0,1],format="csc",dtype=complex)
print("N",n-1, "dense eig...")
t=time.time()
ev=np.linalg.eigvals(M.toarray()); print(time.time()-t)
ev=ev[np.abs(ev)<0.1]
ev=ev[np.argsort(ev.real)]
print(ev[:10])
print("negative:", ev[ev.real<0])
k=0.01
u=1/np.sinh(k*zn[1:-1])
r=M@u+ k*k*u
print("residual rel", np.linalg.norm(r)/np.linalg.norm(u), "max|u|",abs(u).max(), "u at ends", u[0],u[-1])
# eigenvalues of M in whole range
ev2=np.linalg.eigvals(M.toarray()); 
print("eig with Re<1e-6:", ev2[ev2.real<1e-6][:10], "min re", ev2.real.min())
print("zn near 0:", zn[np.argmin(abs(zn.real))], "V there", Vn[np.argmin(abs(zn.real))])
idx=np.argsort(-abs(r))[:6]
print("worst residual idx",idx, abs(r[idx]), "zn", zn[1:-1][idx], "u",abs(u[idx]))
c=np.argmin(abs(zn.real))
for i in range(c-4,c+5): print(i, zn[i], ztn[i], Vn[i], P[i])
