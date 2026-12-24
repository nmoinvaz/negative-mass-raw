import sys; sys.path.insert(0,'/home/sprite/w290/notes/wormhole_evolution')
import numpy as np, second_sheet as S
W0=-0.20007856-0.26200061j
phi=S.phi_of(W0); print('phi',phi,'delta',phi-np.pi)
def root(lm,th,T,rtol=1e-12,n=2,par='even'):
    def F(W):
        m=(W*np.exp(1j*th)).real
        return S.J_ellis(W,n,par,th,T/m,lm,rtol)
    return S.E.secant(F,W0,W0*1.001+0.001j,tol=1e-13,maxit=40)[0], abs(F(W0))
for lm,th in [(2.0,-2.4),(2.0,-2.35),(5.0,-2.5),(5.0,-2.65),(5.0,-2.8),(8.0,-2.7),(8.0,-2.85),(8.0,-2.95),(3.0,-2.5)]:
    mu=np.pi/2-phi-th
    if mu<0.02: print(lm,th,'invalid mu',mu); continue
    for T in (24,36):
        r,a=root(lm,th,T); print(lm,th,T,'mu %.3f'%mu,'root',r,'|J(W0)|',a,flush=True)
