import sympy as sp, time
t=time.time()
r,sg,R=sp.symbols('r sigma R',positive=True)
f=(sp.tanh(sg*(r+R))-sp.tanh(sg*(r-R)))/(2*sp.tanh(sg*R))
fp=sg*(sp.sech(sg*(r+R))**2-sp.sech(sg*(r-R))**2)/(2*sp.tanh(sg*R))
d=sp.diff(f,r)-fp
print(sp.simplify(d), time.time()-t)
print(sp.simplify(d.rewrite(sp.exp)), time.time()-t)
# jz commutes
x,y,z=sp.symbols('x y z',real=True)
u1=sp.Function('u1')(x,y,z); u2=sp.Function('u2')(x,y,z)
sx=sp.Matrix([[0,1],[1,0]]); sy=sp.Matrix([[0,-sp.I],[sp.I,0]]); sz=sp.Matrix([[1,0],[0,-1]])
psi=sp.Matrix([u1,u2])
def S(p): return sx*p.diff(x)+sy*p.diff(y)+sz*p.diff(z)
def Jz(p): return -sp.I*(x*p.diff(y)-y*p.diff(x))+sz*p/2
print(sp.simplify(Jz(S(psi))-S(Jz(psi))), time.time()-t)
