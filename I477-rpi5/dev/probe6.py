import sys, time, importlib.util, os
sys.argv=[sys.argv[0]]
HERE="/home/nathan/Source/negative-mass-i477/notes/warp"
spec=importlib.util.spec_from_file_location("e376",os.path.join(HERE,"conical_closure_eta0_ind.py"))
e=importlib.util.module_from_spec(spec); sys.modules["e376"]=e; spec.loader.exec_module(e)
cci=e.cci
import sympy as sp, mpmath as mp
mp.mp.dps=100
R=sp.Rational
a,sl=e.taylor_jets(R(2),R(1),8)
a={n:e.rat(c) for n,c in a.items()}
print({n:a[n] for n in range(9)})
c3=R(-10,3)
def Op_over_eta3(coefs,etas):
    Fe=sum((R(c)*cci.ETA_S**n for n,c in coefs.items()),sp.Integer(0))
    t0=time.time()
    fa,fb,fd=cci.direct_functions(Fe)
    print("direct_functions %.1fs"%(time.time()-t0))
    out=[]
    for eta in etas:
        eta=mp.mpf(eta)
        va,vb=fa(eta,mp.mpf(1)),fb(eta,mp.mpf(1))
        s=sorted((va,vb),key=lambda v:-abs(v))
        out.append(s[1]/eta**3)
    return out
etas=[mp.mpf(10)**-3,mp.mpf(10)**-6]
tails={5:R(7,3),6:R(-2,5),7:R(1,9),8:R(3,2)}
co=dict(a); co.update(tails)
r=Op_over_eta3(co,etas)
print("m=4 random tails: O+/eta^3 =",[mp.nstr(x,12) for x in r],"minus c3:",[mp.nstr(x-mp.mpf(c3.p)/c3.q,5) for x in r])
d=R(1,3)
co2=dict(co); co2[4]=a[4]+d
r2=Op_over_eta3(co2,etas)
slope=24*1*(4-1)/2  # 24 g (f^2-1)/f at (2,1)
print("m=3 shifted a4 by 1/3: O+/eta^3 =",[mp.nstr(x,12) for x in r2],"minus (c3+slope*d):",[mp.nstr(x-(mp.mpf(c3.p)/c3.q+slope*mp.mpf(1)/3),5) for x in r2])
