# dev 3: is the 9-equation sigma ideal with t*A0*A1-1 the unit ideal?  (own sympy groebner, timed)
import sympy as sp, time
src = open('d02_sigma.py').read().split("for m in sorted(eqs)")[0]
exec(src)
t = sp.Symbol('t')
gens = [t,A0,A1,A2,B0,B1,B2,s0,s1,s2,s3]
polys = [sp.expand(sp.numer(sp.together(e))) for e in eqs.values()] + [t*A0*A1-1]
t0=time.time()
G = sp.groebner(polys,*gens,order='grevlex')
print('groebner basis:',G.exprs,'time',round(time.time()-t0,1))
