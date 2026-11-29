import math, random
import numpy as np
from mpmath import mp
mp.dps = 30
def huge(Gv, sg, y):
    om = 2.0/y; b, a = Gv*Gv*sg, Gv*sg
    kap = 1-b+sg; mu = 1+3*sg-b+2*sg*sg-6*b*sg; c = 1+2*sg; M = mu+(b-sg)*om
    x = M/(2*a*kap)
    for _ in range(100):
        f = 2*a*kap*x**3 - M*x**2 - 4*a*c*x + c*c - om*om
        d = 6*a*kap*x**2 - 2*M*x - 4*a*c
        dx = f/d; x -= dx
        if abs(dx) <= 1e-15*abs(x): break
    e = 1-2*a*x
    return x, e
def e_fp(Gv, sg, y):
    om=2.0/y; b=Gv*Gv*sg; a2=Gv*Gv*sg*sg
    kap=1-b+sg; mu=1+3*sg-b+2*sg*sg-6*b*sg; c=1+2*sg; M=mu+(b-sg)*om
    e=0.0
    for _ in range(60):
        Q=om*om+2*c*(1-e)-c*c
        e=((kap-M)-4*a2*Q/(1-e)**2)/kap
    return e
def E_of(Gv, sg, y):
    om=2.0/y; b=Gv*Gv*sg; a2=Gv*Gv*sg*sg
    kap=1-b+sg; c=1+2*sg
    e=e_fp(Gv,sg,y)
    Q=om*om+2*c*(1-e)-c*c
    return (4*a2*(1-Q/(1-e)**2)-(b-sg)**2*om)/kap, e
random.seed(1)
worst=0; maxdiff=0
for _ in range(20000):
    u=10**random.uniform(-8,math.log10(1/1000))
    f=random.random(); sg=u*f; b=u*(1-f)
    G=math.sqrt(b/sg) if sg>0 else 1.0
    y=random.uniform(3.5,4.5)
    x,e1=huge(G,sg,y)
    E,e2=E_of(G,sg,y)
    maxdiff=max(maxdiff,abs(e1-e2)/max(abs(e1),1e-300) if abs(e1)>1e-14 else 0)
    Eexact = e1+2*sg+(b-sg)*2/y
    worst=max(worst,abs(E)/u**2)
print("max rel diff e newton vs fixed pt", maxdiff, "max |E|/u^2", worst)
