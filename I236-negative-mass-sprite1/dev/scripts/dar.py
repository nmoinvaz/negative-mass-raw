import numpy as np, mpmath as mp
from scipy.special import hyp2f1
nu=3e-3
def I_of(x):
    """int_0^x cosh^(2 nu) s ds for Re x >= 0, complex-capable"""
    x=np.asarray(x,dtype=complex)
    out=np.empty_like(x)
    sm=np.abs(x)<=3.0
    xs=x[sm]
    out[sm]=np.sinh(xs)*hyp2f1(0.5,0.5-nu,1.5,-np.sinh(xs)**2)
    xl=x[~sm]
    if xl.size:
        def F(y):
            s=0
            c=1.0
            for k in range(0,12):
                if k>0: c*= (2*nu-k+1)/k
                s=s+c*np.exp((2*nu-2*k)*y)/(2*nu-2*k)
            return s*2.0**(-2*nu)
        out[~sm]=I_of(np.array([3.0]))[0]+F(xl)-F(3.0)
    return out
def V1(x):
    x=np.asarray(x,dtype=complex)
    neg=x.real<0
    xx=np.where(neg,-x,x)
    I=I_of(xx)
    g=-nu*np.tanh(xx)+np.cosh(xx)**(2*nu)/I
    V0=-nu*(nu+1)/np.cosh(xx)**2
    return -V0-2*nu**2+2*g**2
def psi(x):
    x=np.asarray(x,dtype=complex); s=np.where(x.real<0,-1,1); xx=s*x
    return np.cosh(xx)**nu/I_of(xx)*s*(-1) if False else np.cosh(xx)**nu/I_of(xx)*s
# check ODE at complex points via finite differences with mpmath-free step
for x0 in (0.3+0.4j, 1.0+0.2j, 2.5-0.3j, 5.0+0j, 12.0+0j, -0.4+0.5j):
    h=1e-4
    f=lambda t: psi(t)
    d2=(f(x0+h)-2*f(x0)+f(x0-h))/h**2
    res=-d2+V1(x0)*f(x0)+nu**2*f(x0)
    print(x0, abs(res)/abs(f(x0)), "V1",V1(x0))
x=np.array([2.9999,3.0001]); print("continuity I", I_of(x), "V1",V1(x))
