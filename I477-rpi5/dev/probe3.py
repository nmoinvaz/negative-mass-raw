import sys, time, importlib.util, os
sys.argv=[sys.argv[0]]
HERE="/home/nathan/Source/negative-mass-i477/notes/warp"
spec=importlib.util.spec_from_file_location("e376",os.path.join(HERE,"conical_closure_eta0_ind.py"))
e=importlib.util.module_from_spec(spec); sys.modules["e376"]=e; spec.loader.exec_module(e)
cci=e.cci
import sympy as sp
Ser,kf=e.Ser,e.kf
Fg,Cg,Bg=cci.KF.gens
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
t0=time.time()
a=jets_field(Fg,Cg,5)
print("jets K=5 symbolic (f,g) %.1fs"%(time.time()-t0))
for j in range(6): print(j,a[j].as_expr() if j<4 else "...")
t0=time.time()
def run(a,m,K,tails):
    aa=dict(a)
    for j,t in tails.items(): aa[j]=t
    G=Ser({(n,0):aa[n] for n in range(K+1)},K+1)
    en,ur=e.eval_block_eta(G)
    kb,ks,Delta,sq=e.pair_eta(en,ur)
    return e.frob(kb),e.frob(ks)
Om,Op=run(a,3,4,{4:Bg})
print("m=3 symbolic f,g,t4: Op prec",Op.prec,"val",Op.val,"(%.1fs)"%(time.time()-t0))
c=Op.c[(3,0)]
print("eta^3:",sp.factor(c.as_expr()))
print("d/dt4:",sp.factor(c.diff(Bg).as_expr()))
