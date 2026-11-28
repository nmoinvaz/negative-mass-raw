import sys,time
sys.argv=['x']
sys.path.insert(0,'/home/nathan/Source/negative-mass-i182/notes/warp')
import sum_products_c as C
import sympy as sp
t=sp.symbols('t')
mons_b=[(i,j) for i in range(4) for j in range(2)]
sb=sp.symbols(f"u0:{len(mons_b)}")
sigb=sum(sk*C.Rr**i*C.Pp**j for sk,(i,j) in zip(sb,mons_b))
eb=sp.expand(C.EP.subs(C.Ss,sigb))
eqs_b=[c for m,c in sp.Poly(eb,C.Rr,C.Pp).terms()]
print(len(eqs_b))
t0=time.time(); print(C.singular_unit(eqs_b+[t*C.A0*C.A1-1],[t,C.A0,C.A1,C.A2,C.B0,C.B1,C.B2,*sb]), time.time()-t0, flush=True)
