import sys, time, importlib.util, os
sys.argv=[sys.argv[0]]
HERE="/home/nathan/Source/negative-mass-i477/notes/warp"
spec=importlib.util.spec_from_file_location("e376",os.path.join(HERE,"conical_closure_eta0_ind.py"))
e=importlib.util.module_from_spec(spec); sys.modules["e376"]=e; spec.loader.exec_module(e)
cci=e.cci
import sympy as sp
from sympy.polys.fields import field
from sympy import QQ
NT=5
names=["F","C"]+["T%d"%j for j in range(5,5+NT)]
KF2,*gens=field(",".join(names),QQ)
cci.KF=KF2
syms={n:sp.Symbol(n) for n in names}
def kfe2(s): return KF2.from_expr(sp.cancel(sp.sympify(s,locals=syms)))
e.Z=cci.Ser({(1,0):cci.kf(1)},cci.INF)
Ser,kf=cci.Ser,cci.kf
Fg,Cg=gens[0],gens[1]; T={5+i:gens[2+i] for i in range(NT)}
def jets_field(f,g,K):
    a={0:f,1:g}
    for j in range(K-1):
        vals=[]
        for trial in (0,1,2):
            c={n:a[n] for n in range(j+2)}; c[j+2]=kf(trial)
            S=e.n_ser(Ser({(n,0):v for n,v in c.items()},j+3))
            vals.append(S.c.get((j,0),kf(0)))
        slope=vals[1]-vals[0]
        assert vals[2]-vals[1]==slope
        a[j+2]=-vals[0]/slope
    return a
def run(f,g,m,K):
    a=jets_field(f,g,m)    # true jets through a_m
    for j in range(m+1,K+1): a[j]=T[j]
    G=Ser({(n,0):a[n] for n in range(K+1)},K+1)
    en,ur=e.eval_block_eta(G)
    kb,ks,Delta,sq=e.pair_eta(en,ur)
    return cci.frob_rho1 and e.frob(kb),e.frob(ks)
for (f,g) in [(kf(2),kf(1)),(Fg,Cg)]:
    for m,K in [(4,7),(5,7)]:
        t0=time.time()
        Om,Op=run(f,g,m,K)
        c=Op.c.get((3,0))
        print("f,g",("sym" if f is Fg else "(2,1)"),"m",m,"K",K,"Op prec",Op.prec,"val",Op.val,"%.1fs"%(time.time()-t0))
        print("  eta^3:",sp.factor(c.as_expr()) if c else None)
        sys.stdout.flush()
